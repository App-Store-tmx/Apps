import customtkinter as ctk
import subprocess
import sys
import os

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class ClipboardApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Clipboard")
        self.geometry("500x400")
        
        # Load icon if it exists (for the window icon)
        icon_path = os.path.join(os.path.dirname(__file__), "icon.png")
        if os.path.exists(icon_path):
             try:
                 from PIL import Image
                 img = Image.open(icon_path)
                 self.wm_iconphoto(True, ctk.CTkImage(img))
             except:
                 pass

        self.label = ctk.CTkLabel(self, text="Clipboard - Manage clipboard.", font=ctk.CTkFont(size=16, weight="bold"))
        self.label.pack(pady=20, padx=20)
        
        self.btn = ctk.CTkButton(self, text="Run Action", command=self.run_action)
        self.btn.pack(pady=10)
        
        self.output = ctk.CTkTextbox(self, width=460, height=250)
        self.output.pack(pady=10, padx=20)

        if len(sys.argv) > 1:
            target_file = sys.argv[1]
            self.output.insert("0.0", f"Loaded target: {target_file}\n")
            self.target_file = target_file
        else:
            self.target_file = None

    def run_action(self):
        self.output.delete("0.0", "end")
        try:
            cmd = ["termux-clipboard-get"]
            if self.target_file:
                cmd.append(self.target_file)
            else:
                cmd.append("--help")
                
            result = subprocess.run(cmd, capture_output=True, text=True)
            output_text = result.stdout if result.stdout else result.stderr
            if not output_text:
                output_text = "Command executed with no output."
            self.output.insert("0.0", output_text)
        except Exception as e:
            self.output.insert("0.0", f"Error: {e}\nEnsure 'termux-clipboard-get' is installed.")

if __name__ == "__main__":
    app = ClipboardApp()
    app.mainloop()
