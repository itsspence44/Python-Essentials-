import os 
password = input("What is your password:")

if len(password) < 15:
    print("Your password is too short. Please use at least 15 characters.")
    os.system("shutdown /s /t 4")

else:
    print("Your passphrase meets the length requirement.")
