# consider the following script outline that attempts to crack a hashed password using a dictionary attack
import hashlib

def try_passwords(hash_to_crack,path_to_dictionary):
    with open(path_to_dictionary,'r') as file:
        for password in file.readlines():

            hashed_pw = hashlib.sha256(password.strip().encode()).hexdigest()
            if hashed_pw == hash_to_crack:

                return password.strip()


    return "password not found."

hash_to_crack = '5e884898da28047151d0e56f8dc6292773603d0d6aabbdd62a11ef721d1542d8'
dictionary_path = 'common_passwords.txt'
cracked_password = try_passwords(hash_to_crack,dictionary_path)

print(f'Cracked password: {cracked_password}')