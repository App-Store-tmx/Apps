#!/data/data/com.termux/files/usr/bin/bash
APP_DIR="$HOME/.local/share/TTS"
BIN_DIR="/data/data/com.termux/files/usr/bin"
DESKTOP_DIR="$HOME/.local/share/applications"

echo "Removing TTS..."
rm -rf "$APP_DIR"
rm -f "$BIN_DIR/tts"
rm -f "$DESKTOP_DIR/TTS.desktop"

update-desktop-database "$DESKTOP_DIR"
echo "TTS uninstalled successfully!"
