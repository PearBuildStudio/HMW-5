# Name: Group 5 - Alexandra Romito, Nathaniel Haines, Sandy Horton-Smith
# Section: ZA
# Project: Homework 5 - Animal Shelter inventory
# Description: Inventory system for an animal shelter that includes:
# 1. User can display a list of all available animals, choosing cats, dogs, or all animals
# 2. User can enter a new animal into the dictionary
# 3. User can select an animal to adopt based on the animal's characteristics of species, color, gender, and spayed/neutered status

def display_adoptable(animals, species):

def select_pet(animals):

def enter_animal(animals):

def read_from_file():

def save_to_file(animals):

def main():
    choice = 0

    shelter_inventory = {
        1 : {"Name":"Fluffy", "Species": "cat", "Breed": "Persian", "Primary color": "white", "Secondary color": "orange", "Gender": "female", "Spayed or Neutered": "yes", "Adopted": "no"},
        2 : {"Name":"Bucky", "Species": "dog", "Breed": "mixed", "Primary color": "brown", "Secondary color": "black", "Gender": "male", "Spayed or Neutered": "yes", "Adopted": "no"},
        3 : {"Name":"Snoopy", "Species": "dog", "Breed": "beagle", "Primary color": "white", "Secondary color": "black", "Gender": "male", "Spayed or Neutered": "yes", "Adopted": "no"},    
        4 : {"Name":"Juno", "Species": "cat", "Breed": "DSH", "Primary color": "black", "Secondary color": "none", "Gender": "male", "Spayed or Neutered": "yes", "Adopted": "no"},
        5 : {"Name":"Milo", "Species": "cat", "DSH": "Persian", "Primary color": "orange", "Secondary color": "tabby", "Gender": "male", "Spayed or Neutered": "yes", "Adopted": "no"},
        6 : {"Name":"Patches", "Species": "dog", "Breed": "mixed", "Primary color": "white", "Secondary color": "brown", "Gender": "female", "Spayed or Neutered": "yes", "Adopted": "no"}
    }
    
    while choice != 4:
        print("Welcome to the Furry Friends Animal Shelter!")
        print("1. Display adoptable pets")
        print("2. Select a pet for adoption")
        print("3. Enter a new animal into the shelter")
        print("4. Exit")
        choice = input("Select a choice from the menu: ")
        
        if choice == "1":
            species = input("What pets do you want to see? Enter cat, dog, or all: ")
            species == species.lower()
            if species == "cat" or species == "dog" or species == "all":
                display_adoptable(shelter_inventory, species)
            else:
                print("Invalid entry. Try again.")
                choice = 0
        elif choice == "2":
            select_pet(shelter_inventory)
        elif choice == "3":
            enter_animal(shelter_inventory)
        elif choice == "4":
            save_to_file(shelter_inventory)
        else:
            print("Invalid entry. Try again.")
            choice == 0
            

main()
