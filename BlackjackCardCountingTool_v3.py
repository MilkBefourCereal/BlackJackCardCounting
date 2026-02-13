import random
import pygame
import sys
# %%


# Pygame variables (for colors, texts, etc...)
pygame.init()
print('Hi, Welcome to Blackjack. Please use the link https://www.venetianlasvegas.com/resort/casino/table-games/how-to-play-blackjack.html#:~:text=Players%20receive%20all%20cards%20face,and%2010s%20count%20as%2010 '
'& https://www.blackjackapprenticeship.com/blackjack-strategy-charts/to learn how to play blackjack.')
screen = pygame.display.set_mode((720, 720))
color = (255, 255, 255)
color_light = (170, 170, 170)
color_dark = (100, 100, 100)
width = screen.get_width()
height = screen.get_height()
smallfont = pygame.font.SysFont('Corbel', 35)
smallerFont = pygame.font.SysFont('Corbel', 28)
hitText = smallerFont.render('Hit', True, color)
standText = smallerFont.render('Stand', True, color)
quitText = smallfont.render('Quit', True, color)
playText = smallfont.render('Play', True, color)
continueText = smallfont.render('Continue', True, color)
# %%


# Constant depending on game type
numofDecks = 1
# %%


# Creates and shuffles the deck
def createDeck():
    suits = ["hearts", "diamonds", "clubs", "spades"]
    ranks = {
        "2": 2,
        "3": 3,
        "4": 4,
        "5": 5,
        "6": 6,
        "7": 7,
        "8": 8,
        "9": 9,
        "10": 10,
        "jack": 10,
        "queen": 10,
        "king": 10,
        "ace": 11
    }
    deck = []
    # Creates a list of dictionaries of all the cards (for the set number of decks), with their properites (name, png filename, value...)
    for _ in range(numofDecks):
        for suit in suits:
            for rank, value in ranks.items():
                cardName = f"{rank} of {suit}"
                imageName = f"{rank}_of_{suit}.png"
                isAce = value == 11
                deck.append({
                    "name": cardName,
                    "image": imageName,
                    "value": value,
                    "isAce": isAce,
                    "rank": rank,
                    "suit": suit
                })

# Randomizes all elements within the list
    random.shuffle(deck)
    return deck
# %%


# Calculates hand value
def total(hand):
    value = sum(card['value'] for card in hand)
    aces = sum(1 for card in hand if card['value'] == 11)
    while value > 21 and aces:
        value -= 10
        aces -= 1
    return value
# %%


# Determines payout amount (checks for blackjack)
def payout(betAmount, playerHand, playerValue):
    payout = 0
    if len(playerHand) == 2 and playerValue == 21:
        payout = betAmount * 2.5
        print("YOU HAVE BLACKJACK!!!!")
        return payout
    else:
        payout = betAmount * 2
        return payout
# %%


# Displays cards ont screen for each hand
def displayCards(hand, y_pos, draw_new_only=False):
    card_width = 90
    card_height = 150
    overlap = 50
    total_width = card_width + (len(hand) - 1) * overlap
    start_x = (screen.get_width() - total_width) // 2
    start_index = len(hand) - 1 if draw_new_only else 0
    for index in range(start_index, len(hand)):
        card = hand[index]
        image_path = f"deck/{card['image']}"
        try:
            card_image = pygame.image.load(image_path).convert_alpha()
            card_image = pygame.transform.scale(card_image, (card_width, card_height))
            x = start_x + index * overlap
            screen.blit(card_image, (x, y_pos))
        except pygame.error as e:
            print(f"Error loading image {image_path}: {e}")
    pygame.display.update()
# %%


# Displays the value(s) of each hand (player & dealer)
def displayValue(hand, center_x, y, playersTurn):
    valueMax = 0
    valueMin = 0
    numofAces = 0
    for card in hand:
        if card['isAce']:
            valueMax += card['value']
            valueMin += 1
            numofAces += 1
        else:
            valueMax += card['value']
            valueMin += card['value']

    # Check for certian cases (soft hands, etc...)
    if numofAces > 0 and valueMax > 16 and valueMax < 21 and playersTurn is not True:
        text = f"Value: {valueMax}"
    elif numofAces > 1:
        text = f"Value: {valueMin}/{valueMax - 10 * (numofAces - 1)}"
    elif numofAces > 0 and valueMax < 21:
        text = f"Value: {valueMin}/{valueMax}"
    elif numofAces > 0 and valueMax > 21:
        text = f"Value: {valueMin}"
    else:
        text = f"Value: {valueMax}"
    
    # draws the text ontop of a rectangle
    renderedText = smallfont.render(text, True, color)
    rect = renderedText.get_rect(center=(center_x, y))
    pygame.draw.rect(screen, (17,86,9), [rect[0] - 70, rect[1] - 15, 500, rect[3] + 40])
    screen.blit(renderedText, rect)
    pygame.display.update()
# %%


