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
