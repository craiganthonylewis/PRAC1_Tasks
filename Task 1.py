import os
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import padding
from cryptography.hazmat.backends import default_backend

def encrypt_icecream_bmp(path, key):

    #Read BMP file and separate header from pixel data
    with open(path, "rb") as f:
        header, data = f.read(54), f.read()

    #Apply PKCS7 padding to fit 16-byte block boundaries (required for ECB/CBC)
    padder = padding.PKCS7(128).padder()
    padded = padder.update(data) + padder.finalize()

    #Define cipher configurations for all three modes
    configs = [
        ("ecb_encrypted.bmp", modes.ECB(), padded),
        ("cbc_encrypted.bmp", modes.CBC(os.urandom(16)), padded),  #CBC requires a random 16-byte IV
        ("ctr_encrypted.bmp", modes.CTR(os.urandom(16)), data)  #CTR acts as a stream cipher (no padding)
    ]

    #Loop through configurations, encrypt data, and save with the original header
    for filename, mode, payload in configs:
        cipher = Cipher(algorithms.AES(key), mode, backend=default_backend())
        ct = cipher.encryptor().update(payload) + cipher.encryptor().finalize()
        with open(filename, "wb") as f:
            f.write(header + ct)
    print("Image encryption complete for ECB, CBC, and CTR.")

def cbc_bitflip():

    key, iv = os.urandom(16), os.urandom(16)

    #Plaintext structured so "False" is fully contained within the first 16-byte block
    plaintext = b"admin=False;data=test"

    #Pad and encrypt the message using CBC mode
    padder = padding.PKCS7(128).padder()
    padded = padder.update(plaintext) + padder.finalize()
    cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())
    ct = cipher.encryptor().update(padded) + cipher.encryptor().finalize()

    #Prepend IV so it acts as block C_0 in our bytearray
    full_ct = bytearray(iv + ct)

    #Execute the bit-flip using XOR (changing "False" to "True;" at index 6)
    target_str = b"False"
    desired_str = b"True;"
    start_index = 6  #Index where "False" begins in the first block / IV

    for i, (orig, new) in enumerate(zip(target_str, desired_str)):
        full_ct[start_index + i] ^= (orig ^ new)

    #Separate modified IV and ciphertext blocks, then decrypt
    mod_iv = bytes(full_ct[:16])
    mod_ct = bytes(full_ct[16:])
    decryptor = Cipher(algorithms.AES(key), modes.CBC(mod_iv), backend=default_backend()).decryptor()
    dec_padded = decryptor.update(mod_ct) + decryptor.finalize()

    #Unpad and verify the modified plaintext contains the injected admin string
    unpadder = padding.PKCS7(128).unpadder()
    decrypted = unpadder.update(dec_padded) + unpadder.finalize()

    print(f"Decrypted After Attack: {decrypted}")
    assert b"admin=True;" in decrypted
    print("CBC Bit-Flipping Attack Successful!")

if __name__ == "__main__":
    key = os.urandom(16)
    if os.path.exists("images/icecream.bmp"):
        encrypt_icecream_bmp("images/icecream.bmp", key)
    else:
        print("Warning: 'images/icecream.bmp' not found.")
    cbc_bitflip()