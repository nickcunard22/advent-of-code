with open("input.txt", 'r') as input:
    pos = 50
    count = 0
    while line := input.readline():
        shift = int(line[1:])
        if line[0] == 'L':
            if pos - shift <= 0:
                if pos == 0:
                    count += (abs(pos - shift)) // 100
                else:
                    count += (abs(pos - shift)) // 100 + 1
            pos = (pos - shift) % 100
        elif line[0] == 'R':
            if pos + shift >= 100:
                count += (pos + shift) // 100
            pos = (pos + shift) % 100
        else:
            print('what')

    print(count)