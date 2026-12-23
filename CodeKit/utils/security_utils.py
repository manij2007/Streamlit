import secrets
import string
import hashlib

def generate_password(
    length : int = 16,
    use_uppercase : bool = True ,
    use_lowercase : bool = True ,
    use_digits : bool = True ,
    use_symbols : bool = True
) -> str:
    if not isinstance(length , int) or isinstance(length , bool):
        raise ValueError("Password length must be an integer.")
    if length < 1:
        raise ValueError("Password length must be at least 1.")
    options = [use_uppercase , use_lowercase , use_digits , use_symbols]
    if not all(isinstance(option , bool) for option in options):
        raise ValueError("Character options must be boolean.")
    character_pool = ""
    required_characters = []
    if use_uppercase:
        character_pool += string.ascii_uppercase
        required_characters.append(secrets.choice(string.ascii_uppercase))
    if use_lowercase:
        character_pool += string.ascii_lowercase
        required_characters.append(secrets.choice(string.ascii_lowercase))
    if use_digits:
        character_pool += string.digits
        required_characters.append(secrets.choice(string.digits))
    if use_symbols:
        symbols = "!@#$%^&*()-_=+[]{}?"
        character_pool += symbols
        required_characters.append(secrets.choice(symbols))
    if not character_pool:
        raise ValueError("At least one character type must be selected.")
    if length < len(required_characters):
        raise ValueError("Password length is too short for selected options.")
    remaining_length = length - len(required_characters)
    password_characters = required_characters + [
        secrets.choice(character_pool)
        for _ in range(remaining_length)]
    secrets.SystemRandom().shuffle(password_characters)
    return "".join(password_characters)

def generate_hash(
    text : str,
    algorithm : str = "sha256"
) -> str:
    if not isinstance(text , str):
        raise ValueError("Input must be a string.")
    supported_algorithms = {"sha256" , "sha512" , "sha3_256" , "blake2b"}
    if algorithm not in supported_algorithms:
        raise ValueError("Unsupported hash algorithm.")
    hash_object = hashlib.new(algorithm , text.encode("utf-8"))
    return hash_object.hexdigest()