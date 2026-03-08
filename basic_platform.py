import sys
import time
import msvcrt
import random

max_camera = width, height = 100, 20
camera_padd = (10, 5)

def update_map(map, terrain):
    for i in range(len(terrain)):
        for j in range(len(terrain[i])):
            map[-1-i][j] = terrain[-1-i][j]
    return map

def generate_coin(map):
    coor = []
    for i in range(len(map[0])):
        for j in range(len(map) - 2):
            if (map[j + 2][i] == "=" and map[j][i] != "=") and  map[j][i] != "@":
                coor.append((j,i))
    pik = random.randint(0, len(coor) - 1)
    return coor[pik]

coin = 0
coin_pos = None

def draw_map(map, player_pos):
    buffer = ""
    row_camera = []
    camera = []
    # kiri, bawah, kanan, atas
    position = [player_pos[0] - camera_padd[0], player_pos[1] + camera_padd[1], player_pos[0] + camera_padd[0], player_pos[1] - camera_padd[1]]
    
    if position[0] < 0:
        position[0] = 0
    if position[2] > len(map[0]):
        position[2] = len(map[0])
    if position[3] < 0:
        position[3] = 0
    if position[1] > len(map):
        position[1] = len(map)

    for j in range(position[1] - position[3]):
        row_camera = []
        for i in range(position[2] - position[0]):
            row_camera.append([position[3] + j,position[0] + i])
        camera.append(row_camera)

    # for y in range(len(camera)):
    #     for x in range(len(camera[y])):
    #         map[camera[y][x][0]][camera[y][x][1]] = "#"
    
    for row in camera:
        for i in row:
            buffer += map[i[0]][i[1]]
        buffer += "\n"

    sys.stdout.write("\033[H" + buffer)
    print(f"Player possition : {player_pos[0]}, {player_pos[1]}")
    print(f"Camera position : kiri {position[0]}, bawah {position[1]}, kanan {position[2]}, atas {position[3]}")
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

try:
    while True:
        map = []
        for i in range(20):
            map.append([])
            for j in range(100):
                map[i].append(" ")

        terrain = [
            [" "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "],
            [" "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "],
            [" "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "],
            [" "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "],
            [" "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "],
            [" "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," ","=","=","=","=","=","="," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," ","=","=","=","=","="," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "],
            [" "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," ","=","=","=","=","=","="," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," ","=","=","=","=","="," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "],
            ["=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","="," "," "," "," "," ","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","="," "," "," "," ","=","=","=","="],
            ["=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","="," "," "," "," "," ","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","="," "," "," "," ","=","=","=","="],
            ["=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","=","="],
        ]

        map = update_map(map, terrain)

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

        draw_map(map, player_pos)
        print("------------------------------------------")
        print(f"Coin: {coin}")
        time.sleep(0.2)

except KeyboardInterrupt:
    sys.stdout.write("\033[?25h") # Show cursor
    sys.exit()