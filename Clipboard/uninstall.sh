#!/data/data/com.termux/files/usr/bin/bash
APP_DIR="$HOME/.local/share/Clipboard"
BIN_DIR="/data/data/com.termux/files/usr/bin"
DESKTOP_DIR="$HOME/.local/share/applications"

echo "Removing Clipboard..."
rm -rf "$APP_DIR"
rm -f "$BIN_DIR/clipboard"
rm -f "$DESKTOP_DIR/Clipboard.desktop"

update-desktop-database "$DESKTOP_DIR"
echo "Clipboard uninstalled successfully!"
