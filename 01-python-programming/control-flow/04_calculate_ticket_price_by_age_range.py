print("Enter Your Age :")
iAge = int(input())

if(iAge in range(0, 11)):
    print("Ticket Price : FREE")
elif(iAge in range(11, 41)):
    print("Ticket Price : 1000 Ruppes")
elif(iAge >= 41 and iAge <= 65):
    print("Ticket Price : 700 Ruppes")
else:
    print("Ticket Price : 500 Ruppes")