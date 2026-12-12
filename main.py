import random

class card():
    def __init__(self, number, suit):
        self.number = number
        self.suit = suit
    def get_value(self):
        return self.number

class hand():
    def __init__(self, card_list):
        self.card_list = card_list
    def add_card(self, new_card):
        self.card_list.append(new_card)
    def get_sum(self):
        sum = 0
        for card in self.card_list:
            sum += card.get_value()
        return sum
    def get_cards(self):
        return self.card_list

def dealt_hands():
    player_hand = hand([])
    dealer_hand = hand([])
    for i in range(2):
        hit(player_hand)
        hit(dealer_hand)
    return player_hand, dealer_hand

def hit(hitting_hand):
    index = random.randint(0, len(deck) - 1)
    hitting_hand.add_card(deck[index])
    deck.remove(deck[index])

def stand(current_turn):
    if current_turn == "player":
        turn = "dealer"
    if current_turn == "dealer":
        game_over = True

def find_winner():
    if player_hand > 21:
        return "dealer"
    if dealer_hand > 21:
        return "player"
    if dealer_hand > player_hand:
        return "dealer"
    if player_hand > dealer_hand:
        return "player"
    if player_hand == dealer_hand:
        return "push"
        
suits = ["diamonds", "spades", "clubs", "hearts"]
numbers = [2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 11]

deck = []
for suit in suits:
    for number in numbers:
        deck.append(card(number, suit))

player_hand, dealer_hand = dealt_hands()
turn = "player"
game_over = False

for thing in player_hand.get_cards():
    print(thing.get_value())
print(dealer_hand.get_sum())

def game_engine():
    if dealer_hand.get_sum() > 17:
        game_over = True