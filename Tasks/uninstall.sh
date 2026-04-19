#!/data/data/com.termux/files/usr/bin/bash
APP_DIR="$HOME/.local/share/Tasks"
BIN_DIR="/data/data/com.termux/files/usr/bin"
DESKTOP_DIR="$HOME/.local/share/applications"

echo "Removing Tasks..."
rm -rf "$APP_DIR"
rm -f "$BIN_DIR/tasks"
rm -f "$DESKTOP_DIR/Tasks.desktop"

update-desktop-database "$DESKTOP_DIR"
echo "Tasks uninstalled successfully!"
