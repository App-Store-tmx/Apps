#!/data/data/com.termux/files/usr/bin/bash
APP_DIR="$HOME/.local/share/Weather"
BIN_DIR="/data/data/com.termux/files/usr/bin"
DESKTOP_DIR="$HOME/.local/share/applications"

echo "Removing Weather..."
rm -rf "$APP_DIR"
rm -f "$BIN_DIR/weather"
rm -f "$DESKTOP_DIR/Weather.desktop"

update-desktop-database "$DESKTOP_DIR"
echo "Weather uninstalled successfully!"
