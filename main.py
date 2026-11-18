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

