# 🧹 JagMac v2.0 - Advanced Mac Cleanup Tool

A powerful, beautiful, and feature-rich macOS cleanup utility with an intuitive GUI. Keep your Mac clean, fast, and optimized!

![JagMac](https://img.shields.io/badge/Platform-macOS-blue)
![Version](https://img.shields.io/badge/version-2.0-green)
![License](https://img.shields.io/badge/license-MIT-orange)

## ✨ Features

### 🎯 Core Features
- **30+ Cleanup Categories** - Comprehensive coverage of system areas
- **Beautiful GUI** - Modern, intuitive dark-themed interface
- **Real-time Scanning** - See exactly what's taking up space
- **Safe & Controlled** - Choose exactly what to clean
- **Detailed Logging** - Every action is logged with timestamps
- **Category Filtering** - Browse by Browsers, Dev, Apps, System, Files, Xcode

### 📊 Advanced Features (v2.0)
- **CSV Export** - Export cleanup reports for analysis
- **Scheduled Cleanups** - Set automatic daily, weekly, or monthly cleanups
- **Custom Themes** - 4 built-in themes (Dark Blue, Purple, Green, Light)
- **Cleanup History** - Track all your cleanups over time
- **Auto-Export** - Automatically export reports after cleanup

## 🗂️ What JagMac Cleans

### 🌐 Browsers (6 categories)
- Chrome, Safari, Firefox, Brave, Edge caches
- Optional browser history cleaning

### 💻 Development Tools (8 categories)
- NPM, Yarn, Pip, CocoaPods, Gradle, Composer, Maven, Cargo caches
- Package manager cleanup

### 📱 Applications (9 categories)
- Spotify, Discord, Slack, Teams, Zoom, Adobe, Steam, Dropbox caches
- iOS device backups

### 🛠️ Xcode & iOS (3 categories)
- DerivedData, Archives, Simulator data
- Frees up HUGE amounts of space!

### 🖥️ System (6 categories)
- User & system logs
- Trash
- QuickLook thumbnails
- App saved states
- Old screenshots

### 📁 Files (4 categories)
- Old downloads (30/90 days)
- Old desktop files
- Large documents

**Total: 30+ cleanup categories!**

## 🚀 Quick Start

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/jagmac.git
   cd jagmac
   ```

2. **Run JagMac:**
   ```bash
   python3 jagmac_v2.py
   ```

Or simply double-click `jagmac_v2.py` if you've made it executable.

### First Use

1. Click **"🔍 Scan Sizes"** to scan your Mac
2. Check the boxes for items you want to clean
3. Click **"🧹 Clean Selected"**
4. Confirm and watch it clean!

## 📸 Screenshots

*Coming soon - Add screenshots of your GUI here!*

## 🎨 Themes

JagMac includes 4 beautiful built-in themes:

- **Dark Blue** (Default) - Professional blue accent
- **Dark Purple** - Elegant purple theme
- **Light** - Clean light theme for daytime use
- **Dark Green** - Nature-inspired green theme

Access themes via: **Tools → Customize Theme**

## 📅 Scheduling

Set up automatic cleanups:

1. Go to **Tools → Schedule Cleanup**
2. Enable automatic cleanup
3. Choose frequency:
   - Daily
   - Weekly (Recommended)
   - Monthly

JagMac will run cleanups automatically in the background!

## 📊 CSV Export

Export your cleanup reports:

- **Manual:** File → Export Logs to CSV
- **Auto:** Enable in Settings for automatic export after each cleanup

Reports include:
- Timestamp
- Items cleaned
- Size before cleaning
- Categories

Perfect for tracking space savings over time!

## 🔧 Requirements

- **macOS** 10.15 or later
- **Python 3** (pre-installed on macOS)
- **tkinter** (pre-installed with macOS Python)

No additional dependencies required!

## 📂 Project Structure

```
JagMac/
├── jagmac_v2.py          # Main application (v2.0)
├── jagmac.py             # Legacy version (v1.0)
├── logs/                 # Cleanup logs
│   └── cleanup_*.log
├── config/               # App configuration
│   └── config.json
├── exports/              # CSV exports
│   └── cleanup_report_*.csv
├── README.md             # This file
└── LICENSE               # MIT License
```

## 🛡️ Safety

JagMac is designed to be safe:

- ✅ **Confirmation required** before any cleanup
- ✅ **Never deletes user documents** without explicit selection
- ✅ **Detailed logging** of all actions
- ✅ **Selective cleaning** - you choose what to remove
- ✅ **No sudo required** for most operations
- ✅ **Caches regenerate** automatically when needed

## 🤝 Contributing

Contributions are welcome! Feel free to:

- Report bugs
- Suggest new features
- Submit pull requests
- Share cleanup categories ideas

## 📝 Changelog

### v2.0 (Latest)
- ✨ Added 30+ cleanup categories
- ✨ CSV export functionality
- ✨ Scheduled automatic cleanups
- ✨ Custom theme support (4 themes)
- ✨ Category filtering
- ✨ Cleanup history tracking
- ✨ Auto-export option
- 🎨 Enhanced UI with better organization

### v1.0
- 🎉 Initial release
- 24 cleanup categories
- Basic GUI
- Logging support

## 🐛 Known Issues

- Scheduled cleanups require launchd configuration (automated in v2.0)
- Some system-level cleanups may require admin password

## 📄 License

MIT License - See [LICENSE](LICENSE) file for details.

## 💬 Support

If you encounter any issues or have questions:

1. Check the logs in `~/Documents/JagMac/logs/`
2. Open an issue on GitHub
3. Make sure you're running the latest version

## ⭐ Star This Repo!

If you find JagMac useful, please give it a star! It helps others discover this tool.

---

**Made with ❤️ for the macOS community**

*Keep your Mac clean and fast!* 🚀
