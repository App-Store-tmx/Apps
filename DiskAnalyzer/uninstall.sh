#!/data/data/com.termux/files/usr/bin/bash
APP_DIR="$HOME/.local/share/DiskAnalyzer"
BIN_DIR="/data/data/com.termux/files/usr/bin"
DESKTOP_DIR="$HOME/.local/share/applications"

echo "Removing DiskAnalyzer..."
rm -rf "$APP_DIR"
rm -f "$BIN_DIR/diskanalyzer"
rm -f "$DESKTOP_DIR/DiskAnalyzer.desktop"

update-desktop-database "$DESKTOP_DIR"
echo "DiskAnalyzer uninstalled successfully!"
