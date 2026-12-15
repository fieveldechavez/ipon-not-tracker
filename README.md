# Ipon’t.

**Track expenses. Pretend to save.**

Ipon’t. is a lightweight, mobile-first personal expense tracker built for everyday spending in Philippine pesos (PHP). Record your allowance, track expenses, and manage a monthly budget without creating an account or connecting a bank.

Originally named Peso, the app is designed for personal use and can be installed on an iPhone as a Progressive Web App (PWA).

**Live app:** [Open Ipon’t.](https://fieveldechavez.github.io/ipon-not-tracker/)

**Current version:** 1.3.6

## Features

- Record, edit, and delete income and expense transactions.
- View monthly net cash flow, income, and total expenses.
- Monitor today's spending and spending for the current Monday–Sunday week.
- Set an independent monthly spending budget and track the remaining amount.
- View expenses grouped by category and browse transaction history by month.
- Record payments using Cash, E-wallet, Bank / debit, Credit card, or Other.
- Export and restore transactions and budgets using JSON backups.
- Use the app offline after a successful online installation and caching of its files.
- Enjoy a responsive dark interface with native mobile input controls.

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

### Run locally

No build step or runtime dependencies are required. Open `index.html` in a browser for a basic preview. For a more reliable local development environment, run a static server from the project directory:

```bash
python -m http.server 8000
```

Then open `http://localhost:8000` in your browser. Browser storage behavior may differ when opening files directly with `file://`. Service workers require a secure context, such as HTTPS or localhost.

### Deploy with GitHub Pages

1. Upload the web application files to the repository root, keeping the directory structure intact.
2. In the repository, open **Settings → Pages**.
3. Under **Build and deployment**, select **Deploy from a branch**.
4. Select the `main` branch and `/ (root)` folder, then save.
5. Open the published URL after deployment succeeds.

### Update an existing installation

1. Export a backup from the existing app before updating.
2. Replace `index.html`, `sw.js`, `manifest.webmanifest`, and the app icon files in the existing repository. Keep the same deployment URL.
3. Commit the changes and confirm the Pages deployment succeeds.
4. Open the deployed site online in Safari, then close and reopen the Home Screen app while connected.
5. Check the version at the bottom of the app and verify that your transactions and budgets are intact.
6. Test an offline launch after the updated app loads successfully online.

The installed icon or Home Screen name may remain cached by iOS. Do not remove the app or clear website data merely to refresh its branding.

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

The included regression script uses Python and Playwright with Chromium and mocked browser storage. It covers transaction management, calculations, monthly filtering, backup handling, legacy payment compatibility, corrupted-data protection, and responsive layouts.

Install the test dependency:

```bash
python -m pip install playwright
```

The current script expects Chromium at `/usr/bin/chromium`. Adjust `executable_path` in `tests/check_app.py` to match your local Chromium installation, then run:

```bash
python tests/check_app.py
```

These tests do not substitute for checking native iOS controls, Home Screen installation, or live service worker behavior on an actual iPhone.

## Design guidelines

The project prioritizes a mobile-first layout, accessible controls, consistent typography and spacing, and minimal runtime dependencies. The following resources guide interface development and refinement:

- [Impeccable](https://github.com/pbakaus/impeccable)
- [Hallmark](https://github.com/nutlope/hallmark)
- [shadcn/ui](https://ui.shadcn.com/)

These are design references, not required runtime libraries.

## Version history

See [CHANGELOG.md](CHANGELOG.md) for the complete release history, including the transition from Peso to Ipon’t. in v1.3.5.

---

*Made for keeping track of where the money went.*
