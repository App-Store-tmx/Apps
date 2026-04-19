#!/data/data/com.termux/files/usr/bin/bash
APP_DIR="$HOME/.local/share/Battery"
BIN_DIR="/data/data/com.termux/files/usr/bin"
DESKTOP_DIR="$HOME/.local/share/applications"

echo "Removing Battery..."
rm -rf "$APP_DIR"
rm -f "$BIN_DIR/battery"
rm -f "$DESKTOP_DIR/Battery.desktop"

update-desktop-database "$DESKTOP_DIR"
echo "Battery uninstalled successfully!"
