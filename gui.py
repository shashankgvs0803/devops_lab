from tkinter import Tk, Label, Button, filedialog, messagebox, Frame
from core import generate_key, encrypt_image, decrypt_image


def encrypt_image_gui():
    file_path = filedialog.askopenfilename(
        title="Select Image to Encrypt",
        filetypes=(("Image Files", "*.jpg;*.jpeg;*.png;*.bmp"), ("All Files", "*.*")),
    )
    if not file_path:
        return

    output_path = filedialog.asksaveasfilename(
        title="Save Encrypted Image As",
        defaultextension=".enc",
        filetypes=(("Encrypted Files", "*.enc"), ("All Files", "*.*")),
    )
    if not output_path:
        return

    try:
        encrypt_image(file_path, output_path)
        messagebox.showinfo("Success", f"Image encrypted and saved to {output_path}")
    except Exception as e:
        messagebox.showerror("Error", str(e))



def decrypt_image_gui():
    file_path = filedialog.askopenfilename(
        title="Select Encrypted File to Decrypt",
        filetypes=(("Encrypted Files", "*.enc"), ("All Files", "*.*")),
    )
    if not file_path:
        return

    output_path = filedialog.asksaveasfilename(
        title="Save Decrypted Image As",
        defaultextension=".jpg",
        filetypes=(("Image Files", "*.jpg;*.jpeg;*.png;*.bmp"), ("All Files", "*.*")),
    )
    if not output_path:
        return

    try:
        decrypt_image(file_path, output_path)
        messagebox.showinfo("Success", f"Image decrypted and saved to {output_path}")
    except Exception as e:
        messagebox.showerror("Error", str(e))



def generate_key_gui():
    try:
        generate_key()
        messagebox.showinfo("Success", "Key file generated and saved as 'keyfile.key'.")
    except Exception as e:
        messagebox.showerror("Error", str(e))



def create_gui():
    root = Tk()
    root.title("Image Encryptor/Decryptor")


    root.geometry("600x400")  
    root.minsize(400, 300)    
    root.maxsize(1200, 800)   

    
    main_frame = Frame(root)
    main_frame.pack(fill="both", expand=True, padx=20, pady=20)


    Label(main_frame, text="Image Encryptor and Decryptor", font=("Arial", 20, "bold")).pack(pady=10)

    
    Button(main_frame, text="Generate Key", width=20, height=2, command=generate_key_gui).pack(pady=20)
    Button(main_frame, text="Encrypt Image", width=20, height=2, command=encrypt_image_gui).pack(pady=20)
    Button(main_frame, text="Decrypt Image", width=20, height=2, command=decrypt_image_gui).pack(pady=20)



    root.mainloop()
print("hello world")