#!/data/data/com.termux/files/usr/bin/bash
APP_DIR="$HOME/.local/share/ImgConvert"
BIN_DIR="/data/data/com.termux/files/usr/bin"
DESKTOP_DIR="$HOME/.local/share/applications"

echo "Removing ImgConvert..."
rm -rf "$APP_DIR"
rm -f "$BIN_DIR/imgconvert"
rm -f "$DESKTOP_DIR/ImgConvert.desktop"

update-desktop-database "$DESKTOP_DIR"
echo "ImgConvert uninstalled successfully!"
