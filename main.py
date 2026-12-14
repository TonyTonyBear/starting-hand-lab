import tomllib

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
    with open("test_card_tags.toml", "rb") as file:
        card_tags_file = tomllib.load(file)
        card_tags = card_tags_file["tags"]

    land_counter: int = 0

    for tag in card_tags:
        print(f"Card Name: {tag} Tags:{card_tags[tag]}")

        if "land" in card_tags[tag]:
            land_counter += 1
        #print(f"Card {tag.key} tagged with {tag.value}")

    print(f"====================")
    print(f"Land Count: {land_counter}")
        

main()

# TODO: Add support for tagging untagged cards.
# TODO: Add support for generating a new tag file if one doesn't exist.
# TODO: Add logic that will remove the commander from the loaded deck.
# TODO: Do a refactoring pass that will put things into functions.