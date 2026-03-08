import sys
import time
import msvcrt
import random

def add_map(map):
    for i in range(len(map)):
        map[i].append(" ")
    return map

def terrain_gen(map, terrain, player_pos):
    if len(terrain) < 1:
        land = random.randint(0, 8)
        for i in range(len(map) - 1):
            if land > 0:
                terrain.append(["="])
                land -= 1
            else:
                terrain.append([" "])
        for i in range(len(map[0]) - 2):
            cc = random.randint(0, 5)
            if cc%2 == 0:
                land_bif = 0
                for j in range(len(terrain)):
                    if terrain[j][i] == "=":
                        land_bif += 1
                if land_bif > 8:
                    land_bif = 6
                land = random.randint(-2, 2)
                land = land + land_bif
                for j in range(len(terrain)):
                    if land > 0:
                        terrain[j].append("=")
                        land -= 1
                    else:
                        terrain[j].append(" ")
            else:
                for j in range(len(terrain)):
                    terrain[j].append(terrain[j][i])
    else:
        print("Map width  : ", len(map[0]))
        print("Player Pos : ", player_pos)
        print("Player x+3 : ", player_pos[0] + 3)
        print("Player x-3 : ", player_pos[0] - 3)
        if (player_pos[0] + 3) > len(terrain[0]):
            # map = add_map(map)
            for i in range(3):
                cc = random.randint(0, 5)
                if cc%2 == 0:
                    land_bif = 0
                    for j in range(len(terrain)):
                        if terrain[j][i] == "=":
                            land_bif += 1
                    if land_bif > 8:
                        land_bif = 6
                    land = random.randint(-2, 2)
                    land = land + land_bif
                    for j in range(len(terrain)):
                        if land > 0:
                            terrain[j].append("=")
                            land -= 1
                        else:
                            terrain[j].append(" ")
                else:
                    for j in range(len(terrain)):
                        terrain[j].append(terrain[j][i])
        elif (player_pos[0] - 3) < 0:
            pass
            
    return terrain

def update_map(map, terrain, player_pos):
    terrain = terrain_gen(map, terrain, player_pos)
    # print(len(terrain))
    for i in range(len(terrain)):
        for j in range(len(terrain[i])):
            while len(map[i]) < len(terrain[i]):
                map[i].append(" ")
            map[i][j] = terrain[len(terrain) - 1 - i][j]
    return map

def generate_coin(map):
    # coor = []
    # for i in range(len(map[0])):
    #     for j in range(len(map) - 2):
    #         if (map[j + 2][i] == "=" and map[j][i] != "=") and  map[j][i] != "@":
    #             coor.append((j,i))
    # pik = random.randint(0, len(coor) - 1)
    return (0, 0)

coin = 0
coin_pos = None

def draw_map(map):
    buffer = ""

    for row in map:
        buffer += "".join(row)
        buffer += "\n"

    sys.stdout.write("\033[H" + buffer)
    sys.stdout.flush()

player = "@"
player_pos = (50, 10) # x, y

def grafivity(map, player_pos, jump):
    if jump == 0:
        if map[player_pos[1] + 1][player_pos[0]] != "=":
            player_pos = (player_pos[0], player_pos[1] + 1)
        if player_pos[1] >= len(map) - 1:
            player_pos = (player_pos[0], 0)
    return player_pos

def jump(map, jump, player_pos, coin_pos, coin):
    if jump > 0:
        if map[player_pos[1] - 1][player_pos[0]] == "$":
            coin_pos = None
            coin += 1
        player_pos = (player_pos[0], player_pos[1] - 1)
        jump = jump - 1
    return jump, player_pos, coin_pos, coin

jumping = 0
terrain = []

try:
    while True:
        map = []
        for i in range(20):
            map.append([])
            for j in range(100):
                map[i].append(" ")

        map = update_map(map, terrain, player_pos)

        jumping, player_pos, coin_pos, coin = jump(map, jumping, player_pos, coin_pos, coin)
        map[player_pos[1]][player_pos[0]] = player
        player_pos = grafivity(map, player_pos, jumping)
        if coin_pos == None:
            coin_pos = generate_coin(map)
        map[coin_pos[0]][coin_pos[1]] = "$"

        if msvcrt.kbhit():
            key = msvcrt.getch().lower()
            if key == b' ':
                if jumping == 0 and map[player_pos[1] + 1][player_pos[0]] == "=":
                    jumping = 3
            if key == b'a':
                next = player_pos[0] - 1
                if next < 0:
                    next = len(map[0]) - 1
                if map[player_pos[1]][next] != "=":
                    if map[player_pos[1]][next] == "$":
                        coin_pos = None
                        coin += 1
                    player_pos = (player_pos[0] - 1, player_pos[1])
                if player_pos[0] < 0:
                    player_pos = (len(map[0]) - 1, player_pos[1])
            if key == b'd':
                next = player_pos[0] + 1
                if next > len(map[0]) - 1:
                    next = 0
                if map[player_pos[1]][next] != "=":
                    if map[player_pos[1]][next] == "$":
                        coin_pos = None
                        coin += 1
                    player_pos = (player_pos[0] + 1, player_pos[1])
                if player_pos[0] > len(map[0]) - 1:
                    player_pos = (0, player_pos[1])

        draw_map(map)
        print("------------------------------------------")
        print(f"Coin: {coin}")
        time.sleep(0.2)

except KeyboardInterrupt:
    sys.stdout.write("\033[?25h") # Show cursor
    sys.exit()