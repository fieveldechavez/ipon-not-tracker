## 1.5.2
- Replace inline recurring management with a compact summary row and dedicated sheet.
- Create schedules through Add only; preserve editing, pause/resume, deletion and upcoming dates.
- Preserve scheduling logic, storage schema and backups. Update documentation, tests and cache.

## 1.5.1
- Integrate optional Repeat controls into the Add sheet, defaulting to Never.
- Move recurring schedule management to Transactions, behind a compact Recurring control.
- Keep edits to recorded entries separate from schedule edits. Save new schedules and their initial due entries together.
- Add a manual online update check in Settings, with confirmation before reloading.
- Retain existing recurrence logic, storage schema, navigation, and backups. Update documentation, tests, and offline cache.

## 1.5.0
- Added recurring income and expense schedules under Settings, with daily, weekly, monthly, yearly, and custom intervals.
- Added editing, pausing, resuming, and deleting schedules without rewriting previous transactions.
- Automatically record due and missed occurrences with deterministic IDs and persisted processing cursors; deleted occurrences are not recreated on reopening.
- Preserve month-end and leap-day scheduling, skip elapsed paused dates, and show recurring entries in history.
- Extended version-1 JSON backups with optional recurring schedules; retained the existing storage key and older backup support. Added stale-window write protection.
- Preserved the v1.4.8 navigation, headers, manual transaction form, and calculations. Updated cache, documentation, and recurrence regression tests.

## 1.4.8
- Enlarge the Transactions receipt artwork within its existing 24px icon canvas to balance the Home and Settings icons.
- Preserve navigation spacing, label typography, stroke weight, active colors and Add styling.
- Update the version, offline cache and regression checks.

## 1.4.7
- Restore the single page-specific title (Ipon’t., Transactions, Settings) instead of repeating the brand header introduced in v1.4.6.
- Use shared responsive title typography and month selector geometry across tabs; retain the hidden, inert month selector's space on Settings.
- Preserve v1.4.5 transaction sheet and Settings refinements, storage, and financial logic.
- Update regression checks, documentation, and offline cache.

## 1.4.6
- Introduced a repeated brand header and separate page titles (superseded by v1.4.7).

## 1.4.5
- Removed the decorative focus outline from the static transaction-sheet title while preserving initial focus, keyboard navigation, and focus restoration.
- Matched transaction input and select heights at 46px; retained native controls.
- Reduced sheet bottom padding without removing home-indicator clearance.
- Updated documentation, cache and sheet-specific regression checks. Existing financial logic and storage are unchanged.

## 1.4.4
- Replaced duplicate branding and page titles with a single, aligned header per tab.
- Redesigned Settings with grouped backup actions, expandable data and privacy information, and a read-only app version row.
- Kept Ipon’t. branding and tagline in the Settings footer, and labeled the add sheet New transaction.
- Preserved navigation, safe-area layout, storage schema and financial logic.
- Refined Settings with smaller section headings, tighter spacing, and left-aligned explanatory text.
- Moved the centered tagline and version to the bottom of the available Settings area, allowing normal scrolling on shorter screens.
- Reduced the Add action highlight to its icon while preserving equal navigation hit targets and existing safe-area handling.
- Updated documentation, cache, and layout regression checks. Financial logic and the backup schema are unchanged.

## 1.4.3
- Kept the shared header at the same height across Home, Transactions, and Settings by reserving the month selector’s layout space when hidden. The hidden control is inert and cannot receive focus.
- Aligned the Transactions and Settings page titles and added cross-view geometry checks at six viewport widths.
- Updated documentation and the service worker cache. Retained the v1.4.2 bottom navigation and all financial logic.

