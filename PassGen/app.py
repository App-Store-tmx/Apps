import customtkinter as ctk
import random
import string
VERSION = "1.0.0"

ctk.set_appearance_mode("dark")

class PassGenApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("PassGen")
        self.geometry("400x450")

        self.label = ctk.CTkLabel(self, text="Password Generator", font=ctk.CTkFont(size=20, weight="bold"))
        self.label.pack(pady=20)

        self.result_entry = ctk.CTkEntry(self, width=300, height=40, font=ctk.CTkFont(size=16))
        self.result_entry.pack(pady=10)

        self.length_slider = ctk.CTkSlider(self, from_=8, to=32, number_of_steps=24)
        self.length_slider.set(16)
        self.length_slider.pack(pady=10)
        
        self.len_label = ctk.CTkLabel(self, text="Length: 16")
        self.len_label.pack()
        self.length_slider.configure(command=lambda v: self.len_label.configure(text=f"Length: {int(v)}"))

        self.sym_var = ctk.BooleanVar(value=True)
        ctk.CTkCheckBox(self, text="Include Symbols", variable=self.sym_var).pack(pady=5)

        ctk.CTkButton(self, text="Generate", command=self.generate).pack(pady=20)

    def generate(self):
        length = int(self.length_slider.get())
        chars = string.ascii_letters + string.digits
        if self.sym_var.get():
            chars += string.punctuation
        
        password = "".join(random.choice(chars) for _ in range(length))
        self.result_entry.delete(0, "end")
        self.result_entry.insert(0, password)

if __name__ == "__main__":
    app = PassGenApp()
    app.mainloop()
