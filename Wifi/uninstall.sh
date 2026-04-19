#!/data/data/com.termux/files/usr/bin/bash
APP_DIR="$HOME/.local/share/Wifi"
BIN_DIR="/data/data/com.termux/files/usr/bin"
DESKTOP_DIR="$HOME/.local/share/applications"

echo "Removing Wifi..."
rm -rf "$APP_DIR"
rm -f "$BIN_DIR/wifi"
rm -f "$DESKTOP_DIR/Wifi.desktop"

update-desktop-database "$DESKTOP_DIR"
echo "Wifi uninstalled successfully!"