## 1.4.2
- Addressed the installed iOS web-app viewport gap by removing the full-bleed viewport and deprecated translucent status-bar opt-ins. The app continues to use the browser-reported dynamic viewport height.
- Matched the navigation, page, and system theme backgrounds. Added a conservative home-indicator padding fallback for tall-screen standalone iPhones when the system reports no inset, without summing two insets.
- Updated cache and regression checks. Actual iPhone verification is still required; transaction logic and stored data are unchanged.

## 1.4.1
- Refined bottom navigation with equal-width items, a compact 52px touch target height, and consistent spacing.
- Replaced the fixed dock and estimated content padding with a viewport-height flex layout; the content scrolls independently of the navigation.
- Applied the bottom safe-area inset once and matched the root background to the dock to reduce visible seams on installed mobile apps.
- Updated the service worker cache and added dock geometry regression checks. Financial data, calculations, and backup compatibility are unchanged.

## 1.4.0
- Added persistent bottom navigation for Home, Transactions, and Settings, plus a dedicated Add action.
- Moved transaction entry and editing into a native modal bottom sheet (centered dialog on larger screens).
- Grouped monthly transaction history by date, with Today and Yesterday labels when applicable.
- Added case-insensitive search and combinable type, category, and payment method filters for the selected month. Dashboard totals remain unfiltered.
- Added session-only undo for multiple deletions, restoring one transaction at a time in reverse deletion order. Dismissing undo, reloading, or restoring a backup clears undo history.
- Moved backup controls, disclaimer, tagline, and version information to Settings.
- Retained the original storage key, backup schema, financial calculations, legacy E-wallet compatibility, and PWA identity. Updated the cache version.
- Updated regression checks and retained the user's README as the documentation baseline.

## 1.3.7
- Gave transaction metadata the full row width, keeping payment method labels together.
- Tightened transaction spacing while retaining accessible Edit and Delete buttons.
- Renamed exported JSON backups to `ipont-backup-YYYY-MM-DD.json` to match the app branding.
- Preserved the existing storage key and backup schema, including compatibility with older Peso backups.
- Updated the service worker cache revision; preserved financial calculations.

## 1.3.6
- Justified the footer disclaimer while keeping the tagline and version centered.
- Updated the service worker cache version.

## 1.3.5
- Rebranded Peso to Ipon’t. in the app header, browser title, and install metadata.
- Added a new green monogram icon and the tagline “Track expenses. Pretend to save.”
- Preserved the application ID, URL scope, storage key, schema, and existing payment and budget logic.
- Updated the offline cache and installation documentation.

## 1.3.4
- Made the unset budget status regular-weight and muted, with semibold monetary values.
- Added a centered iOS month label while keeping the native picker interactive.
- Added a high-contrast negative cash flow color.
- Preserved budget calculations, E-wallet compatibility, and the existing data schema; bumped the offline cache.

## 1.3.3
- Consolidated GCash and Maya into E-wallet in the payment selector and transaction history.
- Kept legacy payment values readable, editable, and exportable without rewriting historical records.
- Bumped the offline cache version.

## 1.3.2
- Centered the dashboard month label in the native month input and reduced the control width.
- Updated the offline cache version and deployment documentation.

## 1.3.1
- Fixed monthly budget Save button alignment on mobile by using a dedicated two-column layout.
- Added a divider between the Expenses by category and Transactions sections for clearer separation.

# Changelog

## 1.3.0
- Refined the existing dark green interface, reducing unnecessary card borders and standardizing spacing, typography, control sizing, and focus treatment.
- Improved mobile date/month controls, amount prefix, form feedback, and transaction row wrapping.
- Added accessible names to transaction actions and budget progress.
- Protected unreadable local data against accidental overwrite; export preserves the raw unreadable payload and valid restore unlocks edits.
- Kept the `peso-tracker-v1` storage key and backup schema version 1 unchanged.
- Bumped the service-worker cache and requested fresh files during installation; retained network-first loading and offline shell fallback.
- Added browser regression checks and version display.

## Previous (uploaded baseline)
- Cache name `peso-v1.2`; no explicit application version shown.
