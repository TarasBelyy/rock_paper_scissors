import json
import random


MOVES = ['камень', 'ножницы', 'бумага']


def get_user_move():
    """Функция возвращает ход пользователя или выбрасывает исключение."""
    user_move = input(f'Сделайте ход {MOVES} (или введите "выход"): ').lower()
    if user_move != 'выход' and user_move not in MOVES:
        raise ValueError('Ошибка: некорректный ввод')
    return user_move


def get_pc_move():
    """Функция возвращает ход компьютера."""
    pc_move = random.choice(MOVES)
    return pc_move


def determine_winner(user_move, pc_move):
    """Функция определяет победителя раунда по сделанным ходам."""
    difference = MOVES.index(user_move) - MOVES.index(pc_move)
    if difference in [-1, 2]:
        winner = 'пользователь'
    elif difference in [1, -2]:
        winner = 'компьютер'
    else:
        winner = None
    return winner


class ScoreBoard:
    """Класс для операций со счетом игры."""
    def __init__(self):
        self.user_score = 0
        self.pc_score = 0

    def update(self, winner):
        """Функция обновляет счет."""
        if winner == 'пользователь':
            self.user_score += 1
        elif winner == 'компьютер':
            self.pc_score += 1

    def show(self):
        """Функция возвращает счет игры."""
        return f'Счет пользователь:компьютер {self.user_score}:{self.pc_score}'

    def save(self):
        """Функция сохраняет счет игры в файл."""
        result = dict()
        result['user_score'] = self.user_score
        result['pc_score'] = self.pc_score
        with open('scores.json', 'w') as f:
            json.dump(result, f, indent=4)


def main():
    """Главная функция, задает игровую логику."""
    scores = ScoreBoard()
    while True:
        while True:
            try:
                user_move = get_user_move()
            except ValueError as e:
                print(e)
            else:
                break
        if user_move == 'выход':
            scores.save()
            print('Завершение работы')
            break
        pc_move = get_pc_move()
        winner = determine_winner(user_move, pc_move)
        print(f'Ход компьютера: {pc_move}')
        scores.update(winner)
        if winner is not None:
            print(f'Победитель раунда: {winner}')
        else:
            print('Результат раунда: ничья')
        print(scores.show())


if __name__ == '__main__':
    main()
