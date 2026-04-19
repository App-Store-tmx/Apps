#!/data/data/com.termux/files/usr/bin/bash
APP_DIR="$HOME/.local/share/NetScan"
BIN_DIR="/data/data/com.termux/files/usr/bin"
DESKTOP_DIR="$HOME/.local/share/applications"

echo "Removing NetScan..."
rm -rf "$APP_DIR"
rm -f "$BIN_DIR/netscan"
rm -f "$DESKTOP_DIR/NetScan.desktop"

update-desktop-database "$DESKTOP_DIR"
echo "NetScan uninstalled successfully!"
