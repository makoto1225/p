class carddaiya:
    def __init__(self,card):
        self.card = card
 
trumpdaiya = carddaiya("♦︎1,♦︎2,♦︎3,♦︎4,♦︎5,♦︎6,♦︎7,♦︎8,♦︎9,♦︎10,♦︎11,♦︎12,♦︎13")

class cardhato:
    def __init__(self,card):
        self.card = card

trumphato = cardhato("❤︎1,❤︎2,❤︎3,❤︎4,❤︎5,❤︎6,❤︎7,❤︎8,❤︎9,❤︎10,❤︎11,❤︎12,❤︎13")

class cardsupedo:
    def __init__(self,card):
        self.card = card

trumpsupedo = cardsupedo("♠︎1,♠︎2,♠︎3,♠︎4,♠︎5,♠︎6,♠︎7,♠︎8,♠︎9,♠︎10,♠︎11,♠︎12,♠︎13")

class cardkuroba:
    def __init__(self,card):
        self.card = card

trumpkuroba = cardkuroba("♣︎1,♣︎2,♣︎3,♣︎4,♣︎5,♣︎6,♣︎7,♣︎8,♣︎9,♣︎10,♣︎11,♣︎12,♣︎13")

print(f"ダイヤ{trumpdaiya.card}\nハート{trumphato.card}\nスペード{trumpsupedo.card}\nクローバー{trumpkuroba.card}")