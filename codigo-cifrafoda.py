def caesar_decrypt(text, key):
    decrypted_text = ""
    min_char_code = 32  
    max_char_code = 126 
    range_size = max_char_code - min_char_code + 1 

    for char in text:
        char_code = ord(char)
        if min_char_code <= char_code <= max_char_code:
            shifted_code = ((char_code - min_char_code - key) % range_size) + min_char_code
            decrypted_text += chr(shifted_code)
        else:
            decrypted_text += char
    return decrypted_text

message1_encrypted = "59dql0wvrjC"
message2_encrypted = "hwhfldCjpdlo1frp"

key = 3

decrypted_message1_special_chars = caesar_decrypt(message1_encrypted, key)
decrypted_message2_special_chars = caesar_decrypt(message2_encrypted, key)

print(f"Original Encrypted Message 1: {message1_encrypted}")
print(f"Decrypted Message 1 (Key={key}, including special chars): {decrypted_message1_special_chars}")
print(f"\nOriginal Encrypted Message 2: {message2_encrypted}")
print(f"Decrypted Message 2 (Key={key}, including special chars): {decrypted_message2_special_chars}")
