#!/data/data/com.termux/files/usr/bin/bash
APP_DIR="$HOME/.local/share/Notes"
BIN_DIR="/data/data/com.termux/files/usr/bin"
DESKTOP_DIR="$HOME/.local/share/applications"

echo "Removing Notes..."
rm -rf "$APP_DIR"
rm -f "$BIN_DIR/notes"
rm -f "$DESKTOP_DIR/Notes.desktop"

update-desktop-database "$DESKTOP_DIR"
echo "Notes uninstalled successfully!"
