# Personal Project by Onnesty "Genshin Gooner"
import string
from pathlib import Path
def decrypt (data, write_path):
    char_list = list(string.digits)
    byte_lst = []
    write_path = write_path.strip()
    with open(write_path, 'wb') as write_file:
        for line in data: # For every line contains a crypt that can be decrypted to get the original byte
            line = line.strip()
            crypt_length = len(line) - 10 # Determines the length of the encrypted message by ignoring all the key characters which is 10
            key = []
            crypt = []
            message = ""
            sentence_index = 0

            while sentence_index < 5: # Adds the first 5 indexes to the key list
                char = line[sentence_index]
                key.append (char)
                sentence_index += 1
            while sentence_index < 5 + crypt_length: # Adds only the length of the message
                char = line[sentence_index]
                crypt.append (char)
                sentence_index += 1
            while sentence_index < len(line): # Adds the rest of the sentence which is the rest of the key
                char = line[sentence_index]
                key.append (char)
                sentence_index += 1
            
            for char in crypt:
                key_index = key.index(char) # Searches key list for the index of every character in crypt
                decrypted_char = char_list [key_index] # The index of char in key list can be inputed in the char_list since the real char and the key char share the same index but on diff lists
                message += decrypted_char      
            byte_lst.append(int(message))

        byte_lst = bytes(byte_lst)
        write_file.write(byte_lst)


def main():
    while True:
        read_path = input(f"Provide the Path to Read: ").strip('"\'')
        write_path = input(f"Provide the Path to Write: ").strip('"\'')
        read_path = read_path.strip()
        if Path(read_path).exists():
            break
        else:
            print("Path does not exist")
    with open(read_path, 'r') as file:
        decrypt (file, write_path)

main()