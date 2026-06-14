import random


MOVES = ['камень', 'ножницы', 'бумага']


def get_user_move():
    user_move = input(f'Сделайте ход {MOVES} (или введите "выход"): ').lower()
    if user_move != 'выход' and user_move not in MOVES:
        raise ValueError('Ошибка: некорректный ввод')
    return user_move


def get_pc_move():
    pc_move = random.choice(MOVES)
    return pc_move


def determine_winner(user_move, pc_move):
    difference = MOVES.index(user_move) - MOVES.index(pc_move)
    if difference in [-1, 2]:
        winner = 'пользователь'
    elif difference in [1, -2]:
        winner = 'компьютер'
    else:
        winner = None
    return winner


def main():
    
    while(True):
        while(True):
            try:
                user_move = get_user_move()
            except ValueError as e:
                print(e)
            else:
                break
        if user_move == 'выход':
            print('Завершение работы')
            break
        pc_move = get_pc_move()
        winner = determine_winner(user_move, pc_move)
        print(f'Ход компьютера: {pc_move}')
        if winner is not None:
            print(f'Победитель раунда: {winner}\n')
        else:
            print('Результат раунда: нечья\n')


if __name__ == '__main__':
    main()
