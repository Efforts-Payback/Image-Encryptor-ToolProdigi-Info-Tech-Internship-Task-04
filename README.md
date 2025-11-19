# 🔐 Pixel Image Encryption Tool (Tkinter + Python)

A simple and beginner-friendly image encryption tool created as part of my internship at **Prodigi Info Tech**.  
This tool encrypts and decrypts images using **pixel manipulation (XOR-based encryption)** — all through a clean Tkinter GUI.

---

## 🚀 Features
- Load any image (JPG, PNG, BMP) <br>
- Encrypt image using XOR pixel manipulation <br>
- Decrypt image using the same key <br>
- Save encrypted/decrypted images <br>
- Smooth “Processing… %” animation while working <br>
- Simple, clean Tkinter interface <br>
- Works completely offline <br>

---

## 🖥️ Requirements
Install Python 3.8 or above   <br>
Install Pillow:  <br>
--> pip install pillow   <br>

## 📌 How to Use

Clone this repository: <br>
> git clone https://github.com/your-username/pixel-encryptor.git <br>

Run the script: <br>
> python pixel_encryptor.py <br>

1. Click Load Image <br>
2. Enter an encryption key <br>
3. Click Encrypt Image or Decrypt Image <br>
4. Save the image if needed <br>

## 🔧 How It Works (Short Explanation)

Each pixel is extracted as (R, G, B) <br>
A pseudo-random XOR mask is generated using SHA-256 hash of the key <br>
Each pixel is XORed with a random byte <br>
Same operation reverses the encryption (since XOR twice = original) <br>
This makes the encrypted image unreadable without the correct key. <br>

## 📜 License
This project is for educational and ethical use only.
