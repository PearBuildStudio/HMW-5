# Name: Group 5 - Alexandra Romito, Nathaniel Haines, Sandy Horton-Smith
# Section: ZA
# Project: Homework 5 - Animal Shelter inventory
# Description: Inventory system for an animal shelter that includes:
# 1. User can display a list of all available animals, choosing cats, dogs, or all animals
# 2. User can enter a new animal into the dictionary
# 3. User can select an animal to adopt based on the animal's characteristics of species, color, gender, and spayed/neutered status

def display_adoptable(animals, species):
    # Normalize the species input so capitalization or extra spaces don't break it
    species = species.strip().lower()

    # Check if the shelter dictionary is completely empty
    if not animals:
        print("\nThe shelter inventory is currently empty.")
        return

    # Collect all animals that match the requested species
    matching_animals = []
    for animal_id, info in animals.items():
        if species == "all" or info["Species"].lower() == species:
            matching_animals.append((animal_id, info))

    # Handle the case where no animals match the filter
    if not matching_animals:
        print(f"\nThere are currently no {species}s available for adoption.")
        return

    # Print the table title and column headers
    title = "ALL ADOPTABLE PETS" if species == "all" else f"ADOPTABLE {species.upper()}S"
    print("\n" + "=" * 95)
    print(f"{title:^95}")
    print("=" * 95)
    print(
        f"{'ID':<5} {'Name':<12} {'Species':<10} {'Breed':<15} "
        f"{'Colors':<20} {'Gender':<10} {'Spayed/Neutered':<15}"
    )
    print("-" * 95)

    # Track summary statistics while printing each pet
    male_count = 0
    female_count = 0
    fixed_count = 0

    for animal_id, info in matching_animals:
        # Format colors cleanly (omit secondary color if it is 'none')
        primary = info["Primary color"].capitalize()
        secondary = info["Secondary color"].lower()
        if secondary == "none" or secondary == "":
            colors = primary
        else:
            colors = f"{primary} / {secondary.capitalize()}"

        # Update summary counters
        gender = info["Gender"].lower()
        if gender == "male":
            male_count += 1
        elif gender == "female":
            female_count += 1

        if info["Spayed or Neutered"].lower() == "yes":
            fixed_count += 1

        # Print the formatted row
        print(
            f"{animal_id:<5} {info['Name']:<12} {info['Species'].capitalize():<10} "
            f"{info['Breed']:<15} {colors:<20} {info['Gender'].capitalize():<10} "
            f"{info['Spayed or Neutered'].capitalize():<15}"
        )

    # Print the summary footer
    total = len(matching_animals)
    print("-" * 95)
    print(
        f"Total shown: {total} | Males: {male_count} | "
        f"Females: {female_count} | Spayed/Neutered: {fixed_count}/{total}"
    )
    print("=" * 95 + "\n")


def select_pet(animals):
    species = input("Do you want a cat, a dog, or another animal? ").lower()
    count = sum(1 for info in animals.values() if info["Species"].lower() == species)

    if count == 0:
        print(f"There are no {species}s in the shelter at this time. Please try again later.")
        return

    print(f"There are {count} {species}(s) available at this time.")
    gender = input(
        f"Are you looking for a female or a male {species}? Enter 'all' if you don't have a preference: "
    ).lower()

    matching_ids = []
    for animal_id, info in animals.items():
        if info["Species"].lower() == species and (gender == "all" or info["Gender"].lower() == gender):
            matching_ids.append(animal_id)
            print(
                f"ID#: {animal_id}: Name: {info['Name']}, Breed: {info['Breed']}, "
                f"Color: {info['Primary color']}, Gender: {info['Gender']}, "
                f"Spayed or neutered? {info['Spayed or Neutered']}"
            )

    if not matching_ids:
        print(f"There are no {gender} {species}s in the shelter at this time. Please try again later.")
        return

    print(f"There are {len(matching_ids)} matching {species}(s) available for adoption.")
    choice = input("Do you want to adopt one of these animals? Enter yes or no: ").lower()

    if choice == "no":
        print("OK. Thank you for your interest. Please come back soon.")
    elif choice == "yes":
        pet = input("Enter the ID number for the pet you wish to adopt: ")
        if pet.isdigit() and int(pet) in matching_ids:
            pet_id = int(pet)
            print(f"Congratulations! {animals[pet_id]['Name']} is your new pet.")
            del animals[pet_id]
        else:
            print("Invalid pet ID. Please choose an ID from the list above.")
    else:
        print("Invalid input.")


