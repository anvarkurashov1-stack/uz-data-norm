# Changelog

All notable changes to `uz-data-norm` are documented in this file.

## [2.1.4] - 2026-11-18
### Added
- Added `parse_soliq_qr` helper for extracting TIN, receipt ID, and fiscal signs from OFD receipt URLs.
- Added unit test coverage for OQ (`20`) and Uztelecom (`77`) mobile prefixes.

## [2.1.0] - 2026-09-04
### Fixed
- Fixed uppercase capitalization on digraphs (`Ш`, `Ч`, `Ю`, `Я`) at the start of mixed-case words in `to_latin`.
- Stripped non-breaking spaces and hidden Unicode directional marks before phone regex validation.

## [2.0.0] - 2026-06-12
### Changed
- Removed external regex dependencies; library is now 100% standard-library only.
- Standardized error raising to `ValueError` across all validators.
