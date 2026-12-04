import string

# A -> 65
# Z -> 90
# a -> 97
# z -> 122

def encrypt(message, shift_by):
    answer = ''

    for char in message:
        if char in string.ascii_letters:
            base = ord('A') if char.isupper() else ord('a')    
            shifted_value = (ord(char) - base + shift_by) % 26 + base # Z 90 - 65 = 25 + 4
            answer += chr(shifted_value)
        else:
            answer += char
    return answer.strip()


def decrypt(message, key):
    return encrypt(message, -key)

message = encrypt("Mahesh Majhi", 4)
print(message)

print(decrypt("Qeliwl Qenlm", 4)
)
