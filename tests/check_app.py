"""Chromium integration checks on a real localhost origin, plus recovery checks.
Run: python -m pip install playwright; python tests/check_app.py
Set CHROMIUM_PATH if Chromium is not installed at /usr/bin/chromium, or install
Playwright's bundled Chromium with python -m playwright install chromium.
"""
import json
import os
import threading
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
KEY = 'peso-tracker-v1'
class Handler(SimpleHTTPRequestHandler):
    def log_message(self, *args): pass

server = ThreadingHTTPServer(('127.0.0.1', 0), partial(Handler, directory=str(ROOT)))
threading.Thread(target=server.serve_forever, daemon=True).start()
url = f'http://127.0.0.1:{server.server_port}/'
try:
    with sync_playwright() as p:
        path = os.environ.get('CHROMIUM_PATH', '/usr/bin/chromium')
        browser = p.chromium.launch(executable_path=path if Path(path).is_file() else None, args=['--no-sandbox'])
        context = browser.new_context(viewport={'width':390,'height':844}, is_mobile=True, has_touch=True, accept_downloads=True)
        page = context.new_page()
        errors=[]
        page.on('pageerror', lambda error: errors.append(str(error)))
        page.on('dialog', lambda dialog: dialog.accept())
        try:
            page.goto(url, timeout=5000)
            real_origin=True
        except Exception as exc:
            if 'ERR_BLOCKED_BY_ADMINISTRATOR' not in str(exc): raise
            real_origin=False
            page.close();page=context.new_page()
            page.on('pageerror', lambda error: errors.append(str(error)))
            page.on('dialog', lambda dialog: dialog.accept())
            page.evaluate("""() => {const data=new Map(); Object.defineProperty(window,'localStorage',{value:{getItem:k=>data.get(k)??null,setItem:(k,v)=>data.set(k,v)}})}""")
            page.set_content((ROOT/'index.html').read_text())
            print('Localhost navigation blocked; using rendered document and mocked storage.')
        def stored(): return json.loads(page.evaluate(f'localStorage.getItem("{KEY}")'))
        def nav(view):
            page.locator('#nav'+view.capitalize()).click()
            assert page.locator('#'+view+'View').is_visible()
            assert page.locator('#nav'+view.capitalize()).get_attribute('aria-current')=='page'
        def add(kind, amount, note, category, payment='Cash', date=None):
            page.locator('#addTx').click()
            assert page.locator('#entry').is_visible()
            page.select_option('#kind',kind); page.fill('#amount',amount);page.fill('#note',note)
            page.select_option('#category',category);page.select_option('#payment',payment)
            if date: page.fill('#date',date)
            page.locator('#submitTx').click()
            page.wait_for_function('!document.getElementById("entry").open')
        today=page.locator('#date').input_value();month=today[:7]
        assert page.locator('#homeView').is_visible()
        assert page.locator('#remaining').inner_text()=='Not set'
        assert page.locator('#remaining').evaluate('(e)=>getComputedStyle(e).fontWeight')=='400'
        page.fill('#budget','5000');page.locator('#budgetForm button').click()
        assert '5,000.00' in page.locator('#remaining').inner_text()
        assert page.locator('#remaining').evaluate('(e)=>getComputedStyle(e).fontWeight')=='600'
        add('income','3000','Allowance','Allowance')
        add('expense','125.50','Lunch','Food','E-wallet')
        assert '2,874.50' in page.locator('#balance').inner_text()
        assert '4,874.50' in page.locator('#remaining').inner_text()
        assert '125.50' in page.locator('#breakdown').inner_text()
        nav('transactions');assert page.locator('#count').inner_text()=='2 entries'
        assert page.locator('.date-group').count()==1
        page.locator('#searchTx').fill('lUnCh');assert page.locator('.transaction').count()==1
        assert page.locator('#count').inner_text()=='1 of 2'
        page.locator('#toggleFilters').click();page.select_option('#filterKind','income');assert page.locator('.transaction').count()==0
        assert 'No matching' in page.locator('#history').inner_text()
        page.locator('#clearFilters').click();assert page.locator('.transaction').count()==2
        page.select_option('#filterPayment','E-wallet');assert page.locator('.transaction').count()==1
        page.select_option('#filterCategory','Food');assert page.locator('.transaction').count()==1
        page.select_option('#filterKind','income');assert page.locator('#filterCategory').input_value()==''
        page.locator('#clearFilters').click()
        page.get_by_role('button',name='Edit Lunch',exact=True).click();page.fill('#amount','150');page.locator('#submitTx').click()
        page.wait_for_function('!document.getElementById("entry").open')
        page.get_by_role('button',name='Edit Lunch',exact=True).click();page.fill('#amount','999');page.locator('#cancel').click()
        page.wait_for_function('!document.getElementById("entry").open')
        assert [t for t in stored()['transactions'] if t['note']=='Lunch'][0]['amount']==15000
        page.get_by_role('button',name='Delete Lunch',exact=True).click();assert page.locator('#count').inner_text()=='1 entry'
        nav('home');assert '3,000.00' in page.locator('#balance').inner_text()
        page.locator('#undoDelete').click();assert '2,850.00' in page.locator('#balance').inner_text()
        nav('transactions');assert page.locator('#count').inner_text()=='2 entries'
        page.get_by_role('button',name='Delete Lunch',exact=True).click()
        page.get_by_role('button',name='Delete Allowance',exact=True).click()
        assert page.locator('#undoDelete').inner_text()=='Undo (2)'
        page.locator('#undoDelete').click();assert page.locator('#count').inner_text()=='1 entry'
        page.locator('#undoDelete').click();assert page.locator('#count').inner_text()=='2 entries'
        page.get_by_role('button',name='Delete Lunch',exact=True).click();page.locator('#dismissNotice').click();assert not page.locator('#undoDelete').is_visible()
        page.fill('#month','2000-01');assert page.locator('#count').inner_text()=='0 entries'
        assert page.locator('#monthLabel').text_content()=='January 2000'
        page.fill('#month',month);assert page.locator('#count').inner_text()=='1 entry'
        assert stored()['budgets'][month]==500000
        print('PASS: navigation, quick entry, calculations, search, combined filters, editing, cancel, deletion, undo across tabs and multiple deletions, month selection.')
        nav('settings');assert not page.locator('#monthControl').is_visible()
        backup={'version':1,'transactions':[{'id':'old','kind':'expense','amount':4500,'note':'Imported expense','category':'Food','payment':'Cash','date':today}],'budgets':{month:10000}}
        def restore(data):
            nav('settings')
            page.locator('#file').set_input_files({'name':'peso-backup-2026-01-01.json','mimeType':'application/json','buffer':json.dumps(data).encode()})
            page.wait_for_function('document.getElementById("file").value === ""')
        restore(backup);assert stored()==backup
        restore({'version':2});assert stored()==backup
        with page.expect_download() as download:
            page.locator('#export').click()
        d=download.value
        assert d.suggested_filename==f'ipont-backup-{today}.json'
        assert json.loads(Path(d.path()).read_text())==backup
        nav('home');assert page.locator('#balance').evaluate('(e)=>e.classList.contains("negative")')
        page.fill('#budget','20');page.locator('#budgetForm button').click()
        assert page.locator('#remaining').evaluate('(e)=>e.classList.contains("negative")')
        print('PASS: Settings, real JSON download, valid/invalid backup restore, negative financial indicators.')
        # Legacy data and separate date groups.
        other_date=month+('-01' if today[-2:]!='01' else '-02')
        legacy={'version':1,'transactions':[dict(backup['transactions'][0],id=provider,note=provider+' purchase',payment=provider,date=today if provider=='GCash' else other_date) for provider in ['GCash','Maya']], 'budgets':{}}
        restore(legacy);nav('transactions');assert page.locator('.date-group').count()==2
        assert page.locator('#history').inner_text().count('E-wallet')==2
        page.get_by_role('button',name='Edit GCash purchase',exact=True).click();assert page.locator('#payment').input_value()=='E-wallet'
        page.fill('#note','Edited purchase');page.locator('#submitTx').click();page.wait_for_function('!document.getElementById("entry").open')
        assert [t['payment'] for t in stored()['transactions']]==['GCash','Maya']
        add('expense','10','New wallet payment','Food','E-wallet');assert stored()['transactions'][-1]['payment']=='E-wallet'
        page.get_by_role('button',name='Edit Maya purchase',exact=True).click();page.select_option('#payment','Cash');page.locator('#submitTx').click();page.wait_for_function('!document.getElementById("entry").open')
        assert stored()['transactions'][1]['payment']=='Cash'
        page.get_by_role('button',name='Delete Edited purchase',exact=True).click();restore(backup);assert not page.locator('#undoDelete').is_visible();assert stored()==backup
        print('PASS: grouped dates, legacy wallet editing, provider retention, undo invalidated by backup restore.')
        layout={'version':1,'transactions':[dict(backup['transactions'][0],id='layout1',note='Clothes',amount=800000,category='Shopping',payment='Bank / debit'),dict(backup['transactions'][0],id='layout2',note='A'*100,amount=99999999900,category='Subscriptions',payment='Credit card')],'budgets':{}}
        restore(layout)
        for width in [320,375,390,430,768,1440]:
            page.set_viewport_size({'width':width,'height':844})
            headers={}; titles={}; typography={}; month_boxes={}
            for view in ['home','transactions','settings']:
                nav(view);assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'),(view,width)
                assert page.locator('.nav-row').evaluate('(e)=>e.scrollWidth<=e.clientWidth'),width
                headers[view]=page.locator('header').bounding_box()
                titles[view]=page.locator('#pageTitle').bounding_box()
                typography[view]=page.locator('#pageTitle').evaluate('(e)=>{const s=getComputedStyle(e);return [s.fontSize,s.fontWeight,s.lineHeight,s.letterSpacing]}')
                month_boxes[view]=page.locator('#monthControl').evaluate('(e)=>{const r=e.getBoundingClientRect();return [r.x,r.y,r.width,r.height]}')
                assert page.locator('#pageTitle').evaluate('(e)=>e.getBoundingClientRect().height<=parseFloat(getComputedStyle(e).lineHeight)+1'),(width,view)
                assert page.locator('h1').count()==1
                assert page.locator('#pageTitle').inner_text()=={'home':'Ipon’t.','transactions':'Transactions','settings':'Settings'}[view]
                assert page.locator('#monthControl').is_visible()==(view!='settings')
                assert page.locator('#monthControl').evaluate('(e)=>e.inert')==(view=='settings')
                assert page.locator('#pageTitle').evaluate('(e)=>e.scrollWidth<=e.clientWidth+1'),(width,view)
                if view!='settings': assert titles[view]['x']+titles[view]['width']<=page.locator('#monthControl').evaluate('(e)=>e.getBoundingClientRect().left')+1
            for view in ['transactions','settings']:
                assert all(abs(headers[view][k]-headers['home'][k])<1 for k in ['x','y','width','height']),(width,view,headers)
                assert typography[view]==typography['home'],(width,view,typography)
                assert all(abs(a-b)<1 for a,b in zip(month_boxes[view],month_boxes['home'])),(width,view,month_boxes)
                assert abs(titles[view]['x']-titles['home']['x'])<1
                assert abs(titles[view]['y']-titles['home']['y'])<1
                assert abs(titles[view]['y']+titles[view]['height']/2-titles['home']['y']-titles['home']['height']/2)<1
            assert page.locator('#export').bounding_box()['height']>=44 and page.locator('#import').bounding_box()['height']>=44
            assert page.locator('.version-value').inner_text()=='1.4.7'
            privacy=page.locator('#privacyDetails');assert not privacy.evaluate('(e)=>e.open')
            privacy.locator('summary').click();assert privacy.evaluate('(e)=>e.open') and privacy.locator('p').is_visible()
            privacy.locator('summary').press('Enter');assert not privacy.evaluate('(e)=>e.open')
            nav('transactions')
            for row in page.locator('.transaction').all():
                box=row.bounding_box();meta=row.locator('.tx-meta').bounding_box();assert abs(meta['width']-box['width'])<2,width
                for button in row.get_by_role('button').all():assert button.bounding_box()['height']>=44
            page.locator('#addTx').click();assert page.locator('#entry').is_visible()
            assert page.locator('#formTitle').inner_text()=='New transaction'
            assert page.evaluate("document.activeElement.id")=='formTitle'
            assert page.locator('#formTitle').evaluate('(e)=>getComputedStyle(e).outlineStyle')=='none'
            controls=page.locator('#txForm input, #txForm select').all()
            heights=[e.bounding_box()['height'] for e in controls]
            assert min(heights)>=44 and max(heights)-min(heights)<1, (width,heights)
            page.keyboard.press('Tab')
            assert page.evaluate("document.activeElement.id")=='cancel'
            assert page.locator('#cancel').evaluate('(e)=>getComputedStyle(e).outlineStyle')!='none'
            assert page.locator('#entry').evaluate('(e)=>e.scrollWidth<=e.clientWidth'),width
            page.keyboard.press('Escape');page.wait_for_function('!document.getElementById("entry").open')
        # Settings footer follows the available space, but remains reachable on small screens.
        for width,height in [(320,568),(390,844),(430,932),(768,1024),(1440,900)]:
            page.set_viewport_size({'width':width,'height':height});nav('settings')
            for inset in [0,34]:
                page.evaluate('(n)=>document.documentElement.style.setProperty("--dock-safe-bottom",n+"px")',inset)
                page.locator('main').evaluate('(e)=>e.scrollTop=0')
                g=page.evaluate("""() => {const m=document.querySelector('main'),f=document.querySelector('.settings-footer'),a=document.querySelector('.settings-section'),r=f.getBoundingClientRect();return {footerTop:r.top,footerBottom:r.bottom,aboutBottom:a.getBoundingClientRect().bottom,mainBottom:m.getBoundingClientRect().bottom,overflow:m.scrollHeight>m.clientHeight+1,align:getComputedStyle(a.querySelector('p')).textAlign}}""")
                assert g['footerTop']>=g['aboutBottom']-1 and g['align']=='left',g
                if not g['overflow']: assert abs(g['mainBottom']-g['footerBottom']-24)<2,g
                else:
                    page.locator('main').evaluate('(e)=>e.scrollTop=e.scrollHeight')
                    assert page.locator('.settings-footer').bounding_box()['y']+page.locator('.settings-footer').bounding_box()['height']<=page.locator('main').bounding_box()['height']+1
                assert page.locator('#addTx').evaluate('(e)=>getComputedStyle(e).backgroundColor')=='rgba(0, 0, 0, 0)'
            page.evaluate('document.documentElement.style.removeProperty("--dock-safe-bottom")')
        print('PASS: adaptive settings footer, readable copy, and compact Add emphasis.')
        # The dock must sit at the viewport bottom without overlaying content.
        for width,height in [(320,568),(390,844),(430,932),(768,1024),(1440,900)]:
            page.set_viewport_size({'width':width,'height':height})
            for inset in [0,34]:
                page.evaluate('(n)=>document.documentElement.style.setProperty("--dock-safe-bottom",n+"px")',inset)
                for view in ['home','transactions','settings']:
                    nav(view)
                    geometry=page.evaluate("""() => {const main=document.querySelector('main'),dock=document.querySelector('#dock'),buttons=[...document.querySelectorAll('.nav-row button')],r=dock.getBoundingClientRect();return {bottom:r.bottom,top:r.top,mainBottom:main.getBoundingClientRect().bottom,padding:parseFloat(getComputedStyle(dock).paddingBottom),heights:buttons.map(b=>b.getBoundingClientRect().height),widths:buttons.map(b=>b.getBoundingClientRect().width),overflow:buttons.some(b=>b.scrollWidth>b.clientWidth),viewport:innerHeight}}""")
                    assert abs(geometry['bottom']-geometry['viewport'])<2,geometry
                    assert abs(geometry['top']-geometry['mainBottom'])<2,geometry
                    assert geometry['padding']==max(6,inset),geometry
                    assert min(geometry['heights'])>=44 and max(geometry['widths'])-min(geometry['widths'])<2,geometry
                    assert not geometry['overflow'],geometry
            page.evaluate('document.documentElement.style.removeProperty("--dock-safe-bottom")')
        # Verify safe-area padding without stacking extra spacing, including short screens.
        for width,height,inset in [(320,568,0),(390,844,34),(430,932,34),(390,460,34)]:
            page.set_viewport_size({'width':width,'height':height})
            page.evaluate('(n)=>document.documentElement.style.setProperty("--dock-safe-bottom",n+"px")',inset)
            page.locator('#addTx').click()
            assert page.locator('#entry').evaluate('(e)=>parseFloat(getComputedStyle(e).paddingBottom)')==max(16,inset)
            assert page.locator('#entry').evaluate('(e)=>e.getBoundingClientRect().bottom<=innerHeight+1')
            page.locator('#submitTx').scroll_into_view_if_needed()
            assert page.locator('#submitTx').is_visible()
            page.keyboard.press('Escape');page.wait_for_function('!document.getElementById("entry").open')
            page.wait_for_function('document.activeElement.id==="addTx"')
        page.evaluate('document.documentElement.style.removeProperty("--dock-safe-bottom")')
        print('PASS: transaction-sheet focus, equal control heights, safe-area spacing and focus restoration.')
        # Verify the standard viewport configuration and iPhone fallback styling.
        assert 'viewport-fit=cover' not in page.locator('meta[name=viewport]').get_attribute('content')
        assert page.locator('meta[name=apple-mobile-web-app-status-bar-style]').count()==0
        page.set_viewport_size({'width':430,'height':873})
        page.evaluate("document.documentElement.classList.add('ios-standalone-notched')")
        assert page.locator('#dock').evaluate('(e)=>parseFloat(getComputedStyle(e).paddingBottom)')==34
        assert page.evaluate("getComputedStyle(document.body).backgroundColor===getComputedStyle(document.querySelector('#dock')).backgroundColor")
        assert page.evaluate("Math.abs(document.querySelector('#dock').getBoundingClientRect().bottom-innerHeight)<2")
        page.set_viewport_size({'width':873,'height':430})
        assert page.locator('#dock').evaluate('(e)=>parseFloat(getComputedStyle(e).paddingBottom)')==21
        page.evaluate("document.documentElement.classList.remove('ios-standalone-notched')")
        assert page.locator('#dock').evaluate('(e)=>parseFloat(getComputedStyle(e).paddingBottom)')==6
        print('PASS: standard viewport, continuous background, simulated standalone iPhone fallback in both orientations.')
        page.set_viewport_size({'width':320,'height':568})
        nav('home')
        page.locator('main').evaluate('(e)=>e.scrollTop=e.scrollHeight')
        assert page.locator('main').evaluate('(e)=>e.scrollTop>0')
        nav('transactions'); assert page.locator('main').evaluate('(e)=>e.scrollTop===0')
        # A notification expands the dock in normal flow rather than covering the list.
        page.get_by_role('button',name='Delete Clothes',exact=True).click()
        assert page.locator('#undoDelete').is_visible()
        assert page.evaluate("Math.abs(document.querySelector('main').getBoundingClientRect().bottom-document.querySelector('#dock').getBoundingClientRect().top)<2")
        page.locator('#undoDelete').click()
        recovered=stored()
        assert recovered['budgets']==layout['budgets'] and recovered['version']==layout['version']
        assert sorted(recovered['transactions'],key=lambda t:t['id'])==sorted(layout['transactions'],key=lambda t:t['id'])
        restore(layout) # Undo restores records, not their array insertion order.
        print('PASS: dock bottom alignment, equal widths, safe-area simulation, content scrolling and undo notice layout.')
        assert stored()==layout
        print('PASS: six screen widths, aligned page-specific headers, inactive hidden month picker, three views and dialog, long descriptions, large amounts, touch targets, Escape dismissal.')
        # Localhost service worker: install then actual offline reload and write.
        if real_origin:
            page.evaluate('navigator.serviceWorker.ready')
            page.wait_for_function('!!navigator.serviceWorker.controller')
            context.set_offline(True);page.reload();assert page.locator('#homeView').is_visible();assert stored()==layout
            add('income','50','Offline allowance','Allowance');assert stored()['transactions'][-1]['note']=='Offline allowance'
            context.set_offline(False);page.reload();assert stored()['transactions'][-1]['note']=='Offline allowance'
            print('PASS: real localhost service worker, offline reload and transaction persistence.')
        else: print("SKIP: live service worker blocked by environment.")
        assert not errors, errors
        context.close()
        recovery=browser.new_context();recovery.add_init_script(f'localStorage.setItem("{KEY}", "broken JSON")')
        r=recovery.new_page();r.on('dialog',lambda d:d.accept())
        if real_origin: r.goto(url)
        else:
            r.evaluate("""() => {let raw='broken JSON'; Object.defineProperty(window,'localStorage',{value:{getItem:()=>raw,setItem:(k,v)=>{raw=v}}})}""")
            r.set_content((ROOT/'index.html').read_text())
        assert r.locator('#storageError').is_visible()
        r.fill('#budget','10');r.locator('#budgetForm button').click();assert r.evaluate(f'localStorage.getItem("{KEY}")')=='broken JSON'
        r.locator('#recoverySettings').click();assert r.locator('#settingsView').is_visible()
        r.locator('#file').set_input_files({'name':'legacy.json','mimeType':'application/json','buffer':json.dumps(backup).encode()})
        r.wait_for_function('document.getElementById("storageError").hidden')
        assert json.loads(r.evaluate(f'localStorage.getItem("{KEY}")'))==backup
        print('PASS: corrupted-storage protection and recovery.')
        browser.close()
finally:
    server.shutdown();server.server_close()
