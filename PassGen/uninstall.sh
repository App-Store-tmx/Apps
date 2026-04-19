#!/data/data/com.termux/files/usr/bin/bash
APP_DIR="$HOME/.local/share/PassGen"
BIN_DIR="/data/data/com.termux/files/usr/bin"
DESKTOP_DIR="$HOME/.local/share/applications"

echo "Removing PassGen..."
rm -rf "$APP_DIR"
rm -f "$BIN_DIR/passgen"
rm -f "$DESKTOP_DIR/PassGen.desktop"

update-desktop-database "$DESKTOP_DIR"
echo "PassGen uninstalled successfully!"
