from enum import Enum
import random

class Color(Enum):
    SPADE, HEART, CLUB, DIAMOND = range(4)

class card:
    def __init__(self,color,number):
        self.color = color
        self.number = number
    def __str__(self):
        colors = '♠♥♣♦'
        numbers = ['', 'A', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K']
        return f'{colors[self.color.value]}{numbers[self.number]}'

c1 = card(Color.SPADE,1)
print(c1)

class Poker:
    def __init__(self):
        self.cards = [card(i,j) for i in Color for j in range(1,14)]
        self.current = 0
    def shuffling(self):
        self.current = 0
        random.shuffle(self.cards)

    def dealer(self):
        card = self.cards[self.current]
        self.current += 1
        return card

    @property
    def has_card(self):
        return self.current < len(self.cards)
    

class Player:
    def __init__(self):
        self.cards = []

    def draw(self,card):
        self.cards.append(card)

    def stord(self):
        self.cards.sort(key= lambda card : (card.color.value , card.number))


P1 = Player()
P2 = Player()
P3 = Player()
P4 = Player()

poker = Poker()
poker.shuffling()

while poker.has_card:
    for player in [P1 , P2 , P3 , P4]:
        card = poker.dealer()
        player.draw(card)
i = 0
for player in [P1 , P2 , P3 , P4]:
    i += 1
    player.stord()
    card_test = ' '.join(map(str , player.cards))
    print(f'玩家{i}的手牌是：{card_test}')



        

