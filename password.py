import random
import string 

# Define length of the password 
length = 7

# Define charactors to use in password
lowwer_case = string.ascii_lowercase
uppper_case = string.ascii_uppercase
numbers = string.digits

# Combine all charactors 
all_charactors = lowwer_case + uppper_case + numbers 

# shuffle all the charactors 
random.shuffle(list(all_charactors))

# Select random charactors
password = ''
for i in range(length):
    password += random.choice(all_charactors)

# Shuffle againfor extra randomness
password_list = list(password)
random.shuffle(password_list)

# Converting list back to string 
final_password = ''.join(password_list)

# Display password
print("Generated Password: ", final_password)
