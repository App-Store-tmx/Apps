import customtkinter as ctk
VERSION = "1.0.0"

class TasksApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Tasks")
        self.geometry("400x500")

        self.entry = ctk.CTkEntry(self, placeholder_text="Enter new task...", width=280)
        self.entry.pack(pady=20, padx=10, side="top", anchor="n")
        self.entry.bind("<Return>", lambda e: self.add_task())

        self.btn = ctk.CTkButton(self, text="Add", width=80, command=self.add_task)
        self.btn.pack(pady=5)

        self.scroll = ctk.CTkScrollableFrame(self, width=350, height=300)
        self.scroll.pack(pady=20, fill="both", expand=True)

    def add_task(self):
        task = self.entry.get()
        if task:
            frame = ctk.CTkFrame(self.scroll)
            frame.pack(fill="x", pady=2)
            ctk.CTkCheckBox(frame, text=task).pack(side="left", padx=10)
            ctk.CTkButton(frame, text="X", width=30, fg_color="red", command=frame.destroy).pack(side="right", padx=5)
            self.entry.delete(0, "end")

if __name__ == "__main__":
    app = TasksApp()
    app.mainloop()
