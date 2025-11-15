import tkinter as tk
from tkinter import messagebox
import hashlib
import base64
import datetime
import random
import string

def generate_random_key(length=20):
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))

def derive_key(user_key):
    return hashlib.sha256(user_key.encode()).digest()

def xor_cipher(message_bytes, key_bytes):
    return bytes([b ^ key_bytes[i % len(key_bytes)] for i, b in enumerate(message_bytes)])

def save_to_file(encrypted_b64, user_key):
    with open("horizon_crypt_log.txt", "a", encoding="utf-8") as f:
        now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        f.write(f"[{now}]\nClé : {user_key}\nTexte crypté : {encrypted_b64}\n\n")

def crypter():
    message = text_input.get("1.0", tk.END).strip()
    if not message:
        messagebox.showwarning("Erreur", "Écris un message à crypter.")
        return

    user_key = generate_random_key()
    key = derive_key(user_key)
    message_bytes = message.encode()
    encrypted_bytes = xor_cipher(message_bytes, key)
    encrypted_b64 = base64.b64encode(encrypted_bytes).decode()

    result_output.delete("1.0", tk.END)
    result_output.insert(tk.END, encrypted_b64)

    key_output.delete(0, tk.END)
    key_output.insert(0, user_key)

    save_to_file(encrypted_b64, user_key)

def decrypter():
    encrypted_b64 = text_input.get("1.0", tk.END).strip()
    user_key = key_output.get().strip()

    if not encrypted_b64 or not user_key:
        messagebox.showwarning("Erreur", "Remplis le texte crypté et la phrase secrète.")
        return

    try:
        key = derive_key(user_key)
        encrypted_bytes = base64.b64decode(encrypted_b64)
        decrypted_bytes = xor_cipher(encrypted_bytes, key)
        decrypted_message = decrypted_bytes.decode()

        result_output.delete("1.0", tk.END)
        result_output.insert(tk.END, decrypted_message)

    except Exception as e:
        messagebox.showerror("Erreur", f"Décryptage échoué : {e}")

# Interface Horizon OS
app = tk.Tk()
app.title("Horizon Crypt")
app.geometry("720x550")
app.configure(bg="#0f0f1f")

style_font = ("Consolas", 12)
accent_color = "#1900ff"  # violet Horizon

title = tk.Label(app, text="🌌 HORIZON CRYPT", fg=accent_color, bg="#0f0f1f", font=("Segoe UI", 20, "bold"))
title.pack(pady=10)

# Zone message
text_label = tk.Label(app, text="📝 Message ou Texte crypté :", fg="white", bg="#0f0f1f", font=style_font)
text_label.pack()
text_input = tk.Text(app, height=6, width=80, bg="#1a1a2e", fg="#00ffee", insertbackground="white", font=style_font, borderwidth=0)
text_input.pack(pady=5)

# Zone clé générée
key_label = tk.Label(app, text="Clé générée automatiquement :", fg="white", bg="#0f0f1f", font=style_font)
key_label.pack()
key_output = tk.Entry(app, width=60, bg="#1a1a2e", fg="#00ffee", font=style_font, insertbackground="white", borderwidth=0)
key_output.pack(pady=5)

# Boutons
btn_frame = tk.Frame(app, bg="#0f0f1f")
btn_frame.pack(pady=10)

btn_encrypt = tk.Button(btn_frame, text="🔐 Crypter", command=crypter, bg=accent_color, fg="white", font=style_font, width=20, activebackground="#4b00cc")
btn_encrypt.pack(side=tk.LEFT, padx=10)

btn_decrypt = tk.Button(btn_frame, text="🔓 Décrypter", command=decrypter, bg="#ff0055", fg="white", font=style_font, width=20, activebackground="#cc0044")
btn_decrypt.pack(side=tk.LEFT, padx=10)

# Résultat
result_label = tk.Label(app, text="📄 Résultat :", fg="white", bg="#0f0f1f", font=style_font)
result_label.pack()
result_output = tk.Text(app, height=6, width=80, bg="#1a1a2e", fg="#00ffee", insertbackground="white", font=style_font, borderwidth=0)
result_output.pack(pady=5)

footer = tk.Label(app, text="🔒 Clé aléatoire sécurisée ", fg="#5555ff", bg="#0f0f1f", font=("Segoe UI", 9, "italic"))
footer.pack(pady=5)

app.mainloop()
