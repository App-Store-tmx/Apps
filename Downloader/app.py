import customtkinter as ctk
from tkinter import filedialog
import subprocess
import os
VERSION = "1.0.0"

class DownloaderApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Downloader")
        self.geometry("500x350")

        self.url_entry = ctk.CTkEntry(self, placeholder_text="Enter URL...", width=400)
        self.url_entry.pack(pady=30)

        self.dest_btn = ctk.CTkButton(self, text="Select Save Location", command=self.browse)
        self.dest_btn.pack(pady=10)
        self.dest = os.path.expanduser("~/Downloads")

        self.dl_btn = ctk.CTkButton(self, text="Download", fg_color="green", command=self.download)
        self.dl_btn.pack(pady=30)

        self.status = ctk.CTkLabel(self, text="Ready")
        self.status.pack()

    def browse(self):
        self.dest = filedialog.askdirectory()

    def download(self):
        url = self.url_entry.get()
        if url:
            self.status.configure(text="Downloading...")
            self.update()
            subprocess.run(["wget", "-P", self.dest, url])
            self.status.configure(text=f"Finished: {os.path.basename(url)}")

if __name__ == "__main__":
    app = DownloaderApp()
    app.mainloop()
