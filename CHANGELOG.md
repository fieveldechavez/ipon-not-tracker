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
