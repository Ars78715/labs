import random
from timeit import timeit

class MooreMachine:
    def __init__(self, transitions, outputs, initial_state):
        self.transitions = transitions          
        self.outputs = outputs                  
        self.initial_state = initial_state
        self.state = initial_state

    def reset(self):
        self.state = self.initial_state

    def process(self, input_symbol):
        self.state = self.transitions[self.state][input_symbol]
        return self.outputs[self.state]

    def get_output(self):
        return self.outputs[self.state]

class MealyMachine:
    def __init__(self, transitions, outputs, initial_state):
        self.transitions = transitions          
        self.outputs = outputs                 
        self.initial_state = initial_state
        self.state = initial_state

    def reset(self):
        self.state = self.initial_state

    def process(self, input_symbol):
        out = self.outputs[self.state][input_symbol]
        self.state = self.transitions[self.state][input_symbol]
        return out
    
MOORE_TRANS = {
    'S0': {'0': 'S1', '1': 'S0'},
    'S1': {'0': 'S1', '1': 'S2'},
    'S2': {'0': 'S1', '1': 'S0'},
}
MOORE_OUT = {'S0': 0, 'S1': 0, 'S2': 1}

MEALY_TRANS = {
    'S0': {'0': 'S1', '1': 'S0'},
    'S1': {'0': 'S1', '1': 'S0'},
}
MEALY_OUT = {
    'S0': {'0': 0, '1': 0},
    'S1': {'0': 0, '1': 1},
}

def make_machines():
    return (
        MooreMachine(MOORE_TRANS, MOORE_OUT, 'S0'),
        MealyMachine(MEALY_TRANS, MEALY_OUT, 'S0'),
    )

def verify_same_output():
    seq = '011010011100101'
    moore, mealy = make_machines()
    m_out = [moore.process(c) for c in seq]
    mealy_out = [mealy.process(c) for c in seq]

    print("Последовательность:", seq)
    print("Мур   :", m_out)
    print("Мили  :", mealy_out)
    assert m_out == mealy_out, "Выходы расходятся!"
    print("Выходы совпадают.\n")

def benchmark(n=10_000, repeats=10):
    random.seed(42)
    sequence = [str(random.randint(0, 1)) for _ in range(n)]

    moore, mealy = make_machines()

    def run_moore():
        moore.reset()
        return [moore.process(c) for c in sequence]

    def run_mealy():
        mealy.reset()
        return [mealy.process(c) for c in sequence]

    t_moore = min(timeit(run_moore, number=1) for _ in range(repeats))
    t_mealy = min(timeit(run_mealy, number=1) for _ in range(repeats))

    assert run_moore() == run_mealy(), "Выходы не совпадают"

    print(f"n = {n}, лучший из {repeats} запусков")
    print(f"Мур  : {t_moore * 1000:.3f} мс")
    print(f"Мили : {t_mealy * 1000:.3f} мс")
    print(f"Отношение Мур/Мили: {t_moore / t_mealy:.3f}")
    return t_moore, t_mealy

if __name__ == "__main__":
    verify_same_output()
    benchmark()

def markov_algorithm(word, rules, steps=True):

    step = 0
    while True:
        applied = False

        for left, right, terminal in rules:
            if left in word:
                before = word
                word = word.replace(left, right, 1)
                applied = True
                step += 1

                if steps:
                    print(f"Шаг {step}")
                    print(f"  Правило: «{left}»  ->  «{right}»")
                    print(f"  Было   : {before.rstrip()}")
                    print(f"  Стало  : {word.rstrip()}")
                    print("-" * 70)

                if terminal:
                    return word.rstrip()
                break

        if not applied:
            return word.rstrip()

atm_rules = [
    ("Ожидание карты | Вставлена карта ; ",      "Ввод ПИН | ",           False),
    ("Ожидание карты | Технический сбой ; ",     "Ошибка | ",             False),

    ("Ввод ПИН | Введён верный ПИН ; ",          "Выбор операции | ",     False),
    ("Ввод ПИН | Введён неверный ПИН ; ",        "Ошибка | ",             False),
    ("Ввод ПИН | Отмена ; ",                     "Ожидание карты | ",     False),
    ("Ввод ПИН | Технический сбой ; ",           "Ошибка | ",             False),

    ("Выбор операции | Выбрана выдача наличных ; ", "Выдача наличных | ", False),
    ("Выбор операции | Выбрана другая операция ; ", "Ожидание карты | ",  False),
    ("Выбор операции | Отмена ; ",               "Ожидание карты | ",     False),
    ("Выбор операции | Технический сбой ; ",     "Ошибка | ",             False),

    ("Выдача наличных | Наличные выданы ; ",     "Ожидание карты | ",     False),
    ("Выдача наличных | Технический сбой ; ",    "Ошибка | ",             False),

    ("Ошибка |",                                 "·Ошибка |",              True),
]

def run_atm(events):
    initial_state = "Ожидание карты"
    queue = "".join(f"{e} ; " for e in events)
    input_word = f"{initial_state} | {queue}"

    print("\n" )
    print("=" * 70)
    print("Входная строка:")
    print(f"{input_word}\n")


    result = markov_algorithm(input_word, atm_rules)

    print("Результат:")
    print(result)
    print("=" * 70)
    return result


if __name__ == "__main__":
    run_atm([
        "Вставлена карта",
        "Введён верный ПИН",
        "Выбрана выдача наличных",
        "Наличные выданы",
    ])

    run_atm([
        "Вставлена карта",
        "Введён неверный ПИН",
        "Выбрана выдача наличных",
    ])

    run_atm([
        "Вставлена карта",
        "Отмена",
    ])