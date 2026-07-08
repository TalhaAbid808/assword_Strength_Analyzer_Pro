password = input("Enter password: ")
score = 0
has_upper = False
has_lower = False
has_digit = False
has_special_character = False
special_char ="@!#$%^7"
for char in password:
    if char .isupper():
        has_upper =True
    if char .islower():
        has_lower = True
    if char .isdigit():
        has_digit = True
    if char in special_char:
        has_special_character =True
if len(password) >=8:
    score +=1
if has_upper:
    score +=1
if has_lower:
    score +=1
if has_digit:
    score +=1
if has_special_character:
    score +=1
    print("score",score)
if score <=2:
    print("week password")
elif score <=4:
    print("Medium password")
else:
    print("Strong password")
