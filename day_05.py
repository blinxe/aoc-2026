import itertools

with open('input_05.txt') as f:
    buttons = f.read().split()
# example
# buttons = '[9] [*9] [/2] [1->9] [oct] [bksp]'.split()


def press_button(acc: int, btn: str) -> int:
    match btn:
        case '[oct]':
            return int(f'{acc:o}')
        case '[bksp]':
            repr = str(acc)[:-1]
            return int(repr) if repr else 0
        case _:
            pass
    match btn[2]:
        case ']':
            return 10 * acc + int(btn[1])
        case '-':
            return int(str(acc).replace(btn[1], btn[4]))
        case _:
            pass
    match btn[1]:
        case '*':
            return acc * int(btn[2])
        case '/':
            return acc // int(btn[2])
        case _:
            raise Exception


def test():
    examples = {
        '[9] [oct] [bksp]': 1,
        '[9] [/2] [/2]': 2,
        '[9] [/2]': 4,
        '[9] [oct] [/2]': 5,
        '[9] [*9] [bksp]': 8,
        '[9]': 9,
        '[9] [oct]': 11,
        '[9] [oct] [oct]': 13,
        '[9] [/2] [*9]': 36,
        '[9] [*9] [/2]': 40,
        '[9] [9] [/2]': 49,
        '[9] [*9]': 81,
        '[9] [*9] [1->9]': 89,
        '[9] [9]': 99,
        '[9] [oct] [9]': 119,
        '[9] [*9] [oct]': 121,
        '[9] [9] [oct]': 143,
        '[9] [*9] [*9]': 729,
        '[9] [*9] [9]': 819,
        '[9] [9] [*9]': 891,
        '[9] [9] [9]': 999,
    }

    for presses, result in examples.items():
        buttons = presses.split()
        acc = 0
        for b in buttons:
            acc = press_button(acc, b)
        assert acc == result


test()


# p1
results: set[int] = set()
for bb in itertools.product(buttons, repeat=3):
    acc = 0
    for b in bb:
        acc = press_button(acc, b)
    results.add(acc)
print('p1:', sum(results))


# p2
found: set[int] = set()
current = {0}
while len(current) != 0:
    next: set[int] = set()
    for c in current:
        for b in buttons:
            n = press_button(c, b)
            if n > 9999:
                continue
            if n not in found:
                next.add(n)
                found.add(n)
    current = next
print('p2:', sum(found))
