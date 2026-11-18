import random
import string

passwords = {}

#load exiting password file

try:
    with open ("passwords.txt") as file:
        for line in file:
            website, pwd = line.strip().split(":")
            passwords[website] = pwd
except:
    pass

def generate_password():
    chars = string.ascii_letters + string.digits + "!#$*&%~"
    password = "".join(random.choice(chars) for _ in range(8))
    return password
