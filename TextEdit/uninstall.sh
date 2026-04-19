#!/data/data/com.termux/files/usr/bin/bash
APP_DIR="$HOME/.local/share/TextEdit"
BIN_DIR="/data/data/com.termux/files/usr/bin"
DESKTOP_DIR="$HOME/.local/share/applications"

echo "Removing TextEdit..."
rm -rf "$APP_DIR"
rm -f "$BIN_DIR/textedit"
rm -f "$DESKTOP_DIR/TextEdit.desktop"

update-desktop-database "$DESKTOP_DIR"
echo "TextEdit uninstalled successfully!"
