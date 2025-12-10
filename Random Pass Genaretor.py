import random
import string

def generate_random_password(length=10):


    lowercase_chars = string.ascii_lowercase
    uppercase_chars = string.ascii_uppercase
    digit_chars = string.digits


    all_chars = lowercase_chars + uppercase_chars + digit_chars


    if length < 3:
        raise ValueError("Password length must be at least 3.")


    password_list = [
        random.choice(lowercase_chars),
        random.choice(uppercase_chars),
        random.choice(digit_chars)
    ]


    remaining_length = length - 3
    for _ in range(remaining_length):
        password_list.append(random.choice(all_chars))


    random.shuffle(password_list)

    
    password = "".join(password_list)

    return password


try:

    password_length = 10
    random_password = generate_random_password(password_length)

    print()
    
    print(f"Generated Password: {random_password}")
    print(f"Password Length: {len(random_password)}")

    print()

except ValueError as e:
    print(f"Error: {e}")