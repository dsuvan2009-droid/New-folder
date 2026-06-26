import random
import string

password = ''.join(random.sample(string.ascii_letters + string.digits, 12))
print(password)

char_lower = random.choice(string.ascii_lowercase)

char_upper = random.choice(string.ascii_uppercase)

char_digit = random.choice(string.digits)

password_chars = [char_lower, char_upper, char_digit]
print(password_chars)
