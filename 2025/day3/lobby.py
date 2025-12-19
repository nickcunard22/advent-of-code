def joltage(bank) -> int:
    max_joltage = ""
    l = 0
    for r in range(len(bank) - 12, len(bank)):
        # find max
        mi, m = l, bank[l]
        for i in range(l, r + 1):
            if bank[i] > m:
                m = bank[i]
                mi = i
        l = mi + 1
        max_joltage += str(m)

    return int( max_joltage )

with open('input.txt', 'r') as input:
    total = 0
    while line := input.readline():
        bank = [int(c) for c in line.strip()]
        total += joltage(bank)

    print(total)