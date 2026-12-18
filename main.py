from rich import print
from tomlkit.toml_file import TOMLFile
from tomlkit import dumps, parse, table
from deck import Deck
import sys

def evaluate_hand(starting_hand: list[str], land_count: int, tagged_cards) -> bool:
    policies = TOMLFile("policies.toml").read()

    land_count_policy = policies["land_count"]

    if len(land_count_policy) > 0:
        # print("Found land count rules!")
        min_lands = land_count_policy["min_lands"]
        max_lands = land_count_policy["max_lands"]

        # TODO: Go through the starting hand and find the tags for the cards.
        # After that, check which ones have a land tag.

        counter = 0

        for card in starting_hand:
            if card in tagged_cards:
                if "land" in tagged_cards[card]:
                    # print(f"{card} has the tag 'land'!")
                    counter += 1

        if not min_lands <= counter <= max_lands:
            return False

    return True
        



def main():

    cards: list[str] = []
    commander: str = None
    isCommander: bool = False
    
    with open("jace_decklist.txt", "r") as file:
        for line in file:
            if line[0] == "[" and line[1] == "C":
                isCommander = True
                continue

            if line[0].isalnum() is False:
                print(f"Skipping line: {line}")
                continue
            
            # The first character in the line should be the quantity,
            # followed by the card's name.
            split_line = line.strip().split(" ", 1)
            card_quantity = int(split_line[0])

            for i in range(0, card_quantity):
                if isCommander:
                    commander = split_line[1]
                    isCommander = False
                    # print(f"Added {split_line[1]} as the commander.")
                else:
                    cards.append(split_line[1])
                    # print(f"+ Added {split_line[1]} to deck.")



    print(f"====================")
    print(f"Cards have been loaded. Total in deck: {len(cards)}")

    # Loading tag file
    card_tags = None

    tag_file = TOMLFile("test_card_tags.toml")
    document = tag_file.read()
    tagged_cards = document["tags"]

    policies = TOMLFile("policies.toml").read

    land_counter = 0

    for tagged_card in tagged_cards:
        if len(tagged_cards[tagged_card]) == 0:
            print(f"[bold red]!!! {tagged_card} has no tags !!![/bold red]")
            new_tags = input("What tags should this card have? Separate the tags with commas.")
            tagged_cards[tagged_card] = [new_tags]


        if "land" in tagged_cards[tagged_card]:
            land_counter += 1

    print(f"====================")
    print(f"Land Count: {land_counter}")

    # for i in tagged_cards:
    #     print(f"Card: {i} Tags: {tagged_cards[i]}") 

    document["tags"] = tagged_cards
    tag_file.write(document)     

    test_deck: Deck = Deck(commander, cards)

    test_max: int = 100 # Default

    if len(sys.argv) > 0:
        test_max = int(sys.argv[1])

    successes: int = 0

    for i in range(0, test_max):
        test_deck.shuffle()
        if evaluate_hand(test_deck.get_starting_hand(), land_counter, tagged_cards):
            successes += 1 

    success_percentage = (float(successes) / float(test_max)) * 100

    print(f"Over {test_max} starting hands, {success_percentage}% were good.")

main()

# MAIN TODO READ THIS FIRST: I'm getting bogged down by the IO edge cases. I need to get the actual hand evaluation working first.
# That is the most important thing here, and will motivate me the most when I'm working on it.

# TODO: Finish tagging the card tags file.
# TODO: Set up multiple rules.
# TODO: Add support for comma-separated tags that are inputted.
# TODO: Add support for generating a new tag file if one doesn't exist.
# TODO: Do a refactoring pass that will put things into functions.
# TODO: Clean up variable names for card tagging. Right now tag is the name of the card.