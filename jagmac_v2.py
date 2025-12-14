#!/usr/bin/env python3
"""
JagMac v0.01.00 - Advanced Mac Cleanup Tool with GUI
Copyright (c) 2024 Jag Journey, LLC
Website: https://www.jagjourney.com

Features: CSV Export, Scheduling, Custom Themes, Extended Categories

DISCLAIMER:
This software is provided "as is" without warranty of any kind.
Use at your own risk. Always backup your data before cleanup operations.
Jag Journey, LLC is not responsible for any data loss or system damage.

For support: https://github.com/jagjourney/jagmac/issues
Donate: https://jagjourney.com/donate
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox, filedialog, colorchooser
import subprocess
import threading
import os
import datetime
import json
import csv
from pathlib import Path

class JagMacApp:
    def __init__(self, root):
        self.root = root
        self.root.title("JagMac v0.01.00 - Mac Cleanup Tool")
        self.root.geometry("1100x750")

        # Set app directory
        self.app_dir = Path.home() / "Documents" / "JagMac"
        self.log_dir = self.app_dir / "logs"
        self.config_dir = self.app_dir / "config"
        self.exports_dir = self.app_dir / "exports"

        for directory in [self.log_dir, self.config_dir, self.exports_dir]:
            directory.mkdir(parents=True, exist_ok=True)

        # Load or create config
        self.config_file = self.config_dir / "config.json"
        self.load_config()

        # Apply theme
        self.apply_theme()

        # Initialize log file
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        self.log_file = self.log_dir / f"cleanup_{timestamp}.log"

        # Track cleanup history
        self.cleanup_history = []

        # Extended cleanup categories (30+ categories!)
        self.categories = {
            "applications": {"name": "Unused Applications", "size": "?", "selected": False, "category": "Apps"},
            "downloads": {"name": "Old Downloads (30+ days)", "size": "?", "selected": False, "category": "Files"},
            "downloads_90": {"name": "Old Downloads (90+ days)", "size": "?", "selected": False, "category": "Files"},
            "desktop_old": {"name": "Old Desktop Files (90+ days)", "size": "?", "selected": False, "category": "Files"},
            "documents_old": {"name": "Large Documents (100MB+)", "size": "?", "selected": False, "category": "Files"},

            # Browsers
            "chrome_cache": {"name": "Chrome Browser Cache", "size": "?", "selected": False, "category": "Browsers"},
            "chrome_history": {"name": "Chrome History (optional)", "size": "?", "selected": False, "category": "Browsers"},
            "safari_cache": {"name": "Safari Browser Cache", "size": "?", "selected": False, "category": "Browsers"},
            "brave_cache": {"name": "Brave Browser Cache", "size": "?", "selected": False, "category": "Browsers"},
            "firefox_cache": {"name": "Firefox Browser Cache", "size": "?", "selected": False, "category": "Browsers"},
            "edge_cache": {"name": "Edge Browser Cache", "size": "?", "selected": False, "category": "Browsers"},

            # Development
            "npm_cache": {"name": "NPM Cache (Node.js)", "size": "?", "selected": False, "category": "Dev"},
            "yarn_cache": {"name": "Yarn Cache", "size": "?", "selected": False, "category": "Dev"},
            "pip_cache": {"name": "Python Pip Cache", "size": "?", "selected": False, "category": "Dev"},
            "cocoapods": {"name": "CocoaPods Cache (iOS)", "size": "?", "selected": False, "category": "Dev"},
            "gradle": {"name": "Gradle Cache (Android)", "size": "?", "selected": False, "category": "Dev"},
            "composer": {"name": "Composer Cache (PHP)", "size": "?", "selected": False, "category": "Dev"},
            "maven": {"name": "Maven Cache (Java)", "size": "?", "selected": False, "category": "Dev"},
            "cargo": {"name": "Cargo Cache (Rust)", "size": "?", "selected": False, "category": "Dev"},

            # Apps
            "ios_backups": {"name": "iOS Device Backups", "size": "?", "selected": False, "category": "Apps"},
            "spotify": {"name": "Spotify Cache", "size": "?", "selected": False, "category": "Apps"},
            "discord": {"name": "Discord Cache", "size": "?", "selected": False, "category": "Apps"},
            "slack": {"name": "Slack Cache", "size": "?", "selected": False, "category": "Apps"},
            "teams": {"name": "Microsoft Teams Cache", "size": "?", "selected": False, "category": "Apps"},
            "zoom": {"name": "Zoom Cache", "size": "?", "selected": False, "category": "Apps"},
            "adobe": {"name": "Adobe Creative Cloud Cache", "size": "?", "selected": False, "category": "Apps"},
            "steam": {"name": "Steam Download Cache", "size": "?", "selected": False, "category": "Apps"},
            "dropbox": {"name": "Dropbox Cache", "size": "?", "selected": False, "category": "Apps"},

            # Xcode/iOS
            "xcode_derived": {"name": "Xcode DerivedData", "size": "?", "selected": False, "category": "Xcode"},
            "xcode_archives": {"name": "Xcode Archives", "size": "?", "selected": False, "category": "Xcode"},
            "ios_simulators": {"name": "iOS Simulator Data", "size": "?", "selected": False, "category": "Xcode"},

            # System
            "logs": {"name": "User Log Files", "size": "?", "selected": False, "category": "System"},
            "system_logs": {"name": "System Logs (sudo)", "size": "?", "selected": False, "category": "System"},
            "trash": {"name": "Trash", "size": "?", "selected": False, "category": "System"},
            "quicklook": {"name": "QuickLook Thumbnails", "size": "?", "selected": False, "category": "System"},
            "saved_states": {"name": "App Saved States", "size": "?", "selected": False, "category": "System"},
            "screenshots": {"name": "Old Screenshots (30+ days)", "size": "?", "selected": False, "category": "System"},
        }

        self.setup_ui()
        self.log_message("JagMac v0.01.00 started")

    def load_config(self):
        """Load configuration or create default"""
        default_config = {
            "theme": {
                "name": "Dark Blue",
                "bg": "#2b2b2b",
                "header_bg": "#1e1e1e",
                "button_primary": "#4a9eff",
                "button_danger": "#ff4757",
                "button_secondary": "#555555",
                "text": "#ffffff",
                "log_bg": "#1e1e1e",
                "log_fg": "#00ff00",
            },
            "schedule": {
                "enabled": False,
                "frequency": "weekly",
                "last_run": None,
            },
            "auto_export": False,
        }

        if self.config_file.exists():
            try:
                with open(self.config_file, 'r') as f:
                    self.config = json.load(f)
            except:
                self.config = default_config
        else:
            self.config = default_config
            self.save_config()

    def save_config(self):
        """Save configuration to file"""
        with open(self.config_file, 'w') as f:
            json.dump(self.config, f, indent=2)

    def apply_theme(self):
        """Apply the current theme"""
        theme = self.config["theme"]
        self.root.configure(bg=theme["bg"])

    def setup_ui(self):
        """Setup the user interface"""
        theme = self.config["theme"]

        # Menu bar
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)

        # File menu
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="Export Logs to CSV", command=self.export_to_csv)
        file_menu.add_command(label="View Cleanup History", command=self.view_history)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.quit)

        # Tools menu
        tools_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Tools", menu=tools_menu)
        tools_menu.add_command(label="Schedule Cleanup", command=self.schedule_cleanup)
        tools_menu.add_command(label="Customize Theme", command=self.customize_theme)
        tools_menu.add_command(label="Settings", command=self.show_settings)

        # Help menu
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Help", menu=help_menu)
        help_menu.add_command(label="About JagMac", command=self.show_about)
        help_menu.add_command(label="View Logs Folder", command=self.open_logs_folder)

        # Header
        header_frame = tk.Frame(self.root, bg=theme["header_bg"], height=80)
        header_frame.pack(fill=tk.X, padx=0, pady=0)
        header_frame.pack_propagate(False)

        title_label = tk.Label(
            header_frame,
            text="🧹 JagMac v0.01.00 - Advanced Cleanup Tool",
            font=('Helvetica', 22, 'bold'),
            fg=theme["button_primary"],
            bg=theme["header_bg"]
        )
        title_label.pack(pady=20)

        # Main container
        main_frame = tk.Frame(self.root, bg=theme["bg"])
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)

        # Left panel - Categories
        left_frame = tk.Frame(main_frame, bg=theme["bg"])
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        # Category filter
        filter_frame = tk.Frame(left_frame, bg=theme["bg"])
        filter_frame.pack(fill=tk.X, pady=(0, 10))

        tk.Label(
            filter_frame,
            text="Filter:",
            font=('Helvetica', 11),
            fg=theme["text"],
            bg=theme["bg"]
        ).pack(side=tk.LEFT, padx=(0, 10))

        self.filter_var = tk.StringVar(value="All")
        filters = ["All", "Browsers", "Dev", "Apps", "Xcode", "System", "Files"]

        for f in filters:
            rb = tk.Radiobutton(
                filter_frame,
                text=f,
                variable=self.filter_var,
                value=f,
                command=self.apply_filter,
                font=('Helvetica', 10),
                fg=theme["text"],
                bg=theme["bg"],
                selectcolor=theme["header_bg"],
                activebackground=theme["bg"]
            )
            rb.pack(side=tk.LEFT, padx=5)

        categories_label = tk.Label(
            left_frame,
            text="Select Items to Clean:",
            font=('Helvetica', 14, 'bold'),
            fg=theme["text"],
            bg=theme["bg"]
        )
        categories_label.pack(anchor=tk.W, pady=(0, 10))

        # Scrollable category list
        canvas = tk.Canvas(left_frame, bg='#363636', highlightthickness=0)
        scrollbar = ttk.Scrollbar(left_frame, orient="vertical", command=canvas.yview)
        self.scrollable_frame = tk.Frame(canvas, bg='#363636')

        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        # Create checkboxes for each category
        self.category_vars = {}
        self.size_labels = {}
        self.category_frames = {}

        for key, cat in self.categories.items():
            frame = tk.Frame(self.scrollable_frame, bg='#363636')
            frame.pack(fill=tk.X, padx=10, pady=5)
            self.category_frames[key] = frame

            var = tk.BooleanVar()
            self.category_vars[key] = var

            cb = tk.Checkbutton(
                frame,
                text=cat["name"],
                variable=var,
                font=('Helvetica', 11),
                fg=theme["text"],
                bg='#363636',
                selectcolor=theme["header_bg"],
                activebackground='#363636',
                activeforeground=theme["button_primary"]
            )
            cb.pack(side=tk.LEFT)

            size_label = tk.Label(
                frame,
                text=f"({cat['size']})",
                font=('Helvetica', 10),
                fg='#888888',
                bg='#363636'
            )
            size_label.pack(side=tk.RIGHT)
            self.size_labels[key] = size_label

        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        # Right panel - Log and controls
        right_frame = tk.Frame(main_frame, bg=theme["bg"], width=400)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, padx=(20, 0))
        right_frame.pack_propagate(False)

        # Control buttons
        button_frame = tk.Frame(right_frame, bg=theme["bg"])
        button_frame.pack(fill=tk.X, pady=(0, 10))

        scan_btn = tk.Button(
            button_frame,
            text="🔍 Scan Sizes",
            command=self.scan_sizes,
            font=('Helvetica', 12, 'bold'),
            bg=theme["button_primary"],
            fg=theme["text"],
            relief=tk.FLAT,
            padx=20,
            pady=10,
            cursor='hand2'
        )
        scan_btn.pack(fill=tk.X, pady=(0, 5))

        select_frame = tk.Frame(button_frame, bg=theme["bg"])
        select_frame.pack(fill=tk.X, pady=(0, 5))

        select_all_btn = tk.Button(
            select_frame,
            text="Select All",
            command=self.select_all,
            font=('Helvetica', 10),
            bg=theme["button_secondary"],
            fg=theme["text"],
            relief=tk.FLAT,
            padx=10,
            pady=5
        )
        select_all_btn.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=(0, 5))

        clear_all_btn = tk.Button(
            select_frame,
            text="Clear All",
            command=self.clear_all,
            font=('Helvetica', 10),
            bg=theme["button_secondary"],
            fg=theme["text"],
            relief=tk.FLAT,
            padx=10,
            pady=5
        )
        clear_all_btn.pack(side=tk.RIGHT, expand=True, fill=tk.X)

        clean_btn = tk.Button(
            button_frame,
            text="🧹 Clean Selected",
            command=self.clean_selected,
            font=('Helvetica', 12, 'bold'),
            bg=theme["button_danger"],
            fg=theme["text"],
            relief=tk.FLAT,
            padx=20,
            pady=10,
            cursor='hand2'
        )
        clean_btn.pack(fill=tk.X, pady=(5, 0))

        export_btn = tk.Button(
            button_frame,
            text="📊 Export to CSV",
            command=self.export_to_csv,
            font=('Helvetica', 10),
            bg=theme["button_secondary"],
            fg=theme["text"],
            relief=tk.FLAT,
            padx=10,
            pady=8,
            cursor='hand2'
        )
        export_btn.pack(fill=tk.X, pady=(10, 0))

        # Log display
        log_label = tk.Label(
            right_frame,
            text="Activity Log:",
            font=('Helvetica', 12, 'bold'),
            fg=theme["text"],
            bg=theme["bg"]
        )
        log_label.pack(anchor=tk.W, pady=(10, 5))

        self.log_text = scrolledtext.ScrolledText(
            right_frame,
            height=20,
            font=('Courier', 9),
            bg=theme["log_bg"],
            fg=theme["log_fg"],
            insertbackground=theme["text"],
            wrap=tk.WORD
        )
        self.log_text.pack(fill=tk.BOTH, expand=True)

        # Status bar
        self.status_var = tk.StringVar()
        self.status_var.set("Ready to scan")

        status_bar = tk.Label(
            self.root,
            textvariable=self.status_var,
            font=('Helvetica', 10),
            fg='#888888',
            bg=theme["header_bg"],
            anchor=tk.W,
            padx=10
        )
        status_bar.pack(side=tk.BOTTOM, fill=tk.X)

    def apply_filter(self):
        """Apply category filter"""
        filter_value = self.filter_var.get()

        for key, frame in self.category_frames.items():
            if filter_value == "All":
                frame.pack(fill=tk.X, padx=10, pady=5)
            elif self.categories[key]["category"] == filter_value:
                frame.pack(fill=tk.X, padx=10, pady=5)
            else:
                frame.pack_forget()

    def log_message(self, message):
        """Add message to log display and file"""
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_entry = f"[{timestamp}] {message}\n"

        self.log_text.insert(tk.END, log_entry)
        self.log_text.see(tk.END)

        # Write to log file
        with open(self.log_file, 'a') as f:
            f.write(log_entry)

    def run_command(self, command):
        """Run shell command and return output"""
        try:
            result = subprocess.run(
                command,
                shell=True,
                capture_output=True,
                text=True,
                timeout=30
            )
            return result.stdout.strip()
        except Exception as e:
            return ""

    def get_size(self, path):
        """Get size of directory or file"""
        result = self.run_command(f'du -sh "{path}" 2>/dev/null')
        if result:
            return result.split('\t')[0]
        return "0B"

    def scan_sizes(self):
        """Scan and update sizes for all categories"""
        def scan_thread():
            self.status_var.set("Scanning...")
            self.log_message("Starting comprehensive size scan...")

            # Mapping of categories to paths
            paths = {
                "downloads": "~/Downloads",
                "downloads_90": "~/Downloads",
                "desktop_old": "~/Desktop",
                "chrome_cache": "~/Library/Caches/Google/Chrome",
                "safari_cache": "~/Library/Caches/com.apple.Safari",
                "brave_cache": "~/Library/Caches/BraveSoftware",
                "firefox_cache": "~/Library/Caches/Firefox",
                "edge_cache": "~/Library/Caches/com.microsoft.Edge",
                "npm_cache": "~/.npm",
                "yarn_cache": "~/.yarn/cache",
                "pip_cache": "~/Library/Caches/pip",
                "cocoapods": "~/.cocoapods",
                "gradle": "~/.gradle/caches",
                "composer": "~/.composer/cache",
                "maven": "~/.m2/repository",
                "cargo": "~/.cargo/registry",
                "ios_backups": "~/Library/Application Support/MobileSync/Backup",
                "spotify": "~/Library/Caches/com.spotify.client",
                "discord": "~/Library/Application Support/discord/Cache",
                "slack": "~/Library/Application Support/Slack",
                "teams": "~/Library/Application Support/Microsoft/Teams",
                "zoom": "~/Library/Application Support/zoom.us",
                "adobe": "~/Library/Caches/Adobe",
                "steam": "~/Library/Application Support/Steam",
                "dropbox": "~/Library/Caches/Dropbox",
                "xcode_derived": "~/Library/Developer/Xcode/DerivedData",
                "xcode_archives": "~/Library/Developer/Xcode/Archives",
                "ios_simulators": "~/Library/Developer/CoreSimulator",
                "logs": "~/Library/Logs",
                "trash": "~/.Trash",
                "quicklook": "~/Library/Caches/com.apple.QuickLook.thumbnailcache",
                "saved_states": "~/Library/Saved Application State",
            }

            for key, path in paths.items():
                expanded_path = os.path.expanduser(path)
                if os.path.exists(expanded_path):
                    size = self.get_size(expanded_path)
                    self.categories[key]["size"] = size
                    self.size_labels[key].config(text=f"({size})")
                    self.log_message(f"Scanned {self.categories[key]['name']}: {size}")
                else:
                    self.categories[key]["size"] = "Not found"
                    self.size_labels[key].config(text="(Not found)")

            # Special scans
            # Applications
            app_count = self.run_command('ls -d /Applications/*.app 2>/dev/null | wc -l')
            self.categories["applications"]["size"] = f"{app_count.strip()} apps"
            self.size_labels["applications"].config(text=f"({app_count.strip()} apps)")

            # Old downloads (30 days)
            old_downloads_size = self.run_command('find ~/Downloads -type f -mtime +30 -exec du -ch {} + 2>/dev/null | tail -1 | cut -f1')
            if old_downloads_size:
                self.categories["downloads"]["size"] = old_downloads_size
                self.size_labels["downloads"].config(text=f"({old_downloads_size})")

            # Screenshots
            screenshots_size = self.run_command('find ~/Desktop -name "Screen Shot*" -mtime +30 -exec du -ch {} + 2>/dev/null | tail -1 | cut -f1')
            if screenshots_size:
                self.categories["screenshots"]["size"] = screenshots_size
                self.size_labels["screenshots"].config(text=f"({screenshots_size})")

            self.status_var.set("Scan complete")
            self.log_message("=" * 50)
            self.log_message("Scan complete!")
            self.log_message("=" * 50)
            messagebox.showinfo("Scan Complete", "Size scanning finished!\n\nCheck the log for details.")

        thread = threading.Thread(target=scan_thread, daemon=True)
        thread.start()

    def select_all(self):
        """Select all visible categories"""
        filter_value = self.filter_var.get()
        for key, var in self.category_vars.items():
            if filter_value == "All" or self.categories[key]["category"] == filter_value:
                var.set(True)
        self.log_message(f"Selected all {filter_value} categories")

    def clear_all(self):
        """Clear all selections"""
        for var in self.category_vars.values():
            var.set(False)
        self.log_message("Cleared all selections")

    def clean_selected(self):
        """Clean selected categories"""
        selected = [key for key, var in self.category_vars.items() if var.get()]

        if not selected:
            messagebox.showwarning("No Selection", "Please select at least one category to clean.")
            return

        # Confirm
        selected_names = [self.categories[key]["name"] for key in selected]
        message = "You are about to clean:\n\n" + "\n".join(f"• {name}" for name in selected_names)
        message += "\n\nThis action cannot be undone. Continue?"

        if not messagebox.askyesno("Confirm Cleanup", message):
            return

        def clean_thread():
            self.status_var.set("Cleaning...")
            self.log_message("=" * 50)
            self.log_message("Starting cleanup...")
            self.log_message("=" * 50)

            cleaned_count = 0
            total_freed = 0
            cleanup_record = {
                "timestamp": datetime.datetime.now().isoformat(),
                "items": []
            }

            for key in selected:
                cat_name = self.categories[key]["name"]
                cat_size = self.categories[key]["size"]
                self.log_message(f"Cleaning: {cat_name} ({cat_size})")

                # Cleanup commands for each category
                commands = {
                    "downloads": 'find ~/Downloads -type f -mtime +30 -delete 2>/dev/null',
                    "downloads_90": 'find ~/Downloads -type f -mtime +90 -delete 2>/dev/null',
                    "desktop_old": 'find ~/Desktop -type f -mtime +90 -delete 2>/dev/null',
                    "chrome_cache": 'rm -rf ~/Library/Caches/Google/Chrome/* 2>/dev/null',
                    "safari_cache": 'rm -rf ~/Library/Caches/com.apple.Safari/* 2>/dev/null',
                    "brave_cache": 'rm -rf ~/Library/Caches/BraveSoftware/* 2>/dev/null',
                    "firefox_cache": 'rm -rf ~/Library/Caches/Firefox/* 2>/dev/null',
                    "edge_cache": 'rm -rf ~/Library/Caches/com.microsoft.Edge/* 2>/dev/null',
                    "npm_cache": 'rm -rf ~/.npm/* 2>/dev/null',
                    "yarn_cache": 'rm -rf ~/.yarn/cache/* 2>/dev/null',
                    "pip_cache": 'rm -rf ~/Library/Caches/pip/* 2>/dev/null',
                    "cocoapods": 'rm -rf ~/.cocoapods/repos/* 2>/dev/null',
                    "gradle": 'rm -rf ~/.gradle/caches/* 2>/dev/null',
                    "composer": 'rm -rf ~/.composer/cache/* 2>/dev/null',
                    "maven": 'rm -rf ~/.m2/repository/* 2>/dev/null',
                    "cargo": 'rm -rf ~/.cargo/registry/cache/* 2>/dev/null',
                    "ios_backups": 'rm -rf ~/Library/Application\\ Support/MobileSync/Backup/* 2>/dev/null',
                    "spotify": 'rm -rf ~/Library/Caches/com.spotify.client/* 2>/dev/null',
                    "discord": 'rm -rf ~/Library/Application\\ Support/discord/Cache/* ~/Library/Application\\ Support/discord/Code\\ Cache/* 2>/dev/null',
                    "slack": 'rm -rf ~/Library/Application\\ Support/Slack/Cache/* ~/Library/Application\\ Support/Slack/Code\\ Cache/* 2>/dev/null',
                    "teams": 'rm -rf ~/Library/Application\\ Support/Microsoft/Teams/Cache/* 2>/dev/null',
                    "zoom": 'rm -rf ~/Library/Caches/us.zoom.xos/* 2>/dev/null',
                    "adobe": 'rm -rf ~/Library/Caches/Adobe/* 2>/dev/null',
                    "steam": 'rm -rf ~/Library/Application\\ Support/Steam/appcache/* 2>/dev/null',
                    "dropbox": 'rm -rf ~/Library/Caches/Dropbox/* 2>/dev/null',
                    "xcode_derived": 'rm -rf ~/Library/Developer/Xcode/DerivedData/* 2>/dev/null',
                    "xcode_archives": 'rm -rf ~/Library/Developer/Xcode/Archives/* 2>/dev/null',
                    "ios_simulators": 'xcrun simctl delete unavailable 2>/dev/null',
                    "logs": 'rm -rf ~/Library/Logs/* 2>/dev/null',
                    "trash": 'rm -rf ~/.Trash/* 2>/dev/null',
                    "quicklook": 'rm -rf ~/Library/Caches/com.apple.QuickLook.thumbnailcache/* 2>/dev/null',
                    "saved_states": 'rm -rf ~/Library/Saved\\ Application\\ State/* 2>/dev/null',
                    "screenshots": 'find ~/Desktop -name "Screen Shot*" -mtime +30 -delete 2>/dev/null',
                }

                if key in commands:
                    self.run_command(commands[key])
                    self.log_message(f"✓ Cleaned: {cat_name}")
                    cleaned_count += 1

                    cleanup_record["items"].append({
                        "name": cat_name,
                        "size_before": cat_size,
                        "category": self.categories[key]["category"]
                    })

            # Save cleanup record
            self.cleanup_history.append(cleanup_record)

            self.log_message("=" * 50)
            self.log_message(f"Cleanup complete! Cleaned {cleaned_count} categories.")
            self.log_message("=" * 50)

            self.status_var.set(f"Cleaned {cleaned_count} categories")

            # Auto-export if enabled
            if self.config.get("auto_export", False):
                self.export_to_csv(auto=True)

            # Rescan sizes
            self.scan_sizes()

            messagebox.showinfo("Cleanup Complete",
                f"Successfully cleaned {cleaned_count} categories!\n\n"
                f"Log saved to:\n{self.log_file}")

        thread = threading.Thread(target=clean_thread, daemon=True)
        thread.start()

    def export_to_csv(self, auto=False):
        """Export cleanup history to CSV"""
        if not self.cleanup_history and not auto:
            messagebox.showinfo("No Data", "No cleanup history to export yet.\n\nRun a cleanup first!")
            return

        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        csv_file = self.exports_dir / f"cleanup_report_{timestamp}.csv"

        try:
            with open(csv_file, 'w', newline='') as f:
                writer = csv.writer(f)
                writer.writerow(["Timestamp", "Category", "Item Name", "Size Before", "Item Category"])

                for record in self.cleanup_history:
                    for item in record["items"]:
                        writer.writerow([
                            record["timestamp"],
                            "Cleanup",
                            item["name"],
                            item["size_before"],
                            item["category"]
                        ])

            if not auto:
                self.log_message(f"Exported to CSV: {csv_file}")
                messagebox.showinfo("Export Complete", f"Report exported to:\n{csv_file}")
        except Exception as e:
            if not auto:
                messagebox.showerror("Export Failed", f"Failed to export:\n{str(e)}")

    def schedule_cleanup(self):
        """Setup automatic scheduled cleanup"""
        schedule_window = tk.Toplevel(self.root)
        schedule_window.title("Schedule Cleanup")
        schedule_window.geometry("500x400")
        schedule_window.configure(bg='#2b2b2b')

        tk.Label(
            schedule_window,
            text="Schedule Automatic Cleanup",
            font=('Helvetica', 16, 'bold'),
            fg='#4a9eff',
            bg='#2b2b2b'
        ).pack(pady=20)

        # Enable checkbox
        enabled_var = tk.BooleanVar(value=self.config["schedule"]["enabled"])
        tk.Checkbutton(
            schedule_window,
            text="Enable Automatic Cleanup",
            variable=enabled_var,
            font=('Helvetica', 12),
            fg='#ffffff',
            bg='#2b2b2b',
            selectcolor='#1e1e1e'
        ).pack(pady=10)

        # Frequency
        tk.Label(
            schedule_window,
            text="Run Frequency:",
            font=('Helvetica', 12),
            fg='#ffffff',
            bg='#2b2b2b'
        ).pack(pady=(20, 5))

        freq_var = tk.StringVar(value=self.config["schedule"]["frequency"])
        frequencies = [
            ("Daily", "daily"),
            ("Weekly (Recommended)", "weekly"),
            ("Monthly", "monthly")
        ]

        for text, value in frequencies:
            tk.Radiobutton(
                schedule_window,
                text=text,
                variable=freq_var,
                value=value,
                font=('Helvetica', 11),
                fg='#ffffff',
                bg='#2b2b2b',
                selectcolor='#1e1e1e'
            ).pack(anchor=tk.W, padx=50)

        # Save button
        def save_schedule():
            self.config["schedule"]["enabled"] = enabled_var.get()
            self.config["schedule"]["frequency"] = freq_var.get()
            self.save_config()

            # Create launchd plist for scheduling
            if enabled_var.get():
                self.create_schedule_plist(freq_var.get())
                messagebox.showinfo("Schedule Set",
                    f"Automatic cleanup scheduled: {freq_var.get()}\n\n"
                    "JagMac will run cleanup automatically!")
            else:
                self.remove_schedule_plist()
                messagebox.showinfo("Schedule Disabled", "Automatic cleanup has been disabled.")

            schedule_window.destroy()

        tk.Button(
            schedule_window,
            text="Save Schedule",
            command=save_schedule,
            font=('Helvetica', 12, 'bold'),
            bg='#4a9eff',
            fg='#ffffff',
            relief=tk.FLAT,
            padx=30,
            pady=10
        ).pack(pady=30)

    def create_schedule_plist(self, frequency):
        """Create launchd plist for automatic cleanup"""
        # Map frequency to interval
        intervals = {
            "daily": 86400,
            "weekly": 604800,
            "monthly": 2592000
        }

        plist_content = f"""<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>Label</key>
    <string>com.jagmac.cleanup</string>
    <key>ProgramArguments</key>
    <array>
        <string>/usr/bin/python3</string>
        <string>{self.app_dir}/jagmac_v2.py</string>
        <string>--auto-cleanup</string>
    </array>
    <key>StartInterval</key>
    <integer>{intervals[frequency]}</integer>
    <key>RunAtLoad</key>
    <false/>
