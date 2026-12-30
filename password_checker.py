import getpass

password= getpass.getpass("Enter your password:")

if not password:
    print("Error: Password cannot be empty!")
    exit()


length = len(password)
uppercase = any(char.isupper() for char in password)
lowercase = any(char.islower() for char in password)
digit = any(char.isdigit() for char in password)
special = any(not char.isalnum() and not char.isspace() for char in password)

score = 0

if length>=8:
    score += 1
if uppercase:
    score += 1
if lowercase:
    score += 1
if digit:
    score +=1
if special:
    score += 1
if score <= 2:
    print ("Your password is weak.")
elif score <= 4:
    print ("Your password is medium.")
else:
    print ("Your password is strong.")

print ("Your password length is:" , length)
print ("Contains Uppercase:" , uppercase)
print ("Contains Lowercase:", lowercase)
print ("Contains Digit:", digit)
print ("Contains Special Character:", special)

