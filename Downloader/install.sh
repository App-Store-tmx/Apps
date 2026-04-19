#!/data/data/com.termux/files/usr/bin/bash
# Install script for Downloader
echo "Installing system dependencies..."
pkg update -y
pkg install -y x11-repo
pkg install -y wget python-tkinter

echo "Installing Python dependencies..."
pip install customtkinter

echo "Setting up directories..."
APP_DIR="$HOME/.local/share/Downloader"
BIN_DIR="/data/data/com.termux/files/usr/bin"
DESKTOP_DIR="$HOME/.local/share/applications"

mkdir -p "$APP_DIR"
mkdir -p "$DESKTOP_DIR"

echo "Copying files..."
cp app.py "$APP_DIR/"
cp launch.sh "$APP_DIR/"
cp icon.png "$APP_DIR/"
cp screenshot.png "$APP_DIR/"
cp Downloader.desktop "$DESKTOP_DIR/"

echo "Creating executable wrapper..."
cat << 'EOF' > "$BIN_DIR/downloader"
#!/data/data/com.termux/files/usr/bin/bash
bash "$HOME/.local/share/Downloader/launch.sh" "$@"
EOF

chmod +x "$BIN_DIR/downloader"
chmod +x "$APP_DIR/launch.sh"

echo "Updating desktop database..."
update-desktop-database "$DESKTOP_DIR"

echo "Downloader installed successfully!"
