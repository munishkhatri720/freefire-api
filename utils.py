from constants import MAIN_IV , MAIN_KEY
from Crypto.Cipher import AES

def pad(text: bytes) -> bytes:
    padding_length = AES.block_size - (len(text) % AES.block_size)
    return text + bytes([padding_length] * padding_length)

def encrypt_request(data : bytes , IV : bytes = MAIN_IV , KEY : bytes = MAIN_KEY) -> bytes:
    aes = AES.new(KEY, AES.MODE_CBC, IV)
    padded = pad(data)
    return aes.encrypt(padded)
