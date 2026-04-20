import customtkinter as ctk
import subprocess
VERSION = "1.0.0"

class NetScanApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("NetScan")
        self.geometry("550x500")

        self.target_entry = ctk.CTkEntry(self, placeholder_text="Target (e.g. 192.168.1.0/24)", width=300)
        self.target_entry.pack(pady=20)

        self.mode = ctk.CTkOptionMenu(self, values=["Quick Scan", "Service Detect", "All Ports"])
        self.mode.pack(pady=10)

        ctk.CTkButton(self, text="Start Scan", command=self.scan).pack(pady=20)

        self.output = ctk.CTkTextbox(self, font=("monospace", 12))
        self.output.pack(padx=20, pady=10, fill="both", expand=True)

    def scan(self):
        target = self.target_entry.get()
        if target:
            self.output.delete("0.0", "end")
            cmd = ["nmap"]
            if self.mode.get() == "Quick Scan": cmd.append("-F")
            elif self.mode.get() == "Service Detect": cmd.append("-sV")
            elif self.mode.get() == "All Ports": cmd.append("-p-")
            cmd.append(target)
            
            res = subprocess.run(cmd, capture_output=True, text=True)
            self.output.insert("end", res.stdout or res.stderr)

if __name__ == "__main__":
    app = NetScanApp()
    app.mainloop()
