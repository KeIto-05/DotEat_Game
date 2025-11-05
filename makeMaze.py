import pygame
import random

mazeSize = 21 #迷路の大きさ
blockSize = 25 #ブロックの大きさ
Wall = 1
Path = 0

def MakeMaze(screen):
    mazeMap = [[0 for _ in range(mazeSize)] for _ in range(mazeSize)] #迷路の配列

    #壁で囲う
    for i in range(mazeSize):
        mazeMap[i][0] = Wall
        mazeMap[i][mazeSize - 1] = Wall
        mazeMap[0][i] = Wall
        mazeMap[mazeSize - 1][i] = Wall

    #リストアップ
    list_wall = []
    list_now = []
    for i in range(2, mazeSize - 1, 2):
        for j in range(2, mazeSize - 1, 2):
            list_wall.append((i, j))


    start = random.randrange(len(list_wall))
    start_x, start_y = list_wall[start]

    #壁を伸ばす
    def Extend(x, y):
        if mazeMap[x][y] == Path:
            list_now.append((x, y))
            if (x, y) in list_wall:
                list_wall.remove((x, y))
            mazeMap[x][y] = Wall

            list_extend = []
            if (x + 2, y) not in list_now and x + 2 < mazeSize:
                list_extend.append(0)
            if (x - 2, y) not in list_now and x - 2 >= 0:
                list_extend.append(1)
            if (x, y + 2) not in list_now and y + 2 < mazeSize:
                list_extend.append(2)
            if (x, y - 2) not in list_now and y - 2 >= 0:
                list_extend.append(3)

            if list_extend:
                rnd_extend = random.choice(list_extend)
                if rnd_extend == 0:
                    mazeMap[x + 1][y] = Wall
                    Extend(x + 2, y)
                elif rnd_extend == 1:
                    mazeMap[x - 1][y] = Wall
                    Extend(x - 2, y)
                elif rnd_extend == 2:
                    mazeMap[x][y + 1] = Wall
                    Extend(x, y + 2)
                elif rnd_extend == 3:
                    mazeMap[x][y - 1] = Wall
                    Extend(x, y - 2)
            else:
                list_now.clear()
                if list_wall:
                    nx, ny = random.choice(list_wall)
                    Extend(nx, ny)
        else:
            list_now.clear()
            if list_wall:
                nx, ny = random.choice(list_wall)
                Extend(nx, ny)

    Extend(start_x, start_y)


    #ループを作る
    for i in range(1, mazeSize - 1):
        for j in range(1, mazeSize - 1):
            if mazeMap[i][j] == Path:
                list_wall = []
                if mazeMap[i][j + 1] == Wall: list_wall.append((i, j + 1))
                if mazeMap[i][j - 1] == Wall: list_wall.append((i, j - 1))
                if mazeMap[i + 1][j] == Wall: list_wall.append((i + 1, j))
                if mazeMap[i - 1][j] == Wall: list_wall.append((i - 1, j))
                if len(list_wall) == 3:
                    while True:
                        wx, wy = random.choice(list_wall)
                        if 0 < wx < mazeSize - 1 and 0 < wy < mazeSize - 1:
                            mazeMap[wx][wy] = Path
                            break

    return mazeMap

#迷路描画
def DrawMaze(mazeMap, screen):
    for x in range(mazeSize):
        for y in range(mazeSize):
            if(mazeMap[x][y] == Wall):
                pygame.draw.rect(screen, (128,128,128), (x*blockSize+130, y*blockSize+30, blockSize, blockSize))

