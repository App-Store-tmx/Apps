#!/data/data/com.termux/files/usr/bin/bash
APP_DIR="$HOME/.local/share/Torch"
BIN_DIR="/data/data/com.termux/files/usr/bin"
DESKTOP_DIR="$HOME/.local/share/applications"

echo "Removing Torch..."
rm -rf "$APP_DIR"
rm -f "$BIN_DIR/torch"
rm -f "$DESKTOP_DIR/Torch.desktop"

update-desktop-database "$DESKTOP_DIR"
echo "Torch uninstalled successfully!"
