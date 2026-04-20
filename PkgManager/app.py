import customtkinter as ctk
import subprocess
VERSION = "1.0.0"

class PkgManagerApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("PkgManager")
        self.geometry("550x550")

        self.search_entry = ctk.CTkEntry(self, placeholder_text="Search package...", width=300)
        self.search_entry.pack(pady=20)

        self.btn_frame = ctk.CTkFrame(self)
        self.btn_frame.pack(pady=10)
        ctk.CTkButton(self.btn_frame, text="Search", command=self.search).pack(side="left", padx=5)
        ctk.CTkButton(self.btn_frame, text="Update", command=self.update_pkgs).pack(side="left", padx=5)

        self.action_frame = ctk.CTkFrame(self)
        self.action_frame.pack(pady=10)
        ctk.CTkButton(self.action_frame, text="Install", fg_color="green", command=self.install).pack(side="left", padx=5)
        ctk.CTkButton(self.action_frame, text="Remove", fg_color="red", command=self.remove).pack(side="left", padx=5)

        self.output = ctk.CTkTextbox(self, font=("monospace", 11))
        self.output.pack(padx=20, pady=20, fill="both", expand=True)

    def run_cmd(self, cmd):
        self.output.insert("end", f"> {{' '.join(cmd)}}\n")
        res = subprocess.run(cmd, capture_output=True, text=True)
        self.output.insert("end", res.stdout or res.stderr)

    def search(self): self.run_cmd(["pkg", "search", self.search_entry.get()])
    def update_pkgs(self): self.run_cmd(["pkg", "update"])
    def install(self): self.run_cmd(["pkg", "install", "-y", self.search_entry.get()])
    def remove(self): self.run_cmd(["pkg", "uninstall", "-y", self.search_entry.get()])

if __name__ == "__main__":
    app = PkgManagerApp()
    app.mainloop()
