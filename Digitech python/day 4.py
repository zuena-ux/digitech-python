#login validation
# This program checks on the user input and validate
print("enter password to login")
print()

username =input("Enter your username")
password =input("Enter your password")

if username =="zuena" and password =="zuubabe0":
 print("access granted")

elif username != "zuena" and password == "zuubabe0":
 print("check your password and username")

else:
 print("login successfully")

