#!/usr/bin/env python3
"""
JagMac v1.0 - Mac Cleanup Tool with GUI
Copyright (c) 2024 Jag Journey, LLC
Website: https://www.jagjourney.com

A comprehensive Mac cleanup utility with graphical interface

DISCLAIMER:
This software is provided "as is" without warranty of any kind.
Use at your own risk. Always backup your data.
Jag Journey, LLC is not responsible for any data loss or system damage.

For support: https://github.com/jagjourney/jagmac/issues
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import subprocess
import threading
import os
import datetime
from pathlib import Path

class JagMacApp:
    def __init__(self, root):
        self.root = root
        self.root.title("JagMac - Mac Cleanup Tool")
        self.root.geometry("900x700")
        self.root.configure(bg='#2b2b2b')

        # Set app directory
        self.app_dir = Path.home() / "Documents" / "JagMac"
        self.log_dir = self.app_dir / "logs"
        self.log_dir.mkdir(parents=True, exist_ok=True)

        # Initialize log file
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        self.log_file = self.log_dir / f"cleanup_{timestamp}.log"

        # Cleanup categories
        self.categories = {
            "applications": {"name": "Unused Applications", "size": "?", "selected": False},
            "downloads": {"name": "Old Downloads (30+ days)", "size": "?", "selected": False},
            "chrome_cache": {"name": "Chrome Browser Cache", "size": "?", "selected": False},
            "safari_cache": {"name": "Safari Browser Cache", "size": "?", "selected": False},
            "brave_cache": {"name": "Brave Browser Cache", "size": "?", "selected": False},
            "firefox_cache": {"name": "Firefox Browser Cache", "size": "?", "selected": False},
            "npm_cache": {"name": "NPM Cache (Node.js)", "size": "?", "selected": False},
            "pip_cache": {"name": "Python Pip Cache", "size": "?", "selected": False},
            "cocoapods": {"name": "CocoaPods Cache (iOS)", "size": "?", "selected": False},
            "gradle": {"name": "Gradle Cache (Android)", "size": "?", "selected": False},
            "composer": {"name": "Composer Cache (PHP)", "size": "?", "selected": False},
            "ios_backups": {"name": "iOS Device Backups", "size": "?", "selected": False},
            "spotify": {"name": "Spotify Cache", "size": "?", "selected": False},
            "discord": {"name": "Discord Cache", "size": "?", "selected": False},
            "slack": {"name": "Slack Cache", "size": "?", "selected": False},
            "teams": {"name": "Microsoft Teams Cache", "size": "?", "selected": False},
            "zoom": {"name": "Zoom Cache", "size": "?", "selected": False},
            "adobe": {"name": "Adobe Creative Cloud Cache", "size": "?", "selected": False},
            "xcode_derived": {"name": "Xcode DerivedData", "size": "?", "selected": False},
            "xcode_archives": {"name": "Xcode Archives", "size": "?", "selected": False},
            "logs": {"name": "User Log Files", "size": "?", "selected": False},
            "trash": {"name": "Trash", "size": "?", "selected": False},
            "quicklook": {"name": "QuickLook Thumbnails", "size": "?", "selected": False},
            "saved_states": {"name": "App Saved States", "size": "?", "selected": False},
        }

        self.setup_ui()
        self.log_message("JagMac started")

    def setup_ui(self):
        # Header
        header_frame = tk.Frame(self.root, bg='#1e1e1e', height=80)
        header_frame.pack(fill=tk.X, padx=0, pady=0)
        header_frame.pack_propagate(False)

        title_label = tk.Label(
            header_frame,
            text="🧹 JagMac Cleanup Tool",
            font=('Helvetica', 24, 'bold'),
            fg='#4a9eff',
            bg='#1e1e1e'
        )
        title_label.pack(pady=20)

        # Main container
        main_frame = tk.Frame(self.root, bg='#2b2b2b')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)

        # Left panel - Categories
        left_frame = tk.Frame(main_frame, bg='#2b2b2b')
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        categories_label = tk.Label(
            left_frame,
            text="Select Items to Clean:",
            font=('Helvetica', 14, 'bold'),
            fg='#ffffff',
            bg='#2b2b2b'
        )
        categories_label.pack(anchor=tk.W, pady=(0, 10))

        # Scrollable category list
        canvas = tk.Canvas(left_frame, bg='#363636', highlightthickness=0)
        scrollbar = ttk.Scrollbar(left_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg='#363636')

        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        # Create checkboxes for each category
        self.category_vars = {}
        self.size_labels = {}

        for key, cat in self.categories.items():
            frame = tk.Frame(scrollable_frame, bg='#363636')
            frame.pack(fill=tk.X, padx=10, pady=5)

            var = tk.BooleanVar()
            self.category_vars[key] = var

            cb = tk.Checkbutton(
                frame,
                text=cat["name"],
                variable=var,
                font=('Helvetica', 11),
                fg='#ffffff',
                bg='#363636',
                selectcolor='#1e1e1e',
                activebackground='#363636',
                activeforeground='#4a9eff'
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
        right_frame = tk.Frame(main_frame, bg='#2b2b2b', width=350)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, padx=(20, 0))
        right_frame.pack_propagate(False)

        # Control buttons
        button_frame = tk.Frame(right_frame, bg='#2b2b2b')
        button_frame.pack(fill=tk.X, pady=(0, 10))

        scan_btn = tk.Button(
            button_frame,
            text="🔍 Scan Sizes",
            command=self.scan_sizes,
            font=('Helvetica', 12, 'bold'),
            bg='#4a9eff',
            fg='#ffffff',
            relief=tk.FLAT,
            padx=20,
            pady=10,
            cursor='hand2'
        )
        scan_btn.pack(fill=tk.X, pady=(0, 5))

        select_all_btn = tk.Button(
            button_frame,
            text="Select All",
            command=self.select_all,
            font=('Helvetica', 10),
            bg='#555555',
            fg='#ffffff',
            relief=tk.FLAT,
            padx=10,
            pady=5
        )
        select_all_btn.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=(0, 5))

        clear_all_btn = tk.Button(
            button_frame,
            text="Clear All",
            command=self.clear_all,
            font=('Helvetica', 10),
            bg='#555555',
            fg='#ffffff',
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
            bg='#ff4757',
            fg='#ffffff',
            relief=tk.FLAT,
            padx=20,
            pady=10,
            cursor='hand2'
        )
        clean_btn.pack(fill=tk.X, pady=(10, 0))

        # Log display
        log_label = tk.Label(
            right_frame,
            text="Activity Log:",
            font=('Helvetica', 12, 'bold'),
            fg='#ffffff',
            bg='#2b2b2b'
        )
        log_label.pack(anchor=tk.W, pady=(10, 5))

        self.log_text = scrolledtext.ScrolledText(
            right_frame,
            height=20,
            font=('Courier', 9),
            bg='#1e1e1e',
            fg='#00ff00',
            insertbackground='#ffffff',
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
            bg='#1e1e1e',
            anchor=tk.W,
            padx=10
        )
        status_bar.pack(side=tk.BOTTOM, fill=tk.X)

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
            self.log_message("Starting size scan...")

            # Mapping of categories to paths
            paths = {
                "downloads": "~/Downloads",
                "chrome_cache": "~/Library/Caches/Google/Chrome",
                "safari_cache": "~/Library/Caches/com.apple.Safari",
                "brave_cache": "~/Library/Caches/BraveSoftware",
                "firefox_cache": "~/Library/Caches/Firefox",
                "npm_cache": "~/.npm",
                "pip_cache": "~/Library/Caches/pip",
                "cocoapods": "~/.cocoapods",
                "gradle": "~/.gradle/caches",
                "composer": "~/.composer/cache",
                "ios_backups": "~/Library/Application Support/MobileSync/Backup",
                "spotify": "~/Library/Caches/com.spotify.client",
                "discord": "~/Library/Application Support/discord/Cache",
                "slack": "~/Library/Application Support/Slack",
                "teams": "~/Library/Application Support/Microsoft/Teams",
                "zoom": "~/Library/Application Support/zoom.us",
                "adobe": "~/Library/Caches/Adobe",
                "xcode_derived": "~/Library/Developer/Xcode/DerivedData",
                "xcode_archives": "~/Library/Developer/Xcode/Archives",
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

            # Applications - count them
            app_count = self.run_command('ls -d /Applications/*.app 2>/dev/null | wc -l')
            self.categories["applications"]["size"] = f"{app_count.strip()} apps"
            self.size_labels["applications"].config(text=f"({app_count.strip()} apps)")

            self.status_var.set("Scan complete")
            self.log_message("Scan complete!")
            messagebox.showinfo("Scan Complete", "Size scanning finished!")

        thread = threading.Thread(target=scan_thread, daemon=True)
        thread.start()

    def select_all(self):
        """Select all categories"""
        for var in self.category_vars.values():
            var.set(True)
        self.log_message("Selected all categories")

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

            for key in selected:
                cat_name = self.categories[key]["name"]
                self.log_message(f"Cleaning: {cat_name}")

                # Cleanup commands for each category
                if key == "downloads":
                    self.run_command('find ~/Downloads -type f -mtime +30 -delete 2>/dev/null')
                elif key == "chrome_cache":
                    self.run_command('rm -rf ~/Library/Caches/Google/Chrome/* 2>/dev/null')
                elif key == "safari_cache":
                    self.run_command('rm -rf ~/Library/Caches/com.apple.Safari/* 2>/dev/null')
                elif key == "brave_cache":
                    self.run_command('rm -rf ~/Library/Caches/BraveSoftware/* 2>/dev/null')
                elif key == "firefox_cache":
                    self.run_command('rm -rf ~/Library/Caches/Firefox/* 2>/dev/null')
                elif key == "npm_cache":
                    self.run_command('rm -rf ~/.npm/* 2>/dev/null')
                elif key == "pip_cache":
                    self.run_command('rm -rf ~/Library/Caches/pip/* 2>/dev/null')
                elif key == "cocoapods":
                    self.run_command('rm -rf ~/.cocoapods/repos/* 2>/dev/null')
                elif key == "gradle":
                    self.run_command('rm -rf ~/.gradle/caches/* 2>/dev/null')
                elif key == "composer":
                    self.run_command('rm -rf ~/.composer/cache/* 2>/dev/null')
                elif key == "ios_backups":
                    self.run_command('rm -rf ~/Library/Application\\ Support/MobileSync/Backup/* 2>/dev/null')
                elif key == "spotify":
                    self.run_command('rm -rf ~/Library/Caches/com.spotify.client/* 2>/dev/null')
                elif key == "discord":
                    self.run_command('rm -rf ~/Library/Application\\ Support/discord/Cache/* 2>/dev/null')
                    self.run_command('rm -rf ~/Library/Application\\ Support/discord/Code\\ Cache/* 2>/dev/null')
                elif key == "slack":
                    self.run_command('rm -rf ~/Library/Application\\ Support/Slack/Cache/* 2>/dev/null')
                    self.run_command('rm -rf ~/Library/Application\\ Support/Slack/Code\\ Cache/* 2>/dev/null')
                elif key == "teams":
                    self.run_command('rm -rf ~/Library/Application\\ Support/Microsoft/Teams/Cache/* 2>/dev/null')
                elif key == "zoom":
                    self.run_command('rm -rf ~/Library/Caches/us.zoom.xos/* 2>/dev/null')
                elif key == "adobe":
                    self.run_command('rm -rf ~/Library/Caches/Adobe/* 2>/dev/null')
                elif key == "xcode_derived":
                    self.run_command('rm -rf ~/Library/Developer/Xcode/DerivedData/* 2>/dev/null')
                elif key == "xcode_archives":
                    self.run_command('rm -rf ~/Library/Developer/Xcode/Archives/* 2>/dev/null')
                elif key == "logs":
                    self.run_command('rm -rf ~/Library/Logs/* 2>/dev/null')
                elif key == "trash":
                    self.run_command('rm -rf ~/.Trash/* 2>/dev/null')
                elif key == "quicklook":
                    self.run_command('rm -rf ~/Library/Caches/com.apple.QuickLook.thumbnailcache/* 2>/dev/null')
                elif key == "saved_states":
                    self.run_command('rm -rf ~/Library/Saved\\ Application\\ State/* 2>/dev/null')

                self.log_message(f"✓ Cleaned: {cat_name}")
                cleaned_count += 1

            self.log_message("=" * 50)
            self.log_message(f"Cleanup complete! Cleaned {cleaned_count} categories.")
            self.log_message("=" * 50)

            self.status_var.set(f"Cleaned {cleaned_count} categories")

            # Rescan sizes
            self.scan_sizes()

            messagebox.showinfo("Cleanup Complete", f"Successfully cleaned {cleaned_count} categories!\n\nLog saved to:\n{self.log_file}")

        thread = threading.Thread(target=clean_thread, daemon=True)
        thread.start()

def main():
    root = tk.Tk()
    app = JagMacApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
