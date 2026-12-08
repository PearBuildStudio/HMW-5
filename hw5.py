# Name: Group 5 - Alexandra Romito, Nathaniel Haines, Sandy Horton-Smith
# Section: ZA
# Project: Homework 5 - Animal Shelter inventory
# Description: Inventory system for an animal shelter that includes:
# 1. User can display a list of all available animals, choosing cats, dogs, or all animals
# 2. User can enter a new animal into the dictionary
# 3. User can select an animal to adopt based on the animal's characteristics of species, color, gender, and spayed/neutered status

def display_adoptable(animals, species):
  return

def select_pet(animals):
    species = input("Do you want a cat, a dog, or another animal?")
    species = species.lower()
    count = 0
    for animal in animals:
        if animals[animal]["Species"] == species:
            count += 1
    if count == 0:
        print(f"There are no {species} in the shelter at this time. Please try again later.")
    else:
        print(f"There are {count} {species}s available at this time.")
        gender = input(f"Are you looking for a female or a male {species}? Enter 'all' if you don't have a preference. ")
        gender = gender.lower()
        count = 0
        for animal in animals:
            if animals[animal]["Species"] == species and animals[animal]["Gender"] == gender:
                count += 1
                print(f"ID#: {animal}: Name: {animals[animal]['Name']}, Breed: {animals[animal]['Breed']}, Color: {animals[animal]['Primary color']}, Spayed or neutered? {animals[animal]['Spayed or Neutered']}")
        if count == 0:
            print(f"There are no {gender} {species}s in the shelter at this time. Please try again later.")
        else:
            print(f"There are {count} {gender} {species}s available for adoption.")
            choice = input("Do you want to adopt one of these animals? Enter yes or no: ")
            choice = choice.lower()
            if choice == "no":
                print("OK. Thank you for your interest. Please come back soon.")
            elif choice == "yes":
                pet = input("Enter the ID number for the pet you wish to adopt: ")
                if pet.isdigit():
                    print(f"Congratulations! {animals[int(pet)]['Name']} is your new pet.")
                    del animals[int(pet)]
            else:
                print("Invalid input")
            
def enter_animal(animals):
    #Generates a new unique integer ID
    new_id = max(animals.keys()) + 1 if animals else 1

    #Ask about all the details on the animals
    name = input("Enter the animal's name: ")
    species = input("Enter the species (e. g., cat, dog): ").lower()
    breed = input("Enter the breed: ")
    primary_color = input("Enter the primary color: ").lower()
    secondary_color = input("Enter the secondary color (or 'none'): ").lower()
    gender = input("Enter the gender (male/female): ").lower()
    spayed_neutered = input("Is the animal spayed or neutered? (yes/no): ").lower()

    #Add the new entry to the dictionary 
    animals[new_id] = {
        "Name": name,
        "Species": species,
        "Breed": breed,
        "Primary color": primary_color,
        "Secondary color": secondary_color,
        "Gender": gender,
        "Spayed or Neutered": spayed_neutered
    }

    print(f"{name} has been added to the shelter inventory with ID #{new_id}.")
    

def read_from_file():
    animals = {}
    try: 
        with open("shelter_inventory.txt", "r") as file: 
            for line in file:
                parts = line.strip().split(",")
                if len(parts) == 8:
                    animals_id = int(parts[0])
                    animals[animal_id] = {
                        "Name": parts[1],
                        "Species": parts[2],
                        "Breed": parts[3],
                        "Primary color": parts[4],
                        "Secondary color": parts[5],
                        "Gender": parts[6],
                        "Spayed or Neutered": parts[7]
                    }
    except FileNotFoundError:
        print("No saved inventory file found.")
    return animals 


def save_to_file(animals):
  with open("shelter_inventory.txt", "w") as file:
      for animal_id, info in animals.item():
          line = (
              f"{animal_id},{info['Name']},{info['Species']},"
              f"{info['Breed']},{info['Primary color']},"
              f"{info['Spayed or Neutered']}\n"
          )
          file.write(line)
  print("Inventory sucessfully saved.")

def main():
    choice = 0
    #read_from_file()
    shelter_inventory = {
        1 : {"Name":"Fluffy", "Species": "cat", "Breed": "Persian", "Primary color": "white", "Secondary color": "orange", "Gender": "female", "Spayed or Neutered": "yes"},
        2 : {"Name":"Bucky", "Species": "dog", "Breed": "mixed", "Primary color": "brown", "Secondary color": "black", "Gender": "male", "Spayed or Neutered": "yes"},
        3 : {"Name":"Snoopy", "Species": "dog", "Breed": "beagle", "Primary color": "white", "Secondary color": "black", "Gender": "male", "Spayed or Neutered": "yes"},    
        4 : {"Name":"Juno", "Species": "cat", "Breed": "DSH", "Primary color": "black", "Secondary color": "none", "Gender": "male", "Spayed or Neutered": "yes"},
        5 : {"Name":"Milo", "Species": "cat", "Breed": "DSH", "Primary color": "orange", "Secondary color": "tabby", "Gender": "male", "Spayed or Neutered": "yes"},
        6 : {"Name":"Patches", "Species": "dog", "Breed": "mixed", "Primary color": "white", "Secondary color": "brown", "Gender": "female", "Spayed or Neutered": "yes"}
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
