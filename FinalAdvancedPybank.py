#Functions to open and add to the saved file
def read_balance_from_file(file_name):
    accounts = {}
    balance_file = open(file_name, "r")
    lines = balance_file.readlines()
    for line in lines:
        account = line.split(",")
        accounts[account[0]] = [account[1], account[2], float(account[3].replace("\n",""))]
    return accounts


def write_balance_into_file(file_name, balance_dictionary):
    balance_file = open(file_name, "w")
    for user_id, data in balance_dictionary.items():
        balance_file.write("{},{},{},{}\n".format(user_id,data[0],data[1], data[2]))
    balance_file.close()

    
#A method to update balance on deposit
def deposit(bal, dep, user_id):
    curr_bal = bal[user_id][2]
    new_bal = curr_bal + dep + dep*0.02
    bal[user_id][2] = new_bal
   

#A method to update balance on withdrawal
def withdrawal(bal, withd, user_id):
    curr_bal = bal[user_id][2]
    new_bal = curr_bal - withd
    
    #Conditional Check for Overdraft
    if new_bal < 0:
        print("Insufficient funds.")
        return
    
    bal[user_id][2] = new_bal



def get_choice():
    choice = int(input("Type 1 to deposit, 2 for withdrawal, or 9 to quit: "))          
    return choice
    
    

# A method to display balance
def display(user_id, balance):
    curr_bal = balance[user_id][2]
    print("User id: {}, balance: {}".format(user_id,curr_bal))

def main_menu(user_id, balance_dictionary):
    
    while True:
        choice = get_choice()
        if choice == 1:
            #deposit
            depos = int(input("Enter deposit: "))
            balance = deposit(balance_dictionary, depos, user_id)
            display(user_id, balance_dictionary)
        elif choice == 2:
            #withdrawal
            withdra = int(input("Enter withdrawal: "))
            balance = withdrawal(balance_dictionary, withdra, user_id)
            display(user_id, balance_dictionary)
        elif choice == 9:
            print("Quitting")
            break
        else:
          print ("Invalid choice")
          
    write_balance_into_file("FinalProject.txt", balance_dictionary)
               

def exists(user_id, balance_dictionary):
    for key in balance_dictionary.keys():
        if key == user_id:
           return True
    return False

def login(balance_dictionary):
    user_id = input("Enter User ID: ")
    while not exists(user_id, balance_dictionary):
        print("ERROR: User id {} does not exist!!".format(user_id))
        user_id = input("Enter User ID: ")
    inPassword = input("Enter Password: ")
    account_info = balance_dictionary[user_id]
    password = account_info[1]
    if inPassword == password:
        main_menu(user_id, balance_dictionary)
    else:
        print("ERROR: Incorrect password for user: {}".format(user_id))
    

def create_account(balance_dictionary):
    user_id = input("Please enter a new User ID: ")
    while exists(user_id, balance_dictionary):
        print("ERROR: user {} already exists!!".format(user_id))
        user_id = input("Please enter a new User ID: ")
       
    user_name = input("Please enter your Name: ")
    password = input("Please enter a new Password: ")
    balance_dictionary[user_id] = [user_name,password,0.0]
    main_menu(user_id, balance_dictionary)
    
#Main program

balance_dictionary = read_balance_from_file("FinalProject.txt")

print("Welcome to Pybank!")
print("Press 1 to LOG IN...")
option = int(input("Press 2 to CREATE NEW ACCOUNT..."))

#Checking 
if option == 1 :
    login(balance_dictionary)
    
elif option == 2:
    create_account(balance_dictionary)

else:
    print("Error. Choose 1 or 2.")

   


