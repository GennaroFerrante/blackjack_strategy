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
        self.sum = 0
        for one_card in card_list:
            self.sum += one_card.get_value()
    def update_sum(self):
        self.sum = 0
        aces = 0
        for one_card in self.card_list:
            self.sum += one_card.get_value()
            if one_card.get_value() == 11:
                aces += 1
        while self.sum > 21 and aces > 0:
            self.sum -= 10
            aces -= 1
    def add_card(self, new_card):
        self.card_list.append(new_card)
        self.update_sum()
    def get_cards(self):
        list_of_cards = []
        for one_card in self.card_list:
            list_of_cards.append(str(one_card.number) + " " + one_card.suit)
        return list_of_cards
    def remove_card(self):
        self.card_list.pop()
        self.update_sum()

def dealt_hands():
    player_hand = hand([])
    dealer_hand = hand([])
    hit(player_hand, 0)
    hit(player_hand, 0)
    hit(dealer_hand, 0)
    return player_hand, dealer_hand

def hit(hitting_hand, index):
    new_card = deck[index]
    hitting_hand.add_card(new_card)
    deck.remove(new_card)
    return new_card

def stand(current_turn):
    if current_turn == "player":
        turn = "dealer"

def find_winner(player_sum, dealer_sum):
    if player_sum > 21:
        return "dealer"
    if dealer_sum > 21:
        return "player"
    if dealer_sum > player_sum:
        return "dealer"
    if player_sum > dealer_sum:
        return "player"
    if player_sum == dealer_sum:
        return "push"
        
suits = ["diamonds", "spades", "clubs", "hearts"]
numbers = [2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 11]

deck = []
win_logs = []
for suit in suits:
    for number in numbers:
        deck.append(card(number, suit))

player_hand, dealer_hand = hand([deck[0], deck[1]]), hand([deck[2]])
for i in range(3):
    deck.remove(deck[0])
starting_len = len(deck)

print(player_hand.get_cards(), dealer_hand.get_cards())

def check(hits):
    player, dealer, pushes = 0, 0, 0
    for i in range(len(deck)):
        current_card = deck[0]
        dealer_hand.add_card(current_card)
        deck.remove(current_card)
        if dealer_hand.sum < 17:
            something = check(hits + 1)
            win_logs.append(something)
        else:
            winner = find_winner(player_hand.sum, dealer_hand.sum)
            if winner == "player":
                player += 1
            elif winner == "dealer":
                dealer += 1
            else:
                pushes += 1
        dealer_hand.remove_card()
        deck.append(current_card)
    win_prob = 1
    for i in range(hits + 1):
        win_prob = win_prob * (1 / (starting_len-i))
    return player, dealer, pushes, win_prob

win_logs.append(check(0))
player_probability = 0
dealer_probablity = 0
push_probability = 0
for i in win_logs:
    probability = i[3]
    player_probability += (i[0] * probability)
    dealer_probablity += (i[1] * probability)
    push_probability += (i[2] * probability)

print(player_probability, dealer_probablity, push_probability)