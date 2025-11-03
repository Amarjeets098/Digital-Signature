import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageDraw

class SignatureApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Digital Hand Signature Pad")
        self.root.geometry("600x400")
        self.root.configure(bg="#f0f0f0")

        # Canvas for drawing signature
        self.canvas = tk.Canvas(root, bg="white", width=500, height=250, relief="ridge", bd=2)
        self.canvas.pack(pady=20)

        # Buttons
        btn_frame = tk.Frame(root, bg="#f0f0f0")
        btn_frame.pack()

        tk.Button(btn_frame, text="Clear", command=self.clear_canvas,
                  bg="#e67e22", fg="white", width=12, font=("Arial", 10, "bold")).grid(row=0, column=0, padx=10)

        tk.Button(btn_frame, text="Save Signature", command=self.save_signature,
                  bg="#2ecc71", fg="white", width=15, font=("Arial", 10, "bold")).grid(row=0, column=1, padx=10)

        # Image for saving
        self.image = Image.new("RGB", (500, 250), "white")
        self.draw = ImageDraw.Draw(self.image)

        # Bind mouse events
        self.canvas.bind("<Button-1>", self.start_draw)
        self.canvas.bind("<B1-Motion>", self.draw_signature)

        self.last_x, self.last_y = None, None

    def start_draw(self, event):
        self.last_x, self.last_y = event.x, event.y

    def draw_signature(self, event):
        x, y = event.x, event.y
        if self.last_x and self.last_y:
            self.canvas.create_line(self.last_x, self.last_y, x, y, fill="black", width=2)
            self.draw.line([(self.last_x, self.last_y), (x, y)], fill="black", width=2)
        self.last_x, self.last_y = x, y

    def clear_canvas(self):
        self.canvas.delete("all")
        self.image = Image.new("RGB", (500, 250), "white")
        self.draw = ImageDraw.Draw(self.image)

    def save_signature(self):
        filename = "signatures/user_signature.png"
        self.image.save(filename)
        messagebox.showinfo("Saved", f"Signature saved successfully as {filename}!")

root = tk.Tk()
app = SignatureApp(root)
root.mainloop()