# Displays the current balance and bet amount in the top right corner
def balandBetDisplay(bankroll):
    if bankroll > 0:
        text1 = f"Current Balance: {bankroll}"
    else:
        text1 = f"Current Balance: 0"
    text2 = f"Current Bet Size: {betSize}"
    balanceText = smallfont.render(text1, True, color)
    betSizeText = smallerFont.render(text2, True, color)
    rect1 = balanceText.get_rect(topright=(width - 10, 10))
    rect2 = betSizeText.get_rect(topright=(width - 10, 45))
    pygame.draw.rect(screen, (17,86,9), rect1)
    pygame.draw.rect(screen, (17,86,9), rect2)
    screen.blit(balanceText, rect1)
    screen.blit(betSizeText, rect2)
    pygame.display.update()
# %%


# Displays a meassage asking for an input (either amount of money to deposit, or place a bet)
def getIntInput(prompt1, prompt2, trueCount, betSuggestion):
    input_text = ''
    active = True
    while active:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    active = False
                elif event.key == pygame.K_BACKSPACE:
                    input_text = input_text[:-1]
                else:
                    input_text += event.unicode
        screen.fill((17, 86, 9))
        y = height // 2 - 90
        prompt1_surface = smallfont.render(prompt1, True, color)
        screen.blit(prompt1_surface, (width // 2 - prompt1_surface.get_width() // 2, y))
        prompt2_surface = smallfont.render(prompt2, True, color)
        screen.blit(prompt2_surface, (width // 2 - prompt2_surface.get_width() // 2, y + 30))
        if trueCount is not False and betSuggestion is not False:
            prompt3 = f"True Count: ≈ {trueCount:.1f}"
            prompt4 = betSuggestion
            prompt3_surface = smallfont.render(prompt3, True, color)
            prompt4_surface = smallfont.render(prompt4, True, color)
            screen.blit(prompt3_surface, (width // 2 - prompt3_surface.get_width() // 2, y + 60))
            screen.blit(prompt4_surface, (width // 2 - prompt4_surface.get_width() // 2, y + 90))

        input_surface = smallfont.render(input_text, True, color)
        screen.blit(input_surface, (width // 2 - input_surface.get_width() // 2, y + 120))
        pygame.display.update()
    try:
        return abs(int(input_text))
    except ValueError:
        return 0
# %%


# Determines the running count and true count, via the "trash" list (cards that are [and previously] dealt), providing the player with a recommended bet increment/reduction
def counting(trash, deck):
    runningCount = 0
    for card in trash:
        if card['value'] > 9:
            runningCount -= 1
        elif card['value'] < 7:
            runningCount += 1
    decksRemaining = len(deck) / 52
    trueCount = runningCount / decksRemaining if decksRemaining > 0 else 0
    if trueCount > 1:
        betSuggestion = f"Recommended bet size: ≈ {(trueCount - 1):.1f} betting units"
    elif trueCount < 1 and trueCount > 0:
        betSuggestion = f"Recommended bet size: ≈ 1 betting units"
    else:
        betSuggestion = f"Recommended bet size: ≈ Minimum table bet"
    return trueCount, betSuggestion
# %%


# Creates order for each hand dealt, calling upon all of the secondary "library" functions
def play(deck, betAmount, bankroll):
    bankroll -= betAmount
    screen.fill((17, 86, 9))

    # Deal Initial Cards
    card1 = deck.pop()
    card2 = deck.pop()
    card3 = deck.pop()
    playerHand = [card1, card2]
    dealerHand = [card3]
    trash = [card1, card2, card3]

    # Checks Initial Value (specfically for blackjack)
    playerValue = total(playerHand)
    dealerValue = total(dealerHand)

    # Display Cards & Values
    displayCards(playerHand, 500)
    displayCards(dealerHand, 80)
    displayValue(playerHand, width // 2, 460, True)
    displayValue(dealerHand, width // 2, 260, True)

    # Draw Hit & Stand Buttons
    pygame.draw.rect(screen, color_light, [width / 2 - 75, height / 2, 140, 40])  # Hit
    pygame.draw.rect(screen, color_light, [width / 2 - 75, height / 2 - 60, 140, 40])  # Stand
    screen.blit(hitText, (width / 2 - 25, height / 2))
    screen.blit(standText, (width / 2 - 40, height / 2 - 60))
    balandBetDisplay(bankroll)
    pygame.display.update()

    # Player's turn
    player_turn = True
    while player_turn and playerValue < 21:
        for event in pygame.event.get():
            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse = pygame.mouse.get_pos()
                # Hit Button Clicked
                if width / 2 - 75 <= mouse[0] <= width / 2 + 65 and height / 2 <= mouse[1] <= height / 2 + 40:
                    new_card = deck.pop()
                    playerHand.append(new_card)
                    trash.append(new_card)
                    displayCards(playerHand, 500, draw_new_only=True)
                    displayValue(playerHand, width // 2, 460, player_turn)
                    playerValue = total(playerHand)
                    if playerValue >= 21:
                        player_turn = False
                # Stand Button Clicked
                elif width / 2 - 75 <= mouse[0] <= width / 2 + 65 and height / 2 - 60 <= mouse[1] <= height / 2 - 20:
                    player_turn = False
    if playerValue > 21:
        print("You busted!")
    else:
        # Once players turn is ended, dealer draws cards until > 16, then checks winner and payout
        while dealerValue < 17:
            new_card2 = deck.pop()
            dealerHand.append(new_card2)
            trash.append(new_card2)
            displayCards(dealerHand, 80)
            displayValue(dealerHand, width // 2, 260, False)
            dealerValue = total(dealerHand)
            # balanceDisplay(bankroll)
        if dealerValue > 21 or playerValue > dealerValue:
            print("You win!")
            # Payout for player (checks for blackjack payout in the payout function)
            bankroll += payout(betAmount, playerHand, playerValue)
        elif playerValue < dealerValue:
            print("You lose!")
        else:
            print("It's a tie!")
            # Refund bet on tie
            bankroll += betAmount

    # If the shoe is running low, the deck is remade to ensure constant play
    if len(deck) < 15:
        print("Deck is low on cards. Shuffling a new deck.")
        deck = createDeck()

    # Ask to continue playing
    waiting = True
    trueCount, betSuggestion = counting(trash, deck)
    new_bet = None
    while waiting:
        pygame.draw.rect(screen, color_light, [width / 2 - 75, height / 2, 140, 40])  # Continue button
        pygame.draw.rect(screen, color_light, [width / 2 - 75, height / 2 - 60, 140, 40])  # Quit button
        screen.blit(continueText, (width // 2 - 60, height // 2))
        screen.blit(quitText, (width // 2 - 30, height // 2 - 60))
        pygame.display.update()
        for event in pygame.event.get():
            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse = pygame.mouse.get_pos()
                # Continue Button Clicked: deal next hand immediately
                if width / 2 - 75 <= mouse[0] <= width / 2 + 65 and height / 2 <= mouse[1] <= height / 2 + 40:
                    waiting = False
                    while bankroll == 0:
                        trueCount, betSuggestion = counting(trash, deck)
                        deposit = getIntInput("Current balance 0!, please deposit more",
                                               "How much would you like to deposit?", trueCount, betSuggestion)
                        bankroll += deposit
                    new_bet = getIntInput(f"Bet amount must be less than {bankroll}",
                                          "How much would you like to bet?", trueCount, betSuggestion)
                    while new_bet > bankroll:
                        new_bet = getIntInput(f"Bet amount must be less than {bankroll}",
                                              "How much would you like to bet?", trueCount, betSuggestion)
                    # Immediately deal the next hand
                    play(deck, new_bet, bankroll)
                    return  # Exit the current play() call after starting the next hand
                # Quit Button Clicked: exit program
                elif width / 2 - 75 <= mouse[0] <= width / 2 + 65 and height / 2 - 60 <= mouse[1] <= height / 2 - 20:
                    print("Thanks for playing!")
                    pygame.quit()
                    sys.exit()
    return deck, betAmount, bankroll
# %%


# Once Play is clicked (in the "menu"), deck is created, the deposit is collected, starting bet is made 
def startGame():
    bankroll = 0
    deck = createDeck()
    trash = []
    bankroll = getIntInput("How much would you like to deposit?", "", False, False)
    betSize = getIntInput("How much would you like to bet?", f"Bet size must be less then {bankroll}", False, False)
    while betSize > bankroll:
        betSize = getIntInput("How much would you like to bet?", f"Bet size must be less then {bankroll}", False, False)
    return deck, betSize, bankroll, trash

# Menu loop function, to check for if play is clicked
# Once play is clicked, startGame() is initiallized, and the first iteration of play() is run
while True:
    screen.fill((60, 25, 60))
    # Play Button
    pygame.draw.rect(screen, color_dark, [width / 2 - 75, height / 2 - 80, 140, 40])
    # Quit Button
    pygame.draw.rect(screen, color_dark, [width / 2 - 75, height / 2, 140, 40])
    mouse = pygame.mouse.get_pos()
    if width / 2 - 75 <= mouse[0] <= width / 2 + 65 and height / 2 - 80 <= mouse[1] <= height / 2 - 40:
        pygame.draw.rect(screen, color_light, [width / 2 - 75, height / 2 - 80, 140, 40])
    elif width / 2 - 75 <= mouse[0] <= width / 2 + 65 and height / 2 <= mouse[1] <= height / 2 + 40:
        pygame.draw.rect(screen, color_light, [width / 2 - 75, height / 2, 140, 40])
    screen.blit(playText, (width / 2 - 25, height / 2 - 80))
    screen.blit(quitText, (width / 2 - 25, height / 2))
    pygame.display.update()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.MOUSEBUTTONDOWN:
            if width / 2 - 75 <= mouse[0] <= width / 2 + 65 and height / 2 <= mouse[1] <= height / 2 + 40:
                pygame.quit()
                sys.exit()
            elif width / 2 - 75 <= mouse[0] <= width / 2 + 65 and height / 2 - 80 <= mouse[1] <= height / 2 - 40:
                screen.fill((17, 86, 9))
                playingDeck, betSize, bankroll, trash = startGame()
                play(playingDeck, betSize, bankroll)
# %%



