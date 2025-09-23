from cryptography.fernet import Fernet

def generate_key():
    key = Fernet.generate_key()
    with open("keyfile.key", "wb") as key_file:
        key_file.write(key)
    return key

def load_key():
    try:
        with open("keyfile.key", "rb") as key_file:
            return key_file.read()
    except FileNotFoundError:
        raise FileNotFoundError("Key file not found. Please generate a key first.")


def encrypt_image(file_path, output_path):
    key = load_key()
    cipher = Fernet(key)


    with open(file_path, "rb") as file:
        image_data = file.read()

    
    encrypted_data = cipher.encrypt(image_data)

    
    with open(output_path, "wb") as file:
        file.write(encrypted_data)



def decrypt_image(file_path, output_path):
    key = load_key()
    cipher = Fernet(key)

    
    with open(file_path, "rb") as file:
        encrypted_data = file.read()

    
    decrypted_data = cipher.decrypt(encrypted_data)


    with open(output_path, "wb") as file:
        file.write(decrypted_data)
