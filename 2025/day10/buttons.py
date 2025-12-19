'''
Isn't this just a search problem?
actions: press any button
states: lights
goal state
init state
transition function is obvious

we need to find the guaranteed shortest path, so bfs it is


as it turns out, this was not a search problem.
just because i have a hammer, does mean everything is a nail
'''

import re
from collections import deque
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds

def bfs(lights: str, goal: str, buttons: tuple[tuple[int]]):
    q = deque()
    visited = set()
    for button in buttons:
        q.append((lights, button, 0)) # state, action, count

    while q:
        state, button, presses = q.popleft()
        new_state = [c for c in state]
        for l in button:
            new_state[l] = '#' if state[l] == '.' else '.' # toggle
        presses += 1
        new_state = ''.join(new_state)

        visited.add(state)

        if new_state == goal:
            return presses

        if new_state not in visited:
            for button in buttons: # add new states to q
                q.append((new_state, button, presses))


# far too slow!
def joltage_bfs(joltages: str, goal: str, buttons: tuple[tuple[int]]):
    q = deque()
    visited = set()
    for button in buttons:
        q.append((joltages, button, 0)) # state, action, count

    while q:
        state, button, presses = q.popleft()
        print(state, button, presses)
        new_state = state[:] # copy

        valid = True
        for j in button:
            new_state[j] += 1
            if new_state[j] > goal[j]:
                valid = False
                break
        if not valid:
            continue

        presses += 1

        visited.add(tuple(state))

        if new_state == goal:
            return presses

        if tuple(new_state) not in visited:
            for button in buttons:
                q.append((new_state, button, presses))


def joltage_presses_ilp(goal: list[int], buttons: tuple[tuple[int]]):
    m, n = len(goal), len(buttons)

    A = np.zeros(shape=(m, n), dtype=int)
    for j, button in enumerate(buttons):
        for switch in button:
            A[switch][j] += 1

    b = np.array(goal, dtype=int)

    print(A, b)

    integrality = np.ones(n, dtype=int) # everything must be integers
    c = np.ones(n, dtype=int) # minimize sum x_i
    bounds = Bounds(0, np.inf) # x_i >= 0
    eq = LinearConstraint(A, b, b) # Ax == b

    res = milp(c=c, constraints=eq, integrality=integrality, bounds=bounds)

    if res.success:
        x = res.x.astype(int)  # will be integral (up to tiny float noise)
        print("objective:", res.fun)
        print("x:", x)
    else:
        print("No solution / solver failed:", res.message)
        exit(1)

    return round(res.fun)


LINE_PATTERN = r'\[(.*)\] (\((.*)\))* \{(.*)\}'

with open('input.txt', 'r') as f:
    total_lights_presses = total_joltage_presses = 0
    for line in f:
        m = re.match(LINE_PATTERN, line)
        goal, buttons, goal_joltage = m[1], m[2], m[4]
        buttons = tuple(tuple(map(int, button.strip('()').split(','))) for button in buttons.split(' ')) # i love one liners
        goal_joltage = tuple(map(int, goal_joltage.split(',')))

        lights = '.' * len(goal)

        assert len(goal_joltage) == len(lights)

        lights_presses = bfs(lights, goal, buttons) 
        total_lights_presses += lights_presses
        # print(presses)
        joltage_presses = joltage_presses_ilp(goal_joltage, buttons)
        total_joltage_presses += joltage_presses
        print(joltage_presses)

    #print(total_lights_presses)
    print(total_joltage_presses)
