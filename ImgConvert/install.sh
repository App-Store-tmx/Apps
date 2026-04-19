#!/data/data/com.termux/files/usr/bin/bash
# Install script for ImgConvert
echo "Installing system dependencies..."
pkg update -y
pkg install -y x11-repo
pkg install -y imagemagick python-tkinter

echo "Installing Python dependencies..."
pip install customtkinter pillow

echo "Setting up directories..."
APP_DIR="$HOME/.local/share/ImgConvert"
BIN_DIR="/data/data/com.termux/files/usr/bin"
DESKTOP_DIR="$HOME/.local/share/applications"

mkdir -p "$APP_DIR"
mkdir -p "$DESKTOP_DIR"

echo "Copying files..."
cp app.py "$APP_DIR/"
cp launch.sh "$APP_DIR/"
cp icon.png "$APP_DIR/"
cp screenshot.png "$APP_DIR/"
cp ImgConvert.desktop "$DESKTOP_DIR/"

echo "Creating executable wrapper..."
cat << 'EOF' > "$BIN_DIR/imgconvert"
#!/data/data/com.termux/files/usr/bin/bash
bash "$HOME/.local/share/ImgConvert/launch.sh" "$@"
EOF

chmod +x "$BIN_DIR/imgconvert"
chmod +x "$APP_DIR/launch.sh"

echo "Updating desktop database..."
update-desktop-database "$DESKTOP_DIR"

echo "Configuring Thunar Custom Actions..."
UCA_FILE="$HOME/.config/Thunar/uca.xml"
mkdir -p "$HOME/.config/Thunar"
if [ ! -f "$UCA_FILE" ]; then
    echo '<?xml version="1.0" encoding="UTF-8"?><actions></actions>' > "$UCA_FILE"
fi

if ! grep -q "<unique-id>ImgConvert-" "$UCA_FILE"; then
    sed -i 's|</actions>||' "$UCA_FILE"
    cat << 'EOF' >> "$UCA_FILE"
<action>
    <icon>/data/data/com.termux/files/home/.local/share/ImgConvert/icon.png</icon>
    <name>ImgConvert Action</name>
    <unique-id>ImgConvert-12345</unique-id>
    <command>imgconvert %F</command>
    <description>Convert images using ImageMagick.</description>
    <patterns>*</patterns>
    <directories/>
    <audio-files/>
    <image-files/>
    <other-files/>
    <text-files/>
    <video-files/>
</action>
</actions>
EOF
fi

echo "ImgConvert installed successfully!"
