# Ipon’t.

**Track expenses. Pretend to save.**

Ipon’t. is a lightweight, mobile-first personal expense tracker built for everyday spending in Philippine pesos (PHP). Record your allowance, track expenses, and manage a monthly budget without creating an account or connecting a bank.

Originally named Peso, the app is designed for personal use and can be installed on an iPhone as a Progressive Web App (PWA).

**Live app:** [Open Ipon’t.](https://fieveldechavez.github.io/ipon-not-tracker/)

**Current version:** 1.4.7

## Features

- Record and edit income and expense transactions in a quick-entry sheet accessible from every screen.
- Delete transactions and undo recent deletions while the app remains open.
- Navigate between Home, Transactions, and Settings using the bottom navigation.
- View monthly net cash flow, income, and total expenses.
- Monitor today's spending and spending for the current Monday–Sunday week.
- Set an independent monthly spending budget and track the remaining amount.
- View expenses grouped by category and browse transaction history by month, grouped by date.
- Search transactions and combine type, category, and payment method filters within the selected month.
- Record payments using Cash, E-wallet, Bank / debit, Credit card, or Other.
- Export and restore transactions and budgets using JSON backups in Settings.
- Use the app offline after a successful online installation and caching of its files.
- Enjoy a responsive dark interface with native mobile input controls.

## Using the app

- **Home:** View cash flow, daily and weekly spending, the monthly budget, and the category breakdown.
- **Transactions:** Browse entries grouped by date, newest dates first. Search descriptions, categories, payment methods, dates, or transaction types. Use Filters to narrow the list and Clear filters to reset the search and filters. The selected month is shared with Home; filters do not change dashboard totals.
- **Add:** Open the quick-entry sheet from any screen. Enter the transaction details and save, or cancel without saving. Edit opens the same sheet with the transaction's existing values.
- **Undo:** Deletion takes effect immediately. Tap Undo to restore the most recently deleted transaction, including its original ID and payment method. Multiple deletions can be undone one at a time, newest deletion first. Undo history is session-only and is cleared when dismissed, the page reloads or closes, or a backup is successfully restored. Backups contain only currently saved records, not pending undo history.
- **Settings:** Export or restore a JSON backup, expand Data & privacy to read the disclaimer, and check App version in the About group.

## How the calculations work

| Metric | Calculation |
| --- | --- |
| Monthly net cash flow | Monthly income − monthly expenses |
| Monthly budget remaining | Monthly budget − monthly expenses |
| Budget usage | Monthly expenses ÷ monthly budget × 100% |

The monthly budget is a spending target, not a bank balance or a limit on recorded income. For example, if you receive ₱1,000 in allowance, set a ₱2,000 budget, and spend ₱500, your net cash flow is ₱500 and your remaining budget is ₱1,500.

Daily and weekly spending always refer to the current day and week, regardless of the selected dashboard month. Setting a budget to zero clears it. Record credit card expenses at the time of purchase rather than recording them again when paying the card bill.

## Getting started

### Install on iPhone

1. Open [Ipon’t.](https://fieveldechavez.github.io/ipon-not-tracker/) in Safari.
2. Tap **Share** and select **Add to Home Screen**.
3. Enable **Open as Web App**, if shown, and tap **Add**.
4. Launch Ipon’t. from the Home Screen while connected to the internet so the app can cache its files for offline use.

### Install on Android

1. Open [Ipon’t.](https://fieveldechavez.github.io/ipon-not-tracker/) in Chrome.
2. Open the three-dot menu and select **Install and create shortcut**, **Install app**, or **Add to Home screen**, depending on the Chrome version.
3. Choose **Install** if offered. Launch Ipon’t. while online to allow its files to cache.

### Run locally

No build step or runtime dependencies are required. Open `index.html` in a browser for a basic preview. For a more reliable local development environment, run a static server from the project directory:

```bash
python -m http.server 8000
```

Then open `http://localhost:8000` in your browser. Browser storage behavior may differ when opening files directly with `file://`. Service workers require a secure context, such as HTTPS or localhost.

## Technology stack

| Technology | Purpose |
| --- | --- |
| HTML5 | Application structure and native form controls |
| CSS3 | Responsive layout and visual design |
| Vanilla JavaScript | Transaction management, calculations, and application logic |
| localStorage | Device-local persistence |
| Web App Manifest | Installable application metadata |
| Service Worker | Offline application shell |
| GitHub Pages | Static hosting |

The app has no backend, account system, database server, or external runtime dependencies.

## Project structure

```text
.
├── index.html              # Interface, styling, and application logic
├── sw.js                   # Service worker and offline cache
├── manifest.webmanifest    # PWA configuration
├── ipont-192.png            # Application icon (192 × 192)
├── ipont-512.png            # Application icon (512 × 512)
├── .nojekyll               # Static GitHub Pages configuration
├── tests/
│   └── check_app.py         # Chromium regression checks
├── CHANGELOG.md            # Version history
├── README.txt              # Original installation and update notes
└── README.md               # Project documentation
```

## Data and privacy

Transactions and budgets are stored locally in the browser using the existing `peso-tracker-v1` storage key. The application retains the version 1 backup schema for compatibility with earlier Peso releases. Existing GCash and Maya transactions display as E-wallet while retaining their original provider information unless the payment method is changed.

- Financial records are not synchronized between devices or browser storage contexts.
- The app does not encrypt its stored data or exported backups.
- Clearing website data, reinstalling the app, or changing the deployment origin may result in loss of access to saved records.
- Export backups regularly and store them privately. Do not commit financial backups to a public repository.
- Restoring a valid backup replaces the current transactions and budgets after confirmation.
- If existing data cannot be read, the app blocks edits to protect it from accidental overwrite. Recovery-mode export preserves the original unreadable data, which may not itself be a valid restorable backup.

## Testing

The included regression script uses Python and Playwright with Chromium. It checks navigation, quick entry, editing, date grouping, search and combined filters, multiple-deletion undo, calculations, backup handling, legacy payment compatibility, corrupted-data protection, and responsive layouts. It attempts a local HTTP origin for offline and persistence checks and falls back to mocked storage if localhost navigation is blocked by browser policy.

Install the test dependency:

```bash
python -m pip install playwright
```

The script uses Chromium at `/usr/bin/chromium` if available. Set the `CHROMIUM_PATH` environment variable to use another installation, or install the bundled browser with `python -m playwright install chromium`. Run:

```bash
python tests/check_app.py
```

These tests do not substitute for checking native iOS or Android controls, Home Screen installation, or live service worker behavior on an actual phone. The regression suite also checks navigation positioning, independent content scrolling, simulated safe-area spacing, and consistent page-specific header alignment across tabs. Version 1.4.2 uses the standard viewport and automatic iOS status-bar styling to address reported WebKit viewport gaps; a conservative home-indicator padding fallback is applied on tall-screen installed iPhones. Actual phone verification remains necessary.

## Version history

See [CHANGELOG.md](CHANGELOG.md) for the complete release history, including the transition from Peso to Ipon’t. in v1.3.5.

