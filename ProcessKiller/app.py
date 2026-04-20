import customtkinter as ctk
import subprocess
VERSION = "1.0.0"

class ProcessKillerApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("ProcessKiller")
        self.geometry("500x450")

        self.entry = ctk.CTkEntry(self, placeholder_text="Process Name or PID...", width=300)
        self.entry.pack(pady=30)

        ctk.CTkButton(self, text="Kill Process", fg_color="red", command=self.kill).pack(pady=10)
        ctk.CTkButton(self, text="List Processes (ps)", command=self.list_ps).pack(pady=10)

        self.output = ctk.CTkTextbox(self, font=("monospace", 11))
        self.output.pack(padx=20, pady=20, fill="both", expand=True)

    def kill(self):
        target = self.entry.get()
        if target:
            res = subprocess.run(["killall", target] if not target.isdigit() else ["kill", "-9", target], capture_output=True, text=True)
            self.output.insert("end", f"Killed {{target}}: {{res.stderr or 'Success'}}\n")

    def list_ps(self):
        res = subprocess.run(["ps", "-A"], capture_output=True, text=True)
        self.output.delete("0.0", "end")
        self.output.insert("end", res.stdout)

if __name__ == "__main__":
    app = ProcessKillerApp()
    app.mainloop()
