#!/data/data/com.termux/files/usr/bin/bash
APP_DIR="$HOME/.local/share/Calc"
BIN_DIR="/data/data/com.termux/files/usr/bin"
DESKTOP_DIR="$HOME/.local/share/applications"

echo "Removing Calc..."
rm -rf "$APP_DIR"
rm -f "$BIN_DIR/calc"
rm -f "$DESKTOP_DIR/Calc.desktop"

update-desktop-database "$DESKTOP_DIR"
echo "Calc uninstalled successfully!"
