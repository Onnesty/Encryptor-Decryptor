# Personal Project by Onnesty "Genshin Gooner"
import random
import string
from pathlib import Path
def encrypt (data,write_path):
    char_list = list(string.digits)
    write_path = write_path.strip()
    with open(write_path, 'w') as file:
        for byte in data: # Iterates over every byte (0-255) num
            key = char_list.copy()
            random.shuffle(key)
            key_index = 0
            
            message = ""
            while key_index < 5: # Adds the first half of the key first
                message += key[key_index] # Adds the index of the key 
                key_index += 1
            for char in str(byte): 
                letter_index = char_list.index(char) # Where the letter is in the char list
                encrypted_char = key[letter_index] # Accesses the random char that is inline with the index in char list
                message += encrypted_char # Adds the encrypted char
            while key_index < len(char_list): # Adds the second half of the key
                message += key[key_index] # Adds the index of the key 
                key_index += 1
            file.write(f'{message}\n')

def main():
    while True:
        read_path = input(f"Provide the Path to Read: ").strip('"\'')
        write_path = input(f"Provide the Path to Write: ").strip('"\'')
        read_path = read_path.strip()
        if Path(read_path).exists():
            break
        else:
            print("Path does not exist")
    with open(read_path, 'rb') as file:
        data = file.read() 
    
    encrypt (data, write_path)

main()
