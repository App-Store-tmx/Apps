#!/data/data/com.termux/files/usr/bin/bash
APP_DIR="$HOME/.local/share/Vibrate"
BIN_DIR="/data/data/com.termux/files/usr/bin"
DESKTOP_DIR="$HOME/.local/share/applications"

echo "Removing Vibrate..."
rm -rf "$APP_DIR"
rm -f "$BIN_DIR/vibrate"
rm -f "$DESKTOP_DIR/Vibrate.desktop"

update-desktop-database "$DESKTOP_DIR"
echo "Vibrate uninstalled successfully!"
