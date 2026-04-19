#!/data/data/com.termux/files/usr/bin/bash
APP_DIR="$HOME/.local/share/SysInfo"
BIN_DIR="/data/data/com.termux/files/usr/bin"
DESKTOP_DIR="$HOME/.local/share/applications"

echo "Removing SysInfo..."
rm -rf "$APP_DIR"
rm -f "$BIN_DIR/sysinfo"
rm -f "$DESKTOP_DIR/SysInfo.desktop"

update-desktop-database "$DESKTOP_DIR"
echo "SysInfo uninstalled successfully!"
