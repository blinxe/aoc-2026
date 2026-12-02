sample_0 = 'obbvb'
sample_1 = 'roygbv'
sample_2 = 'vbgyor'
sample_3 = 'vvvvvv'

pattern = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5,
}


def c(el: str) -> int:
    return 0 if el == 'r' else 6 - pattern[el]


with open('input_02.txt') as f:
    input = f.read().strip()
    input_p2 = ''.join(sorted(input, key=c))


def compute_distance(instructions: str) -> int:
    pos = 'r'
    distance = 0
    for dest in instructions:
        if dest == pos:
            distance += 6
        else:
            distance += (6 + pattern[dest] - pattern[pos]) % 6
            pos = dest
    return distance


print(f'sample_0: {compute_distance(sample_0)}')
print(f'sample_1: {compute_distance(sample_1)}')
print(f'sample_2: {compute_distance(sample_2)}')
print(f'sample_3: {compute_distance(sample_3)}')
print(f'input: {compute_distance(input)}')
print(f'input_p2: {compute_distance(input_p2)}')
