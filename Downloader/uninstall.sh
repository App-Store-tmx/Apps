#!/data/data/com.termux/files/usr/bin/bash
APP_DIR="$HOME/.local/share/Downloader"
BIN_DIR="/data/data/com.termux/files/usr/bin"
DESKTOP_DIR="$HOME/.local/share/applications"

echo "Removing Downloader..."
rm -rf "$APP_DIR"
rm -f "$BIN_DIR/downloader"
rm -f "$DESKTOP_DIR/Downloader.desktop"

update-desktop-database "$DESKTOP_DIR"
echo "Downloader uninstalled successfully!"
