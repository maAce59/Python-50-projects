import os
import base64

FILE_TO_OPEN = 'passwords.txt'

# encoding
def encode(text):
    return base64.b64encode(text.encode()).decode()
# decoding
def decode(text):
    return base64.b64decode(text.encode()).decode()

def strength_checker(password):
    leng = len(password)
    upper_exists = any(char.isupper() for char in password)
    digit_exists = any(char.isdigit() for char in password)
    char_exists = any(char in '!@#$%^&*()_-+=,.?/' for char in password)
    count = sum([leng >= 8, upper_exists, digit_exists, char_exists])         #max num possible = 4  i.e.sum([True, True, True, True]) = 4

    return ['very weak', 'weak', 'medium', 'strong'][min(count, 3)]


def add_password():

    website = input("Website: ").strip()
    username = input("Username: ").strip()
    password = input("password: ").strip()

    pass_strength = strength_checker(password)
    collect_everything = f"{website}||{username}||{password}"
    encoded_line = encode(collect_everything)
    print(pass_strength)

    with open(FILE_TO_OPEN, 'a', encoding='utf-8' ) as f:
        f.write(encoded_line + '\n')

def view_password():
    if not os.path.exists(FILE_TO_OPEN):
        print("File doesn't exist")
        return

    with open(FILE_TO_OPEN, 'r', encoding='utf-8') as f:
        for line in f:
            trimmed_line = line.strip()
            if not trimmed_line:
                continue
            decoded_line = decode(trimmed_line)
            website, username, password = decoded_line.split("||")
            print(f"{website} | {username} | {password}")


def  update_credentials():

    if not os.path.exists(FILE_TO_OPEN):
            print("File not found")
            return
    
    target_website = input("Enter the websitename you want to update: ").strip()
    list_to_fill = []
    updated = False              # when we find target_website on the file, we switch this to True to inform that we have data to update and write to file

    with open(FILE_TO_OPEN, 'r', encoding='utf-8') as f:
        for line in f:
            trimmed_line = line.strip()
            if not trimmed_line:          # if the line is empty continue to next line in the file
                continue

            decoded_line = decode(trimmed_line)
            website, username, password = decoded_line.split("||")

            if website == target_website:
                new_username = input(f"Username: [{username}]").strip() or username
                new_password = input(f"Password: ").strip() or password
                print(strength_checker(new_password))

                naya_line = f"{website}||{new_username}||{new_password}"
                list_to_fill.append(encode(naya_line) + "\n")
                updated = True

            else:          #current line if isn't the one we are looking for, we still append it to the list
                list_to_fill.append(trimmed_line + "\n")

    if not updated:
        print("Website not found")
        return

    with open(FILE_TO_OPEN, 'w', encoding='utf-8') as f:
        f.writelines(list_to_fill)
    print("Credentials updated.")



    

def main():
    while True:
        print("\n Credential Manager")
        print("1. Add credential")
        print("2. View credential")
        print("3. Update credential")
        print("4. Exit")

        choice = input("Enter your choice: ")

        match choice:
            case "1": add_password()
            case "2": view_password()
            case "3": update_credentials()
            case "4": break

if __name__ == "__main__":
    main()

           