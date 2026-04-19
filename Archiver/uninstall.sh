#!/data/data/com.termux/files/usr/bin/bash
APP_DIR="$HOME/.local/share/Archiver"
BIN_DIR="/data/data/com.termux/files/usr/bin"
DESKTOP_DIR="$HOME/.local/share/applications"

echo "Removing Archiver..."
rm -rf "$APP_DIR"
rm -f "$BIN_DIR/archiver"
rm -f "$DESKTOP_DIR/Archiver.desktop"

update-desktop-database "$DESKTOP_DIR"
echo "Archiver uninstalled successfully!"
