import customtkinter as ctk
import subprocess
VERSION = "1.0.0"

class WeatherApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Weather")
        self.geometry("600x600")

        self.city_entry = ctk.CTkEntry(self, placeholder_text="Enter City Name...", width=300)
        self.city_entry.pack(pady=20)

        ctk.CTkButton(self, text="Get Weather", command=self.fetch).pack(pady=10)

        self.output = ctk.CTkTextbox(self, font=("monospace", 12))
        self.output.pack(padx=20, pady=20, fill="both", expand=True)

    def fetch(self):
        city = self.city_entry.get()
        if city:
            self.output.delete("0.0", "end")
            res = subprocess.run(["curl", "-s", f"wttr.in/{{city}}?m"], capture_output=True, text=True)
            self.output.insert("end", res.stdout)

if __name__ == "__main__":
    app = WeatherApp()
    app.mainloop()
