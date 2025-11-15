import tkinter as tk
from tkinter import filedialog, messagebox
from cryptography.fernet import Fernet
import os

# ─────────────────────────────────────────────
#   FONCTIONS
# ─────────────────────────────────────────────

def encrypt_file(file_path):
    key = Fernet.generate_key()
    cipher = Fernet(key)

    with open(file_path, "rb") as f:
        data = f.read()

    encrypted = cipher.encrypt(data)
    out_path = file_path + ".crypt"

    with open(out_path, "wb") as f:
        f.write(encrypted)

    return key, out_path


def decrypt_file(file_path, key):
    cipher = Fernet(key)

    with open(file_path, "rb") as f:
        encrypted = f.read()

    try:
        decrypted = cipher.decrypt(encrypted)
    except:
        messagebox.showerror("Erreur", "❌ Mauvaise clé !")
        return None

    out_path = file_path.replace(".crypt", "_decrypted")

    with open(out_path, "wb") as f:
        f.write(decrypted)

    return out_path


# ─────────────────────────────────────────────
#   POPUP POUR COPIER LA CLÉ
# ─────────────────────────────────────────────

def show_key_popup(key, output_file):
    win = tk.Toplevel(root)
    win.title("Clé de chiffrement")
    win.geometry("450x250")
    win.resizable(False, False)

    tk.Label(win, text="🔥 Fichier crypté avec succès !", font=("Arial", 14, "bold")).pack(pady=10)

    tk.Label(win, text=f"📄 Nouveau fichier :", font=("Arial", 11)).pack()
    tk.Label(win, text=output_file, font=("Arial", 10)).pack(pady=5)

    tk.Label(win, text="🔑 Clé de chiffrement :", font=("Arial", 11)).pack(pady=5)

    key_box = tk.Entry(win, width=55)
    key_box.insert(0, key.decode())
    key_box.pack(pady=5)

    def copy_key():
        win.clipboard_clear()
        win.clipboard_append(key.decode())
        messagebox.showinfo("Copié", "✔ Clé copiée dans le presse-papier !")

    tk.Button(win, text="Copier la clé", command=copy_key).pack(pady=10)


# ─────────────────────────────────────────────
#   UI TKINTER
# ─────────────────────────────────────────────

def select_encrypt():
    file_path = filedialog.askopenfilename(title="Choisis un fichier à crypter")
    if not file_path:
        return

    key, out_file = encrypt_file(file_path)
    show_key_popup(key, out_file)


def select_decrypt():
    file_path = filedialog.askopenfilename(title="Choisis un fichier .crypt")
    if not file_path:
        return

    key = simple_key_window()
    if not key:
        return

    out_file = decrypt_file(file_path, key.encode())
    if out_file:
        messagebox.showinfo(
            "Fichier décrypté",
            f"✔ Décryptage réussi !\n\n📄 Nouveau fichier :\n{out_file}"
        )


def simple_key_window():
    win = tk.Toplevel(root)
    win.title("Clé de déchiffrement")
    win.geometry("350x150")
    win.resizable(False, False)

    tk.Label(win, text="Entre la clé :", font=("Arial", 12)).pack(pady=10)
    key_entry = tk.Entry(win, width=40)
    key_entry.pack()

    result = {"key": None}

    def validate():
        result["key"] = key_entry.get()
        win.destroy()

    tk.Button(win, text="Valider", command=validate).pack(pady=10)

    win.wait_window()  
    return result["key"]


# ─────────────────────────────────────────────
#   MAIN WINDOW
# ─────────────────────────────────────────────

root = tk.Tk()
root.title("CryptoTool - WiraXx Edition")
root.geometry("300x180")
root.resizable(False, False)

tk.Label(root, text="🔐 CryptoTool", font=("Arial", 18, "bold")).pack(pady=10)

tk.Button(root, text="Crypter un fichier", font=("Arial", 12), width=20, command=select_encrypt).pack(pady=5)
tk.Button(root, text="Décrypter un fichier", font=("Arial", 12), width=20, command=select_decrypt).pack(pady=5)

root.mainloop()