</dict>
</plist>"""

        plist_path = Path.home() / "Library/LaunchAgents/com.jagmac.cleanup.plist"
        plist_path.parent.mkdir(parents=True, exist_ok=True)

        with open(plist_path, 'w') as f:
            f.write(plist_content)

        # Load the plist
        self.run_command(f'launchctl load "{plist_path}"')
        self.log_message(f"Created schedule: {frequency}")

    def remove_schedule_plist(self):
        """Remove launchd plist"""
        plist_path = Path.home() / "Library/LaunchAgents/com.jagmac.cleanup.plist"
        if plist_path.exists():
            self.run_command(f'launchctl unload "{plist_path}"')
            plist_path.unlink()
            self.log_message("Removed scheduled cleanup")

    def customize_theme(self):
        """Customize the app theme"""
        theme_window = tk.Toplevel(self.root)
        theme_window.title("Customize Theme")
        theme_window.geometry("600x500")
        theme_window.configure(bg='#2b2b2b')

        tk.Label(
            theme_window,
            text="Customize Theme Colors",
            font=('Helvetica', 16, 'bold'),
            fg='#4a9eff',
            bg='#2b2b2b'
        ).pack(pady=20)

        # Preset themes
        tk.Label(
            theme_window,
            text="Preset Themes:",
            font=('Helvetica', 12, 'bold'),
            fg='#ffffff',
            bg='#2b2b2b'
        ).pack(pady=(10, 5))

        preset_frame = tk.Frame(theme_window, bg='#2b2b2b')
        preset_frame.pack(pady=10)

        presets = {
            "Dark Blue": {
                "bg": "#2b2b2b",
                "header_bg": "#1e1e1e",
                "button_primary": "#4a9eff",
                "button_danger": "#ff4757",
                "button_secondary": "#555555",
                "text": "#ffffff",
                "log_bg": "#1e1e1e",
                "log_fg": "#00ff00",
            },
            "Dark Purple": {
                "bg": "#2d2b3e",
                "header_bg": "#1a1826",
                "button_primary": "#9d4edd",
                "button_danger": "#e63946",
                "button_secondary": "#4a4458",
                "text": "#ffffff",
                "log_bg": "#1a1826",
                "log_fg": "#c77dff",
            },
            "Light": {
                "bg": "#f8f9fa",
                "header_bg": "#e9ecef",
                "button_primary": "#0d6efd",
                "button_danger": "#dc3545",
                "button_secondary": "#6c757d",
                "text": "#212529",
                "log_bg": "#ffffff",
                "log_fg": "#198754",
            },
            "Dark Green": {
                "bg": "#1a2f1a",
                "header_bg": "#0f1c0f",
                "button_primary": "#52b788",
                "button_danger": "#d62828",
                "button_secondary": "#2d6a4f",
                "text": "#ffffff",
                "log_bg": "#0f1c0f",
                "log_fg": "#95d5b2",
            }
        }

        def apply_preset(preset_name):
            self.config["theme"] = presets[preset_name].copy()
            self.config["theme"]["name"] = preset_name
            self.save_config()
            messagebox.showinfo("Theme Applied",
                f"'{preset_name}' theme applied!\n\nRestart JagMac to see changes.")
            theme_window.destroy()

        for i, (name, _) in enumerate(presets.items()):
            btn = tk.Button(
                preset_frame,
                text=name,
                command=lambda n=name: apply_preset(n),
                font=('Helvetica', 11),
                bg='#555555',
                fg='#ffffff',
                relief=tk.FLAT,
                padx=20,
                pady=10,
                width=15
            )
            btn.grid(row=i//2, column=i%2, padx=10, pady=5)

        tk.Label(
            theme_window,
            text=f"Current Theme: {self.config['theme'].get('name', 'Custom')}",
            font=('Helvetica', 11),
            fg='#888888',
            bg='#2b2b2b'
        ).pack(pady=20)

    def show_settings(self):
        """Show settings window"""
        settings_window = tk.Toplevel(self.root)
        settings_window.title("Settings")
        settings_window.geometry("500x300")
        settings_window.configure(bg='#2b2b2b')

        tk.Label(
            settings_window,
            text="JagMac Settings",
            font=('Helvetica', 16, 'bold'),
            fg='#4a9eff',
            bg='#2b2b2b'
        ).pack(pady=20)

        # Auto-export setting
        auto_export_var = tk.BooleanVar(value=self.config.get("auto_export", False))
        tk.Checkbutton(
            settings_window,
            text="Auto-export to CSV after cleanup",
            variable=auto_export_var,
            font=('Helvetica', 12),
            fg='#ffffff',
            bg='#2b2b2b',
            selectcolor='#1e1e1e'
        ).pack(pady=10)

        def save_settings():
            self.config["auto_export"] = auto_export_var.get()
            self.save_config()
            messagebox.showinfo("Settings Saved", "Your settings have been saved!")
            settings_window.destroy()

        tk.Button(
            settings_window,
            text="Save Settings",
            command=save_settings,
            font=('Helvetica', 12, 'bold'),
            bg='#4a9eff',
            fg='#ffffff',
            relief=tk.FLAT,
            padx=30,
            pady=10
        ).pack(pady=30)

    def view_history(self):
        """View cleanup history"""
        if not self.cleanup_history:
            messagebox.showinfo("No History", "No cleanup history yet.\n\nRun a cleanup first!")
            return

        history_window = tk.Toplevel(self.root)
        history_window.title("Cleanup History")
        history_window.geometry("700x500")
        history_window.configure(bg='#2b2b2b')

        tk.Label(
            history_window,
            text="Cleanup History",
            font=('Helvetica', 16, 'bold'),
            fg='#4a9eff',
            bg='#2b2b2b'
        ).pack(pady=20)

        text = scrolledtext.ScrolledText(
            history_window,
            font=('Courier', 10),
            bg='#1e1e1e',
            fg='#ffffff',
            wrap=tk.WORD
        )
        text.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 20))

        for record in self.cleanup_history:
            text.insert(tk.END, f"\n{'='*60}\n")
            text.insert(tk.END, f"Cleanup Date: {record['timestamp']}\n")
            text.insert(tk.END, f"{'='*60}\n")
            for item in record["items"]:
                text.insert(tk.END, f"  • {item['name']} ({item['size_before']})\n")
            text.insert(tk.END, "\n")

    def show_about(self):
        """Show about dialog"""
        about_text = """
JagMac v0.01.00 - Advanced Mac Cleanup Tool

Copyright © 2024 Jag Journey, LLC
Website: www.jagjourney.com

Features:
• 30+ cleanup categories
• CSV export & history
• Scheduled cleanups (daily/weekly/monthly)
• 4 custom themes
• Detailed logging
• Category filtering

DISCLAIMER:
This software is provided "as is" without warranty.
Use at your own risk. Always backup your data.
Jag Journey, LLC is not responsible for any data loss.

Support: github.com/jagjourney/jagmac/issues
Donate: jagjourney.com/donate

Keep your Mac clean and fast!
        """
        messagebox.showinfo("About JagMac", about_text)

    def open_logs_folder(self):
        """Open logs folder in Finder"""
        self.run_command(f'open "{self.log_dir}"')

def main():
    root = tk.Tk()
    app = JagMacApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