def enter_animal(animals):
    # Generates a new unique integer ID
    new_id = max(animals.keys()) + 1 if animals else 1

    # Ask about all the details on the animal
    name = input("Enter the animal's name: ")
    species = input("Enter the species (e.g., cat, dog): ").lower()
    breed = input("Enter the breed: ")
    primary_color = input("Enter the primary color: ").lower()
    secondary_color = input("Enter the secondary color (or 'none'): ").lower()
    gender = input("Enter the gender (male/female): ").lower()
    spayed_neutered = input("Is the animal spayed or neutered? (yes/no): ").lower()

    # Add the new entry to the dictionary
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
                    animal_id = int(parts[0])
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
        print("No saved inventory file found. Loading default inventory.")
    return animals


def save_to_file(animals):
    with open("shelter_inventory.txt", "w") as file:
        for animal_id, info in animals.items():
            line = (
                f"{animal_id},{info['Name']},{info['Species']},"
                f"{info['Breed']},{info['Primary color']},{info['Secondary color']},"
                f"{info['Gender']},{info['Spayed or Neutered']}\n"
            )
            file.write(line)
    print("Inventory successfully saved.")


def main():
    shelter_inventory = read_from_file()

    # Load default animals if no saved file existed or file was empty
    if not shelter_inventory:
        shelter_inventory = {
            1: {"Name": "Fluffy", "Species": "cat", "Breed": "Persian", "Primary color": "white", "Secondary color": "orange", "Gender": "female", "Spayed or Neutered": "yes"},
            2: {"Name": "Bucky", "Species": "dog", "Breed": "mixed", "Primary color": "brown", "Secondary color": "black", "Gender": "male", "Spayed or Neutered": "yes"},
            3: {"Name": "Snoopy", "Species": "dog", "Breed": "beagle", "Primary color": "white", "Secondary color": "black", "Gender": "male", "Spayed or Neutered": "yes"},
            4: {"Name": "Juno", "Species": "cat", "Breed": "DSH", "Primary color": "black", "Secondary color": "none", "Gender": "male", "Spayed or Neutered": "yes"},
            5: {"Name": "Milo", "Species": "cat", "Breed": "DSH", "Primary color": "orange", "Secondary color": "tabby", "Gender": "male", "Spayed or Neutered": "yes"},
            6: {"Name": "Patches", "Species": "dog", "Breed": "mixed", "Primary color": "white", "Secondary color": "brown", "Gender": "female", "Spayed or Neutered": "yes"}
        }

    choice = ""
    while choice != "4":
        print("\nWelcome to the Furry Friends Animal Shelter!")
        print("1. Display adoptable pets")
        print("2. Select a pet for adoption")
        print("3. Enter a new animal into the shelter")
        print("4. Exit")
        choice = input("Select a choice from the menu: ")

        if choice == "1":
            species = input("What pets do you want to see? Enter cat, dog, or all: ").lower()
            if species in ("cat", "dog", "all"):
                display_adoptable(shelter_inventory, species)
            else:
                print("Invalid entry. Try again.")
        elif choice == "2":
            select_pet(shelter_inventory)
        elif choice == "3":
            enter_animal(shelter_inventory)
        elif choice == "4":
            save_to_file(shelter_inventory)
            print("Goodbye!")
        else:
            print("Invalid entry. Try again.")


if __name__ == "__main__":
    main()
