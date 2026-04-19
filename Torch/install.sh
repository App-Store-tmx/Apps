#!/data/data/com.termux/files/usr/bin/bash
# Install script for Torch
echo "Installing system dependencies..."
pkg update -y
pkg install -y x11-repo
pkg install -y termux-api python-tkinter

echo "Installing Python dependencies..."
pip install customtkinter

echo "Setting up directories..."
APP_DIR="$HOME/.local/share/Torch"
BIN_DIR="/data/data/com.termux/files/usr/bin"
DESKTOP_DIR="$HOME/.local/share/applications"

mkdir -p "$APP_DIR"
mkdir -p "$DESKTOP_DIR"

echo "Copying files..."
cp app.py "$APP_DIR/"
cp launch.sh "$APP_DIR/"
cp icon.png "$APP_DIR/"
cp screenshot.png "$APP_DIR/"
cp Torch.desktop "$DESKTOP_DIR/"

echo "Creating executable wrapper..."
cat << 'EOF' > "$BIN_DIR/torch"
#!/data/data/com.termux/files/usr/bin/bash
bash "$HOME/.local/share/Torch/launch.sh" "$@"
EOF

chmod +x "$BIN_DIR/torch"
chmod +x "$APP_DIR/launch.sh"

echo "Updating desktop database..."
update-desktop-database "$DESKTOP_DIR"

echo "Torch installed successfully!"
