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

main()