#!/data/data/com.termux/files/usr/bin/bash
APP_DIR="$HOME/.local/share/UrlOpener"
BIN_DIR="/data/data/com.termux/files/usr/bin"
DESKTOP_DIR="$HOME/.local/share/applications"

echo "Removing UrlOpener..."
rm -rf "$APP_DIR"
rm -f "$BIN_DIR/urlopener"
rm -f "$DESKTOP_DIR/UrlOpener.desktop"

update-desktop-database "$DESKTOP_DIR"
echo "UrlOpener uninstalled successfully!"
