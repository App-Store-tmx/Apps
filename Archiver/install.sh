#!/data/data/com.termux/files/usr/bin/bash
# Install script for Archiver
echo "Installing system dependencies..."
pkg update -y
pkg install -y x11-repo
pkg install -y p7zip python-tkinter

echo "Installing Python dependencies..."
pip install customtkinter

echo "Setting up directories..."
APP_DIR="$HOME/.local/share/Archiver"
BIN_DIR="/data/data/com.termux/files/usr/bin"
DESKTOP_DIR="$HOME/.local/share/applications"

mkdir -p "$APP_DIR"
mkdir -p "$DESKTOP_DIR"

echo "Copying files..."
cp app.py "$APP_DIR/"
cp launch.sh "$APP_DIR/"
cp icon.png "$APP_DIR/"
cp screenshot.png "$APP_DIR/"
cp Archiver.desktop "$DESKTOP_DIR/"

echo "Creating executable wrapper..."
cat << 'EOF' > "$BIN_DIR/archiver"
#!/data/data/com.termux/files/usr/bin/bash
bash "$HOME/.local/share/Archiver/launch.sh" "$@"
EOF

chmod +x "$BIN_DIR/archiver"
chmod +x "$APP_DIR/launch.sh"

echo "Updating desktop database..."
update-desktop-database "$DESKTOP_DIR"

echo "Configuring Thunar Custom Actions..."
UCA_FILE="$HOME/.config/Thunar/uca.xml"
mkdir -p "$HOME/.config/Thunar"
if [ ! -f "$UCA_FILE" ]; then
    echo '<?xml version="1.0" encoding="UTF-8"?><actions></actions>' > "$UCA_FILE"
fi

if ! grep -q "<unique-id>Archiver-" "$UCA_FILE"; then
    sed -i 's|</actions>||' "$UCA_FILE"
    cat << 'EOF' >> "$UCA_FILE"
<action>
    <icon>/data/data/com.termux/files/home/.local/share/Archiver/icon.png</icon>
    <name>Archiver Action</name>
    <unique-id>Archiver-12345</unique-id>
    <command>archiver %F</command>
    <description>GUI for 7z extraction and compression.</description>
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

echo "Archiver installed successfully!"
