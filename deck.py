import random

class Deck:
    def __init__(self, commander: str, deck_list: list[str]):
        print("Deck created!")
        self.commander = commander
        self.deck_list = deck_list

    def get_starting_hand(self) -> list[str]:
        starting_hand: list[str] = []

        for i in range(0, 7):
            starting_hand.append(self.deck_list[i])
            # print(f"Adding {self.deck_list[i]} to starting hand.")

        return starting_hand

    def shuffle(self):
        random.shuffle(self.deck_list)