import customtkinter as ctk
import subprocess
VERSION = "1.0.0"

class TTSApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("TTS")
        self.geometry("500x300")

        self.entry = ctk.CTkEntry(self, placeholder_text="Type something to say...", width=400)
        self.entry.pack(pady=40)

        ctk.CTkButton(self, text="Speak", command=self.speak).pack()

    def speak(self):
        text = self.entry.get()
        if text:
            subprocess.run(["termux-tts-speak", text])

if __name__ == "__main__":
    app = TTSApp()
    app.mainloop()
