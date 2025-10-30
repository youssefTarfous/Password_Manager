import hashlib
import getpass

password_manager = {}

def create_account():
    username = input("Enter Your username : \n").strip()
    if username in password_manager.keys():
        print("Username already exists")
        return
    password = getpass.getpass("Enter Your Password : \n").strip()
    if len(password) < 6:
        print("The password must be more than 6 characters")
        return
    hashed_password = hashlib.sha256(password.encode()).hexdigest()
    password_manager[username] = hashed_password
    print("ACCOUNT Created successfully")
    
def login():
    username = input("Enter Your username : \n").strip()
    if username not in password_manager.keys():
        choice = input("Username is not  existed, do you want to register? y/n")
        if choice.lower() == "y".lower():
            create_account()
        return
    password = getpass.getpass("Enter Your Password : \n").strip()
    hashed_password = hashlib.sha256(password.encode()).hexdigest()
    if hashed_password == password_manager[username]:
        print("Login Succesfully")
    else:
        print("Invalid username or password")

def init():
    options = [
        "create Account".title(),
        "sign in".title()
        ]
    print("=" * 40)
    print("Welcome to the Password Manager".title().center(40))
    print("=" * 40)
    for count,option in enumerate(options):
        print(f"\t{count + 1}. {option}".expandtabs(4))
    
    
def main():
    try:
        while True:
            init()
            choice = input("choose a number (0 to exit): \n")
            if choice == "1":
                pass
            elif choice == "2":
                pass
            elif choice == "0":
                print("The App is closed, Bye")
                break
            else:   
                print("invalid Choice")
                continue
    except Exception as e:
        print(f"Exception: {e}")
    except KeyboardInterrupt:
        print(f"The App is closed, Bye due to interuption")
    


if __name__ == "__main__":
    main()