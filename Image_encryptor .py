from tkinter import *
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import os
import hashlib
import random

# ---------- Utility ----------
def load_image(path):
    img = Image.open(path).convert("RGB")
    return img

def img_to_tk(img, max_size=(400, 350)):
    w, h = img.size
    mw, mh = max_size
    scale = min(mw / w, mh / h, 1)
    if scale < 1:
        img = img.resize((int(w * scale), int(h * scale)))
    return ImageTk.PhotoImage(img)

def hash_key(key):
    """Convert key into stable integer."""
    h = hashlib.sha256(key.encode()).digest()
    return int.from_bytes(h[:8], 'big')

# ---------- XOR Encryption ----------
def xor_encrypt(img, key):
    """XOR encryption (same function is used for decryption)."""
    rnd = random.Random(hash_key(key))
    pixels = list(img.getdata())
    encrypted = []
    for r, g, b in pixels:
        encrypted.append((
            r ^ rnd.getrandbits(8),
            g ^ rnd.getrandbits(8),
            b ^ rnd.getrandbits(8)
        ))
    new_img = Image.new("RGB", img.size)
    new_img.putdata(encrypted)
    return new_img

# ---------- GUI ----------
class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Pixel Encryptor")
        self.root.geometry("820x500")
        self.root.resizable(False, False)

        self.original_img = None
        self.current_img = None
        self.preview_obj = None
        self.file_path = None

        # ----- Left Controls -----
        left = Frame(root, width=250, bg="#ffffff", padx=15, pady=20)
        left.pack(side=LEFT, fill=Y)

        Label(left, text="Pixel Image Encryptor", font=("Arial", 14, "bold")).pack(anchor="w", pady=10)

        Button(left, text="Load Image", command=self.load_image, width=20).pack(pady=5)

        Label(left, text="Encryption Key:", font=("Arial", 10)).pack(anchor="w", pady=(20, 5))
        self.key_entry = Entry(left, width=25)
        self.key_entry.pack()

        Button(left, text="Encrypt Image", command=self.encrypt, width=20).pack(pady=15)
        Button(left, text="Decrypt Image", command=self.decrypt, width=20).pack(pady=5)

        Button(left, text="Save Image", command=self.save_image, width=20).pack(pady=20)

        self.status = Label(left, text="Load an image to begin", fg="gray")
        self.status.pack(anchor="w", pady=10)

        # ----- Right Preview -----
        self.preview = Label(root, bg="#dddddd")
        self.preview.pack(side=RIGHT, expand=True, fill=BOTH)

    # ---------- UI Actions ----------
    def load_image(self):
        path = filedialog.askopenfilename(
            title="Select Image",
            filetypes=[("Images", "*.png *.jpg *.jpeg *.bmp")]
        )
        if not path:
            return

        self.original_img = load_image(path)
        self.current_img = self.original_img.copy()
        self.file_path = path

        self.show_preview()
        self.status.config(text=f"Loaded: {os.path.basename(path)}")

    def show_preview(self):
        if self.current_img:
            tk_img = img_to_tk(self.current_img)
            self.preview_obj = tk_img
            self.preview.config(image=tk_img)

    def encrypt(self):
        if not self.current_img:
            messagebox.showwarning("Error", "Load image first.")
            return

        key = self.key_entry.get().strip()
        if not key:
            messagebox.showwarning("Missing Key", "Enter encryption key.")
            return

        self.current_img = xor_encrypt(self.current_img, key)
        self.show_preview()
        self.status.config(text="Image Encrypted")

    def decrypt(self):
        if not self.current_img:
            messagebox.showwarning("Error", "Load image first.")
            return

        key = self.key_entry.get().strip()
        if not key:
            messagebox.showwarning("Missing Key", "Enter decryption key.")
            return

        # Same function decrypts
        self.current_img = xor_encrypt(self.current_img, key)
        self.show_preview()
        self.status.config(text="Image Decrypted")

    def save_image(self):
        if not self.current_img:
            messagebox.showwarning("Error", "Nothing to save.")
            return

        path = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[("PNG", "*.png")]
        )
        if not path:
            return

        self.current_img.save(path)
        self.status.config(text="Image Saved Successfully")

# ---------- Run ----------
root = Tk()
App(root)
root.mainloop()
