IPON’T. EXPENSE TRACKER
1. To preview, open index.html in a desktop browser. Browser storage on file:// may vary.
2. For iPhone installation, host all web files together on an HTTPS static hosting service (e.g. GitHub Pages). Do not upload financial backup files. GitHub Pages free public repositories expose source code, not device-local data.
3. Open the deployed URL in iPhone Safari, Share > Add to Home Screen > Open as Web App (if shown) > Add.
4. Launch from the Home Screen while connected once; the service worker caches the files for offline use.
5. Data is device-local, not encrypted by the app, not synced, and may be deleted if site data is cleared. Export backups regularly and store securely. Import replaces current entries, budgets, and recurring schedules after confirmation.
Monthly income minus expenses is not an account balance. Current day/week are independent of the selected dashboard month. Monday is the start of the week. Budget of zero clears the budget. Credit card spending is recorded once, at purchase.

VERSION 1.5.2 — UPDATING AN EXISTING INSTALLATION
1. In the existing deployed app, export a backup from Data & backup (now under Settings) and store it privately before changing files.
2. Extract this ZIP. Upload index.html, sw.js, manifest.webmanifest, ipont-192.png, and ipont-512.png in the SAME GitHub Pages repository and folder. Keep the existing repository URL. README.txt and CHANGELOG.md are documentation. The tests folder is optional for deployment.
3. Commit and wait for the Pages deployment to succeed. Open the same URL online in Safari. Fully close and reopen the Home Screen app online to allow the updated service worker to take control. Check App version (1.5.2) in Settings → About. Use Check for updates to look for a newer deployed version while online.
4. The installed iPhone icon/name may remain cached by iOS even after the page updates. Do not remove the app just to refresh the branding; confirm your backup and current data first.
5. Verify that existing transactions and budgets appear, then check an offline launch. Do not clear Safari website data or remove the installed app just to update it. If the update does not appear, keep your backup and troubleshoot before clearing anything.

The app uses the same local storage key and version-1 backup format, with an optional recurring schedule array. Older backups remain supported. Data is tied to the origin and browser storage context; changing URL origins or reinstalling may expose a different storage context. If saved data cannot be read, editing is blocked until a valid backup is restored. Export in recovery mode copies the raw unreadable data for possible recovery; that raw file may not be a valid restorable backup.

RECURRING TRANSACTIONS
Tap Add and choose a Repeat option (Never is the default for one-time transactions). Choose income/expense, amount, category, payment method, and first payment date. Manage schedules under Transactions > Recurring transactions. Due entries are recorded on opening the app, not in the background. Choose a future date if already recorded manually. Paused schedules skip elapsed dates; editing or deleting a schedule does not alter recorded transactions. Backups include schedules. See README.md for details.

TESTING
The included Python Playwright test uses Chromium, attempting localhost first and falling back to mocked localStorage if browser policy blocks navigation. Run python tests/check_app.py on a machine with Playwright and Chromium installed (set CHROMIUM_PATH as needed). It checks navigation, quick entry, date grouping, filters, undo, and the core transaction and backup flows. No dependencies are needed to run the app itself. Also run python tests/check_recurring.py for recurrence and date-boundary checks. Real Safari and live service-worker behavior must be checked after deployment.
