import random
import time

time.sleep(0.75)

# bigger number starts the game
# when player starts to play a game he rolls the dice twice
# if she gets two times odd numbers over and over she wins
# when she gets one time even other player starts to play
#until one of the player gets odd numbers twice game continues


Occupier = 1

while Occupier >= 0:

    player1 = 0
    player2 = 0

    print("Welcome, to play press 'K' to exit press 'G':")
    time.sleep(0.75)

    Game = input("K or G ?")

    if Game not in ('K', 'G'):
        print("invalid.")
        time.sleep(0.75)
        continue

    elif Game == 'K':
        print("Lets GO!")
        time.sleep(0.75)
        pass

    elif Game == 'G':
        print("Later..")
        time.sleep(0.75)
        Occupier = Occupier - 3
        continue

    while Occupier >= 0:

        print("player one rolls the dice...")
        time.sleep(0.75)

        try:
            turn_one = int(input("press one to roll a dice:"))
            time.sleep(0.75)
            dice1 = random.randrange(1, 7)

            if turn_one == 1:
                print("it is:", dice1)
                time.sleep(0.75)

            else:
                print("press one and enter to roll a dice..")
                time.sleep(0.75)
                continue

        except ValueError:
            print("invalid value, try again.")
            time.sleep(0.75)
            continue

        print("player two rolls the dice...")
        time.sleep(0.75)

        try:
            turn_two = int(input("press two to roll a dice:"))
            time.sleep(0.75)
            dice2 = random.randrange(1, 7)

            if turn_two == 2:
                print("it is:", dice2)
                time.sleep(0.75)

            else:
                print("press two and enter to roll a dice..")
                time.sleep(0.75)
                continue

        except ValueError:
            print("invalid value, try again.")
            time.sleep(0.75)
            continue

        print("checked and...")
        time.sleep(0.75)
        if dice1 > dice2:
            print("Player One gets the dices!")
            time.sleep(0.75)

        elif dice1 < dice2:
            print("Player Two gets the dices!")
            time.sleep(0.75)

        else:
            print("A draw, players roll again!")
            time.sleep(0.75)
            break

        print("Second round started.")
        time.sleep(0.75)
        print("Winner starts to roll the dices.")
        time.sleep(0.75)
        print("Player labels are 'one' and 'two', to continue type one of them.")
        time.sleep(0.75)

        if player1 > 0:
            print("Player two plays!")
            time.sleep(0.75)
            player1 = 0

        elif player2 > 0:
            print("Player one plays!")
            time.sleep(0.75)
            player2 = 0

        turn_second_phase = int(input("press your label to roll a dice:"))
        time.sleep(0.75)

        dice1_second_phase = random.randrange(1, 7)
        dice2_second_phase = random.randrange(1, 7)

        while player1 < 2 and player2 < 2:

            if turn_second_phase == 1:
                try:

                    dice1_1 = random.randrange(1, 7)
                    dice1_2 = random.randrange(1, 7)

                    turn_one = int(input("press one to roll a dice:"))
                    time.sleep(0.75)

                    if turn_one == 1:
                        print("it is:", dice1_1 + dice1_2)
                        time.sleep(0.75)

                        if (dice1_1 + dice1_2) == 2:
                            break

                        elif (dice1_1 + dice1_2) % 2 == 0:
                            print("An even!")
                            time.sleep(0.75)
                            player1 = 0

                            turn_second_phase = 2
                            continue

                        elif (dice1_1 + dice1_2) % 2 == 1:
                            print("And An Odd!")
                            time.sleep(0.75)
                            player1 = player1 + 1
                            continue

                        else:
                            print("press one and enter to roll a dice..")
                            time.sleep(0.75)
                            continue

                    elif turn_one !=1:
                        print("press 1 to roll a dice:")
                        time.sleep(0.75)
                        continue



                except ValueError:
                    print("invalid value, try again.")
                    time.sleep(0.75)
                    continue

            elif turn_second_phase == 2:

                try:

                    dice2_1 = random.randrange(1, 7)
                    dice2_2 = random.randrange(1, 7)

                    turn_two = int(input("press two to roll a dice:"))
                    time.sleep(0.75)

                    if turn_two == 2:
                        print("it is:", dice2_1 + dice2_2)
                        time.sleep(0.75)

                        if (dice2_1 + dice2_2) == 2:
                            break

                        elif (dice2_1 + dice2_2) % 2 == 0:
                            print("An even!")
                            time.sleep(0.75)
                            player2 = 0

                            turn_second_phase = 1
                            continue

                        elif (dice2_1 + dice2_2) % 2 == 1:
                            print("And An Odd!")
                            time.sleep(0.75)
                            player2 = player2 + 1
                            continue

                        else:
                            print("press one and enter to roll a dice..")
                            time.sleep(0.75)
                            continue

                    elif turn_two !=2:
                        print("press 2 to roll a dice:")
                        time.sleep(0.75)
                        continue



                except ValueError:
                    print("invalid value, try again.")
                    time.sleep(0.75)
                    continue

        if player1 == 2:
            print("Congratulations! Player one wins!")
            print("GG")
            time.sleep(0.75)
            break

        if player2 == 2:
            print("Congratulations! Player two wins!")
            print("GG")
            time.sleep(0.75)
            break


