import base64
from urllib.parse import quote , unquote

def encode_base64(text : str) -> str:
    encoded = base64.b64encode(text.encode("utf-8"))
    return encoded.decode("utf-8")

def decode_base64(encoded_text : str) -> str:
    decoded = base64.b64decode(encoded_text , validate=True)
    return decoded.decode("utf-8")

def encode_url(text : str) -> str:
    return quote(text , safe = "")

def decode_url(encoded_text : str) -> str:
    return unquote(encoded_text , encoding = "utf-8" , errors = "strict")