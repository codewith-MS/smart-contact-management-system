import streamlit as st
import json
import os

#------Title of page------
st.set_page_config(page_title ="Contact Management System", layout="centered")
st.title("Smart Contact Management System")

# file path stepup

Base_Dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(Base_Dir, "contact.json")

#------load the contact--------
def load_contact():
    if os.path.exists(file_path):
        with open(file_path, "r") as f:
            return json.load(f)["contacts"]
    return []

#save contacts
def save_contacts(people):
    with open(file_path, "w")as f:
        json.dump({"contacts": people}, f, indent=4)

# Initialize
people = load_contact()

menu = st.sidebar.selectbox(
    "Choose an options",
    ["Add Contact", "Delete Contact", "Search Contact"]

)

#-------Add Contact------

if menu == "Add Contact":
    st.subheader("Add a new contact")

    name = st.text_input("Name")
    age  = st.number_input("Age" , min_value = 1 , step =1)
    email = st.text_input("Email")

    if st.button("Add Contact"):
        if name and email:
            people.append ({"name": name, "age": age, "email": email})
            save_contacts(people)
            st.success("Contact added successfully.!")
        else:
            st.error("Please fill all fields.")

#-------Delete Contact------
elif menu == "Delete Contact":
    st.subheader("Delete Contact")

    if people:
        contact_names = [person["name"] for person in people]
        selected_contact = st.selectbox("Select a contact to delete", contact_names)

        if st.button("Delete"):
            people  = [p for p in people if p["name"] != selected_contact]
            save_contacts(people)
            st.success("Contact deleted successfully.!")
    else:
        st.warning("No contacts available to delete.")

#-------Search Contact------
elif menu == "Search Contact":
    st.subheader("Search Contact")

    search_name = st.text_input("Search for a name")

    if search_name:
        results =[
            person for person in people
            if search_name.lower() in person["name"].lower()
        ]

        if results:
            for person in results:
                st.write(f"Name: {person['name']}, Age: {person['age']}, Email: {person['email']}")

        else:
            st.error("No contact Found")

        

