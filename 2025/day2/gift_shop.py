
def is_invalid(n: str): 
       
    # select each possible pattern 1 thru n/2
    for pat_len in range(1, len(n) // 2 + 1):
        if len(n) % pat_len != 0:
            continue
        invalid = True
        for i in range(pat_len, len(n), pat_len):
            # compare strings
            for j in range(pat_len):
                if j + i < len(n) and n[j] != n[j + i]:
                    invalid = False

        if invalid:
            return True 

    return False


with open('input.txt', 'r') as input:
    sum = 0

    for r in input.read().split(','):
        l, u = map(int, r.split('-'))

        for n in range(l, u, 1):
            if is_invalid(str(n)):
                sum += n
    
    print(sum)
