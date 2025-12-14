# 🧹 JagMac v0.01.00 - Advanced Mac Cleanup Tool

<div align="center">

![JagMac](https://img.shields.io/badge/Platform-macOS-blue)
![Version](https://img.shields.io/badge/version-0.01.00-green)
![License](https://img.shields.io/badge/license-MIT-orange)

**A powerful, beautiful, and feature-rich macOS cleanup utility**

Keep your Mac clean, fast, and optimized!

[Download](https://github.com/jagjourney/jagmac/releases) • [Report Bug](https://github.com/jagjourney/jagmac/issues) • [Donate](https://jagjourney.com/donate)

</div>

---

## ⚠️ Disclaimer

**USE AT YOUR OWN RISK**

This software is provided "as is" without warranty of any kind, express or implied. Jag Journey, LLC and its contributors are not responsible for any data loss, system damage, or other issues that may arise from using this software. Always backup your important data before performing cleanup operations.

By using JagMac, you agree that:
- You understand the cleanup operations being performed
- You accept full responsibility for any consequences
- You will not hold Jag Journey, LLC liable for any damages
- You have read and agreed to the [LICENSE](LICENSE)

**For support, please visit:** [GitHub Issues](https://github.com/jagjourney/jagmac/issues)

---

## ✨ Features

### 🎯 Core Features
- **30+ Cleanup Categories** - Comprehensive coverage of system areas
- **Beautiful GUI** - Modern, intuitive dark-themed interface
- **Real-time Scanning** - See exactly what's taking up space
- **Safe & Controlled** - Choose exactly what to clean
- **Detailed Logging** - Every action is logged with timestamps
- **Category Filtering** - Browse by Browsers, Dev, Apps, System, Files, Xcode

### 📊 Advanced Features
- **CSV Export** - Export cleanup reports for analysis
- **Scheduled Cleanups** - Set automatic daily, weekly, or monthly cleanups
- **Custom Themes** - 4 built-in themes (Dark Blue, Purple, Green, Light)
- **Cleanup History** - Track all your cleanups over time
- **Auto-Export** - Automatically export reports after cleanup

---

## 🗂️ What JagMac Cleans

<details>
<summary><b>🌐 Browsers (6 categories)</b></summary>

- Chrome Cache
- Safari Cache
- Firefox Cache
- Brave Cache
- Edge Cache
- Optional browser history cleaning

</details>

<details>
<summary><b>💻 Development Tools (8 categories)</b></summary>

- NPM Cache (Node.js)
- Yarn Cache
- Python Pip Cache
- CocoaPods Cache (iOS)
- Gradle Cache (Android)
- Composer Cache (PHP)
- Maven Cache (Java)
- Cargo Cache (Rust)

</details>

<details>
<summary><b>📱 Applications (9 categories)</b></summary>

- Spotify Cache
- Discord Cache
- Slack Cache
- Microsoft Teams Cache
- Zoom Cache
- Adobe Creative Cloud Cache
- Steam Download Cache
- Dropbox Cache
- iOS Device Backups

</details>

<details>
<summary><b>🛠️ Xcode & iOS (3 categories)</b></summary>

- Xcode DerivedData
- Xcode Archives
- iOS Simulator Data

*Can free up HUGE amounts of space!*

</details>

<details>
<summary><b>🖥️ System (6 categories)</b></summary>

- User Log Files
- System Logs
- Trash
- QuickLook Thumbnails
- Application Saved States
- Old Screenshots

</details>

<details>
<summary><b>📁 Files (4 categories)</b></summary>

- Old Downloads (30+ days)
- Old Downloads (90+ days)
- Old Desktop Files
- Large Documents (100MB+)

</details>

**Total: 30+ cleanup categories!**

---

## 🚀 Quick Start

### Installation

1. **Download JagMac:**
   ```bash
   git clone https://github.com/jagjourney/jagmac.git
   cd jagmac
   ```

2. **Run JagMac:**
   ```bash
   python3 jagmac_v2.py
   ```

   Or simply double-click `jagmac_v2.py` if executable.

**Note:** You can also [download the latest release as a ZIP file](https://github.com/jagjourney/jagmac/archive/refs/heads/main.zip).

### First Use

1. Click **"🔍 Scan Sizes"** to scan your Mac
2. Use filters to browse categories
3. Check the boxes for items you want to clean
4. Click **"🧹 Clean Selected"**
5. Confirm and watch it clean!

---

## 📸 Screenshots

*Coming soon - Screenshots will be added in future releases*

---

## 🎨 Themes

JagMac includes 4 beautiful built-in themes:

| Theme | Description |
|-------|-------------|
| **Dark Blue** (Default) | Professional blue accent theme |
| **Dark Purple** | Elegant purple color scheme |
| **Light** | Clean light theme for daytime use |
| **Dark Green** | Nature-inspired green theme |

**Access themes:** Tools → Customize Theme

---

## 📅 Scheduling

Set up automatic cleanups:

1. Go to **Tools → Schedule Cleanup**
2. Enable automatic cleanup
3. Choose frequency:
   - **Daily** - Clean every day
   - **Weekly** (Recommended) - Clean once per week
   - **Monthly** - Clean once per month

JagMac will run cleanups automatically in the background using macOS launchd!

---

## 📊 CSV Export

Export your cleanup reports for analysis:

### Manual Export
**File → Export Logs to CSV**

### Automatic Export
Enable in **Settings** for automatic export after each cleanup

### Report Contents
- Timestamp of cleanup
- Items cleaned
- Size before cleaning
- Category grouping

Perfect for tracking space savings over time!

---

## 🔧 Requirements

- **macOS** 10.15 (Catalina) or later
- **Python 3** (pre-installed on macOS)
- **tkinter** (pre-installed with macOS Python)

**No additional dependencies required!**

---

## 📂 Project Structure

```
JagMac/
├── jagmac_v2.py          # Main application (v0.01.00)
├── jagmac.py             # Legacy version (v1.0)
├── logs/                 # Cleanup logs (auto-created)
│   └── cleanup_*.log
├── config/               # App configuration (auto-created)
│   └── config.json
├── exports/              # CSV exports (auto-created)
│   └── cleanup_report_*.csv
├── README.md             # This file
├── CHANGELOG.md          # Version history
├── LICENSE               # MIT License
├── CONTRIBUTING.md       # Contribution guidelines
├── PUSH_TO_GITHUB.sh     # Safe GitHub push helper
└── .gitignore           # Git ignore rules
```

---

## 🛡️ Safety Features

JagMac is designed with safety in mind:

- ✅ **Confirmation required** before any cleanup operation
- ✅ **Never deletes user documents** without explicit selection
- ✅ **Detailed logging** of all actions with timestamps
- ✅ **Selective cleaning** - you choose exactly what to remove
- ✅ **No sudo required** for most operations
- ✅ **Caches regenerate** automatically when needed
- ✅ **Open source** - inspect the code yourself

### What JagMac Does NOT Do

- ❌ Does not delete files without confirmation
- ❌ Does not require admin access for most operations
- ❌ Does not collect or transmit any user data
- ❌ Does not install background services without permission
- ❌ Does not modify system files

---

## 🤝 Contributing

We welcome contributions! See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

Ways to contribute:
- 🐛 Report bugs via [GitHub Issues](https://github.com/jagjourney/jagmac/issues)
- ✨ Suggest new features
- 📝 Improve documentation
- 🔧 Submit pull requests
- 💡 Share cleanup category ideas

---

## 💖 Support This Project

JagMac is free and open source. If you find it useful, please consider:

- ⭐ **Star this repository** to help others discover it
- 💰 **Make a donation** at [jagjourney.com/donate](https://jagjourney.com/donate)
- 📢 **Share** with other Mac users
- 🐛 **Report issues** to help improve JagMac

Every contribution helps us continue developing great tools!

---

## 📝 Changelog

### v0.01.00 (Latest - December 2024)
- 🎉 **Initial public release**
- ✨ 30+ cleanup categories
- ✨ CSV export functionality
- ✨ Scheduled automatic cleanups (daily/weekly/monthly)
- ✨ Custom theme support (4 themes included)
- ✨ Category filtering system
- ✨ Cleanup history tracking
- ✨ Auto-export option
- ✨ Enhanced menu bar (File, Tools, Help)
- 🎨 Beautiful dark-themed GUI
- 🎨 Color-coded category groups

For complete version history, see [CHANGELOG.md](CHANGELOG.md)

---

## 🐛 Known Issues

- Scheduled cleanups require launchd configuration (automatically handled by the app)
- Some system-level cleanups may require admin password
- Large file scans may take time on slower systems
- First time running may require right-click → Open on macOS (Gatekeeper security)

**Found a bug?** Report it on [GitHub Issues](https://github.com/jagjourney/jagmac/issues)

---

## 📄 License

MIT License

Copyright © 2024 Jag Journey, LLC

See [LICENSE](LICENSE) file for full details.

---

## 💬 Support & Community

### Need Help?

1. **Check the logs:** `~/Documents/JagMac/logs/`
2. **Read the docs:** You're here! 📖
3. **Search issues:** [GitHub Issues](https://github.com/jagjourney/jagmac/issues)
4. **Ask for help:** [Open a new issue](https://github.com/jagjourney/jagmac/issues/new)

### Stay Updated

- 🌐 **Website:** [jagjourney.com](https://www.jagjourney.com)
- 💻 **GitHub:** [github.com/jagjourney/jagmac](https://github.com/jagjourney/jagmac)
- 📧 **Contact:** Through GitHub Issues

---

## 🙏 Acknowledgments

- Built with Python and tkinter
- Inspired by the macOS community's need for better cleanup tools
- Thanks to all contributors and users

---

## 📋 Disclaimer (Important)

This software is provided "as is" without any warranties. Use at your own risk. Always backup your data. Jag Journey, LLC is not responsible for any data loss or system issues.

**For support:** [GitHub Issues](https://github.com/jagjourney/jagmac/issues)

---

<div align="center">

**Made with ❤️ by [Jag Journey, LLC](https://www.jagjourney.com)**

*Keep your Mac clean and fast!* 🚀

[⭐ Star this repo](https://github.com/jagjourney/jagmac) • [💖 Donate](https://jagjourney.com/donate) • [🐛 Report Issue](https://github.com/jagjourney/jagmac/issues)

</div>
