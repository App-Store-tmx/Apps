import customtkinter as ctk
from tkinter import filedialog
import subprocess
import os
VERSION = "1.0.0"

class ImgConvertApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("ImgConvert")
        self.geometry("450x350")

        self.src_btn = ctk.CTkButton(self, text="Select Image", command=self.browse)
        self.src_btn.pack(pady=20)
        
        self.path = None
        self.path_label = ctk.CTkLabel(self, text="No file selected")
        self.path_label.pack()

        self.format_menu = ctk.CTkOptionMenu(self, values=["png", "jpg", "webp", "gif"])
        self.format_menu.pack(pady=20)

        ctk.CTkButton(self, text="Convert", fg_color="green", command=self.convert).pack(pady=10)

    def browse(self):
        self.path = filedialog.askopenfilename(filetypes=[("Images", "*.png *.jpg *.jpeg *.webp *.gif")])
        if self.path:
            self.path_label.configure(text=os.path.basename(self.path))

    def convert(self):
        if self.path:
            out = os.path.splitext(self.path)[0] + "." + self.format_menu.get()
            subprocess.run(["convert", self.path, out])
            self.path_label.configure(text=f"Saved as: {os.path.basename(out)}")

if __name__ == "__main__":
    app = ImgConvertApp()
    app.mainloop()
