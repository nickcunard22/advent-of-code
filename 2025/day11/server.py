from functools import cache

al = {} # adjancency list
with open('input.txt', 'r') as f:
    for line in f:
        k, v = line.split(':')
        al[k] = list(v.strip().split(' '))

@cache
def dfs(node: str, has_fft: bool, has_dac: bool) -> int:
    if node == 'out':
        if has_fft and has_dac:
            return 1
        else:
            return 0
    
    fft = True if node == 'fft' else has_fft
    dac = True if node == 'dac' else has_dac

    count = 0
    for neighbor in al[node]:
        count += dfs(neighbor, fft, dac)

    return count

print( dfs('svr', False, False) )