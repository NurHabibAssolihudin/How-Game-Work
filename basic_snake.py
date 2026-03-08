from operator import __ifloordiv__
import os
import msvcrt
import sys
import random
import time

os.system("cls")
sys.stdout.write("\033[?25l") # Hide cursor

def draw_map(map):
    buffer = ""
    for row in map:
        buffer += "".join(row) + "\n"
    sys.stdout.write("\033[H" + buffer)
    sys.stdout.flush()

p_pos = (50, 10)
tail = []
long_tail = 1
a_pos = (50, 11)
arrow = "v"

def generate_food():
    return (random.randint(0, 99), random.randint(0, 19))

food = generate_food()

try:
    while True:
        map = []
        for i in range(20):
            map.append([])
            for j in range(100):
                map[i].append("·")
        if msvcrt.kbhit():
            key = msvcrt.getch().lower()
            if key == b'w':
                if p_pos[1] == food[1] and p_pos[0] == food[0]:
                    food = generate_food()
                    long_tail += 1
                p_pos = (p_pos[0], p_pos[1] - 1)
                a_pos = (p_pos[0], p_pos[1] - 1)
                arrow = '^'
                if a_pos[1] < 0:
                    a_pos = (a_pos[0], 19)
                if p_pos[1] < 0:
                    p_pos = (p_pos[0], 19)
                tail.append((p_pos[0], p_pos[1]))
            if key == b's':
                if p_pos[1] == food[1] and p_pos[0] == food[0]:
                    food = generate_food()
                    long_tail += 1
                p_pos = (p_pos[0], p_pos[1] + 1)
                a_pos = (p_pos[0], p_pos[1] + 1)
                arrow = 'v'
                if a_pos[1] > 19:
                    a_pos = (a_pos[0], 0)
                if p_pos[1] > 19:
                    p_pos = (p_pos[0], 0)
                tail.append((p_pos[0], p_pos[1]))
            if key == b'a':
                if p_pos[1] == food[1] and p_pos[0] == food[0]:
                    food = generate_food()
                    long_tail += 1
                p_pos = (p_pos[0] - 1, p_pos[1])
                a_pos = (p_pos[0] - 1, p_pos[1])
                arrow = '<'
                if a_pos[0] < 0:
                    a_pos = (99, a_pos[1])
                if p_pos[0] < 0:
                    p_pos = (99, p_pos[1])
                tail.append((p_pos[0], p_pos[1]))
            if key == b'd':
                if p_pos[1] == food[1] and p_pos[0] == food[0]:
                    food = generate_food()
                    long_tail += 1
                p_pos = (p_pos[0] + 1, p_pos[1])
                a_pos = (p_pos[0] + 1, p_pos[1])
                arrow = '>'
                if a_pos[0] > 99:
                    a_pos = (0, a_pos[1])
                if p_pos[0] > 99:
                    p_pos = (0, p_pos[1])
                tail.append((p_pos[0], p_pos[1]))
        print("tail: ", tail)
        if len(tail) > 0:
            if len(tail) > long_tail:
                tail.pop((len(tail) - 1) - (long_tail))
        map[food[1]][food[0]] = "O"
        map[a_pos[1]][a_pos[0]] = arrow
        map[p_pos[1]][p_pos[0]] = "#"
        for i in range(len(tail)):
            map[tail[i][1]][tail[i][0]] = "#"
        draw_map(map)
except KeyboardInterrupt:
    print("\n")
    print("------------------------------------------")
    print("Game Over")
    print("Score: ", len(tail) - 1)
    print("\n")
    sys.stdout.write("\033[?25h") # Show cursor
    sys.exit()


