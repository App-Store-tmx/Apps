#!/data/data/com.termux/files/usr/bin/bash
APP_DIR="$HOME/.local/share/ProcessKiller"
BIN_DIR="/data/data/com.termux/files/usr/bin"
DESKTOP_DIR="$HOME/.local/share/applications"

echo "Removing ProcessKiller..."
rm -rf "$APP_DIR"
rm -f "$BIN_DIR/processkiller"
rm -f "$DESKTOP_DIR/ProcessKiller.desktop"

update-desktop-database "$DESKTOP_DIR"
echo "ProcessKiller uninstalled successfully!"
