#!/data/data/com.termux/files/usr/bin/bash
APP_DIR="$HOME/.local/share/PkgManager"
BIN_DIR="/data/data/com.termux/files/usr/bin"
DESKTOP_DIR="$HOME/.local/share/applications"

echo "Removing PkgManager..."
rm -rf "$APP_DIR"
rm -f "$BIN_DIR/pkgmanager"
rm -f "$DESKTOP_DIR/PkgManager.desktop"

update-desktop-database "$DESKTOP_DIR"
echo "PkgManager uninstalled successfully!"
