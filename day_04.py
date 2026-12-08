example = {'rgbrgbrgbr', '?rv', 'o??v???y', '??bg?v??', '??b?????', '???'}

with open('input_04.txt') as f:
    input = [r.strip() for r in f]
    input_p2 = ''.join(input)


def check(pattern: str, barcode: str) -> str:
    if not barcode:
        return pattern

    new_pattern = ''
    for cp, cb in zip(pattern, barcode):
        if cp != cb and cp != '?' and cb != '?':
            return ''
        new_pattern += cp if cb == '?' else cb

    if len(new_pattern) < len(pattern):
        new_pattern += pattern[len(new_pattern) :]

    return check(new_pattern, barcode[len(new_pattern) :])


def get_minimal_instruction(barcode: str) -> str:
    for length in range(1, len(barcode) + 1):
        pattern = barcode[0:length]
        rem_barcode = barcode[length:]
        valid_pattern = check(pattern, rem_barcode)
        if valid_pattern:
            return valid_pattern
    return ''


total = 0
for r in input:
    instruct = get_minimal_instruction(r)
    total += len(instruct)

print(f'p1: {total}')
print(f'p2: {len(get_minimal_instruction(input_p2))}')
