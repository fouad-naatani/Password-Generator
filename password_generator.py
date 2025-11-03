# project creat a password generator
import random
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']
print('''  
    ____                                         
  / ____|                                        
 | (___   ___  ___ _   _ _ __ ___                
  \___ \ / _ \/ __| | | | '__/ _ \               
  ____) |  __/ (__| |_| | | |  __/               
 |_____/ \___|\___|\__,_|_|  \___|         _     
 |  __ \                                  | |    
 | |__) |_ _ ___ _____      _____  _ __ __| |    
 |  ___/ _` / __/ __\ \ /\ / / _ \| '__/ _` |    
 | |  | (_| \__ \__ \\ V  V / (_) | | | (_| |    
 |_|___\__,_|___/___/ \_/\_/ \___/|_|  \__,_|    
  / ____|                         | |            
 | |  __  ___ _ __   ___ _ __ __ _| |_ ___  _ __ 
 | | |_ |/ _ \ '_ \ / _ \ '__/ _` | __/ _ \| '__|
 | |__| |  __/ | | |  __/ | | (_| | || (_) | |   
  \_____|\___|_| |_|\___|_|  \__,_|\__\___/|_|   
                                                 
''')

print("Welcome to the PyPassword Generator!")
nb_letters= int(input("How many letters would you like in your password?\n"))
nb_symbols = int(input(f"How many symbols would you like?\n"))
nb_numbers = int(input(f"How many numbers would you like?\n"))
'''method 1
password_list = []
for n in range(0,nb_letters) :
	l = random.randint(0,51)
	password_list += letters[l]

for n in range(0,nb_numbers) :
	n = random.randint(0,10)
	password_list +=numbers[n]

for n in range(0,nb_symbols) :
	s = random.randint(0,9)
	password_list +=symbols[s]

password = ""
for n in range(0,len(password_list)):
	x=random.randint(0,len(password_list))
	password += password_list[x-1]
	if x  != len(password_list):
		password +=""

print("your password is " + password )
 
 # ather way to do it
password = ""
for char in password_list:
    password += char
'''

#random.shuffle(password_list)
'''shuffle the list to make it more random'''
#"".join(password_list)
''' join the list to make it a string'''
# random.choice() to get a random item from a list

'''
#eazy level
password =""
#nb_letters = 4
for char in range( 1, nb_letters + 1):
    # 1 - 4
    password += random.choice(letters)
    
for char in range( 1, nb_numbers + 1):
    password += random.choice(numbers)
    
for char in range( 1, nb_symbols + 1):
    password += random.choice(symbols)

    
print(f"your password is : {password}")
'''
#hard level
password_list = []
for char in range( 1, nb_letters + 1):
    password_list.append(random.choice(letters))
for char in range( 1, nb_numbers + 1):
    password_list.append(random.choice(numbers))
for char in range( 1, nb_symbols + 1):
    password_list.append(random.choice(symbols))
random.shuffle(password_list)
password = ""
for char in password_list:
    password += char
print(f"your password is : {password}")

    
    
    
    
