"""
Tool Name: ZyLock
Description: Random Password Generator and Strength Checker
Author: Ahamad Husen (Zyn0x001)
GitHub: https://github.com/Zyn0x001
Version: 1.0 (Demo)
Date: 2025-11-12
"""

import random
import string


print("""
         ZZZZZZZZZZZZZZ  YYYY       YYYY  LLLL               OOOOOOO          CCCCCCC     KKKK     KKKK
         ZZZZZZZZZZZZZ    YYYY     YYYY   LLLL             OOOOOOOOOOO      CCCCCCCCCCC   KKKK    KKKK
                 ZZZZ      YYYY   YYYY    LLLL           OOOOOO  OOOOOO    CCCCC    CCCC  KKKK   KKKK
                ZZZZ        YYYY YYYY     LLLL           OOOOO    OOOOO   CCCC      CCCC  KKKK  KKKK
               ZZZZ          YYYYYYY      LLLL           OOOO      OOOO  CCCCC            KKKKKKKK
              ZZZZ            YYYYY       LLLL           OOOO      OOOO  ZYN0X            KKKKKKK
             ZZZZ             YYYYY       LLLL           OOOO      OOOO  CCCCC            KKKKKKKK
            ZZZZ              YYYY        LLLL           OOOOO    OOOOO   CCCC            KKKK  KKKK
           ZZZZ               YYYY        LLLL           OOOOOO  OOOOOO    CCCCC    CCCC  KKKK   KKKK
          ZZZZZZZZZZZZZ       YYYY        LLLLLLLLLLLLL    OOOOOOOOOOO      CCCCCCCCCCC   KKKK    KKKK              
         ZZZZZZZZZZZZZZ       YYYY        LLLLLLLLLLLLL      OOOOOOO          CCCCCCC     KKKK     KKKK""")



def generate_password(length=12):
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

print("Generated Password:", generate_password())


password = input("Enter your password: ")

is_long = False
has_number = False
has_special = False

if len(password) >= 10:
    is_long = True
if "0" in password or "1" in password or "2" in password or "3" in password or "4" in password or "5" in password or "6" in password or "7" in password or "8" in password  or "9" in password:
    has_number = True
if "!" in password or "@" in password or "#" in password or "$" in password or "%" in password or "&" in password or "*" in password:
    has_special = True

if is_long and has_number and has_special:
    print("Result: Strong")
else:
    pass
