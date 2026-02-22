import json

people = [] 

def get_people():
    name = input("Enter your name: ")
    age = int(input("Enter your age: "))
    email = input("Enter your email: ")

    person ={ "name": name , "age": age, "email":email}
    return person

def display_Contact(people):
      for i, person in enumerate(people):
        print(f"{i+1}. {person['name']} - {person['age']} - {person['email']}")


def delete_Contact(people):
    display_Contact(people)

    while True:
        print()
        number = input("Enter the number of the contact you want to delete: ")
        
        try :
            number = int(number)
            if number <= 0 or number > len(people):
                print("Invalid input. Please enter a number.")
            else :
                break
        except:
            print("Invalid input")
        
    people.pop(number -1)  
    print("Contact deleted successfully.!")

def search_Contact(people):
    search_name = input("Search for a name:")
    result =[]

    for person in people:
        name = person["name"]
        if search_name in name.lower():
            result.append(person)

    display_Contact(result)



print("Welcome to the Contact Management System.!")
print()

with open("C:\\Users\\mansi\\Desktop\\practice\\project-3\\app\\contact.json", "r") as f:
    people = json.load(f)["contacts"]

while True:
    print()
    print("Contact list size", len(people))
    command =  input("You can ADD , Delete or Search  and Q for a contact. !:").lower()
    if command == "add":
        person = get_people()
        people.append(person)
        print("Contact added successfully.!")
    elif command == "delete":
        delete_Contact(people)
    elif command == "search":
        search_Contact(people)
    elif command == "q":
        print("Exiting the Contact Management System. Goodbye!")
        break
    
    else:
        print("Invalid command. Please try again.!")

    with open("C:\\Users\\mansi\\Desktop\\practice\\project-3\\app\\contact.json", "w") as f:
        json.dump({"contacts": people}, f, indent=4) 


        


