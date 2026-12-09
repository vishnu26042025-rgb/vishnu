pin = "2707"
attempts =0

while attempts < 3:
    guess = input("Enter PIN: ")
    
    if guess == pin:
        print("Welcome!")
        break
    else:
        print("Wrong PIN.")
        attempts = attempts + 1

if attempts == 3:
    print("Account Locked!")
