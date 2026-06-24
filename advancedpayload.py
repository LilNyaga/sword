from Crypto.Cipher import AES 
import base64

#the secret key used for encryption/decryption
secret_key = 'my_secret_key_here'

#initialize vector
iv = "This is an IV456"

#encryption function
def encrypt_message(message):
    obj = AES.new(secret_key, AES.MODE_CFB,iv)
    return base64.b64encode(obj.encrypt(message))

#our malicious payload
payload = "malicious_code"
#encrypting the payload
encrypted_payload = encrypt_message(payload.encode())

print(f"Encrypted payload:{encrypted_payload}")

#encrypts the payload, thereby altering its signature and potentially evading antivirus detection