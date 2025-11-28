import random


def game(): # Игра
    player = []
    croupier = []
    croupier.append(random.randint(1, 11))
    croupier.append(random.randint(1, 11))
    player.append(random.randint(1, 11))
    while True:

        print(f'Очки у крупье: {croupier[1]}')
        solution = input(f'У вас {sum(player)} очков. Хотите взять ещё? Y/N ')
        print('-' * 30)
        if solution.lower() == 'y':
            player.append(random.randint(1, 11))
            if sum(player) > 21:
                print(f'Перебор! У вас {sum(player)} очков. Крупье выиграл!')
                break
        elif solution.lower() == 'n':
            while sum(croupier) <= 16:
                croupier.append(random.randint(1, 11))
            else:
                check(sum(player), sum(croupier))
                break
def check(score_p, score_c):
    print(f'\nРезультат:')
    print(f'Игрок: {score_p} очков')
    print(f'Крупье: {score_c} очков')
    print('-' * 30)
    if score_p == 21:
        print(f'Игрок победил! У него {score_p} очков')
        print(f'У крупье {score_c} очков')
    elif score_c == 21:
        print(f'Крупье победил! У него {score_c} очков')
        print(f'У игрока {score_p} очков')
    elif score_p > score_c and score_p <= 21:
        print(f'Игрок победил! У него {score_p} очков')
        print(f'У крупье {score_c} очков')
    elif score_c > score_p and score_c <= 21:
        print(f'Крупье победил! У него {score_c} очков')
        print(f'У игрока {score_p} очков')
    elif score_p > 21 and score_c > 21:
        if score_p > score_c:
            print(f'Игрок победил! У него {score_p} очков')
            print(f'У крупье {score_c} очков')
        else:
            print(f'Крупье победил! У него {score_c} очков')
            print(f'У игрока {score_p} очков')
    elif (score_p == score_c) and (score_p < 21 and score_c < 21):
        print(f'Ничья! Очки игрока {score_p} и крупье {score_c}')
    elif score_c > 21:
        print(f'Игрок победил! У него {score_p} очков')
        print(f'Перебор! У крупье {score_c} очков')

game()

