import customtkinter as ctk
import os
VERSION = "1.0.0"

class NotesApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Notes")
        self.geometry("600x450")
        
        self.notes_dir = os.path.expanduser("~/SimpleNotes")
        os.makedirs(self.notes_dir, exist_ok=True)

        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=3)
        self.grid_rowconfigure(0, weight=1)

        self.sidebar = ctk.CTkScrollableFrame(self, width=150)
        self.sidebar.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)
        
        self.editor = ctk.CTkTextbox(self)
        self.editor.grid(row=0, column=1, sticky="nsew", padx=10, pady=10)

        self.refresh_list()

    def refresh_list(self):
        for child in self.sidebar.winfo_children(): child.destroy()
        ctk.CTkButton(self.sidebar, text="+ New Note", command=self.new_note).pack(fill="x", pady=5)
        for f in os.listdir(self.notes_dir):
            if f.endswith(".txt"):
                btn = ctk.CTkButton(self.sidebar, text=f[:-4], fg_color="transparent", text_color=("gray10", "gray90"), anchor="w", command=lambda x=f: self.load_note(x))
                btn.pack(fill="x")

    def new_note(self):
        self.editor.delete("0.0", "end")
        self.current_note = None

    def load_note(self, filename):
        self.current_note = filename
        with open(os.path.join(self.notes_dir, filename), "r") as f:
            self.editor.delete("0.0", "end")
            self.editor.insert("0.0", f.read())

    def save_note(self):
        content = self.editor.get("0.0", "end").strip()
        if content:
            name = content.split("\n")[0][:15] or "untitled"
            with open(os.path.join(self.notes_dir, f"{name}.txt"), "w") as f:
                f.write(content)
            self.refresh_list()

if __name__ == "__main__":
    # Note: Simplified for the demo, normally would add a save button
    app = NotesApp()
    app.mainloop()
