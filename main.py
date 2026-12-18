from rich import print
from tomlkit.toml_file import TOMLFile

def main():

    cards: list[str] = []
    
    with open("jace_decklist.txt", "r") as file:
        for line in file:

            if line[0].isalnum() is False:
                print(f"Skipping line: {line}")
                continue
            
            # The first character in the line should be the quantity,
            # followed by the card's name.
            split_line = line.strip().split(" ", 1)
            card_quantity = int(split_line[0])

            for i in range(0, card_quantity):
                cards.append(split_line[1])
                print(f"+ Added {split_line[1]} to deck.")

    print(f"====================")
    print(f"Cards have been loaded. Total in deck: {len(cards)}")

    # Loading tag file
    card_tags = None

    tag_file = TOMLFile("test_card_tags.toml")
    document = tag_file.read()
    tags = document["tags"]

    land_counter = 0

    for tag in tags:
        #print(f"Card: {tag}, Tags: {tags[tag]}")

        if len(tags[tag]) == 0:
            print(f"[bold red]!!! {tag} has no tags !!![/bold red]")

        if "land" in tags[tag]:
            land_counter += 1

    print(f"====================")
    print(f"Land Count: {land_counter}")
        

main()

# TODO: Add support for tagging untagged cards.
# TODO: Add support for generating a new tag file if one doesn't exist.
# TODO: Add logic that will remove the commander from the loaded deck.
# TODO: Do a refactoring pass that will put things into functions.
# TODO: Clean up variable names for card tagging. Right now tag is the name of the card.