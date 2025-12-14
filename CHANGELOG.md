# Changelog

All notable changes to JagMac will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.01.00] - 2024-12-14

### Added - Initial Public Release
- 🎉 First public release of JagMac
- 🧹 30+ cleanup categories for comprehensive Mac maintenance
- 🎨 Beautiful dark-themed GUI with tkinter
- 🔍 Real-time size scanning of cleanup targets
- ✅ Safe confirmation dialogs before any cleanup operation
- 📝 Detailed logging of all operations
- 🎨 Category filtering system (All, Browsers, Dev, Apps, Xcode, System, Files)
- 📊 CSV export functionality for cleanup reports
- 📅 Scheduled automatic cleanups (daily, weekly, monthly)
- 🎨 4 custom themes (Dark Blue, Dark Purple, Light, Dark Green)
- 📜 Cleanup history tracking and viewer
- ⚙️ Auto-export option in settings
- 📂 Menu bar with File, Tools, and Help menus

### Cleanup Categories
#### Browsers (6 categories)
- Chrome, Safari, Firefox, Brave, Edge browser caches
- Optional browser history cleaning

#### Development Tools (8 categories)
- NPM Cache (Node.js)
- Yarn Cache
- Python Pip Cache
- CocoaPods Cache (iOS development)
- Gradle Cache (Android development)
- Composer Cache (PHP development)
- Maven Cache (Java development)
- Cargo Cache (Rust development)

#### Applications (9 categories)
- Spotify streaming cache
- Discord chat cache
- Slack workspace cache
- Microsoft Teams cache
- Zoom meeting cache
- Adobe Creative Cloud cache
- Steam download cache
- Dropbox sync cache
- iOS device backups

#### Xcode & iOS Development (3 categories)
- Xcode DerivedData (build artifacts)
- Xcode Archives (old app archives)
- iOS Simulator data

#### System (6 categories)
- User log files
- System logs (with sudo)
- Trash bin
- QuickLook thumbnail cache
- Application saved states
- Old screenshots (30+ days)

#### Files (4 categories)
- Old Downloads (30+ days)
- Old Downloads (90+ days)
- Old Desktop files (90+ days)
- Large documents (100MB+)

### Features
- ✨ Interactive category selection with checkboxes
- ✨ "Select All" and "Clear All" buttons
- ✨ Size display for each category before cleaning
- ✨ Safe push helper script for contributors
- ✨ Comprehensive README with installation instructions
- ✨ MIT License with proper copyright attribution
- ✨ Contributing guidelines for open source collaboration

### Documentation
- 📖 Comprehensive README.md with full feature documentation
- 📋 Detailed DISCLAIMER section for user safety
- 📄 MIT License with Jag Journey, LLC copyright
- 🤝 CONTRIBUTING.md with contribution guidelines
- 🔒 .gitignore for proper Git management

### Legal & Branding
- © Copyright 2024 Jag Journey, LLC
- Website: https://www.jagjourney.com
- Support: GitHub Issues
- Donations: https://jagjourney.com/donate

### Technical Details
- Python 3 (pre-installed on macOS)
- tkinter GUI (no additional dependencies)
- Compatible with macOS 10.15 (Catalina) and later
- Uses native macOS commands for cleanup operations
- Automatic logging to `~/Documents/JagMac/logs/`
- Configuration saved to `~/Documents/JagMac/config/`
- CSV exports saved to `~/Documents/JagMac/exports/`

### Security & Safety
- No data collection or transmission
- No sudo required for most operations
- Open source - code is fully auditable
- Detailed logging of all actions
- Safe confirmation required before cleanup
- Never deletes user documents without explicit selection

---

## Version History

- **v0.01.00** (2024-12-14) - Initial public release with 30+ categories
- Future releases will be documented here

---

## Download

Download the latest release from:
- [GitHub Releases](https://github.com/jagjourney/jagmac/releases)
- [Download ZIP](https://github.com/jagjourney/jagmac/archive/refs/heads/main.zip)

## Support

For issues, feature requests, or questions:
- [Open an issue](https://github.com/jagjourney/jagmac/issues)
- Check existing issues first

## Donate

Support JagMac development:
- [Donate to Jag Journey](https://jagjourney.com/donate)

---

**Made with ❤️ by [Jag Journey, LLC](https://www.jagjourney.com)**
