import pygame
from collections import deque
from makeMaze import blockSize, mazeSize
from charactor import Player


class Enemy:
    def __init__(self, x, y, color=(0,255,0), speed=2):
        self.color = color
        self.speed = speed
        self.width = blockSize - 2
        self.height = blockSize - 2
        #迷路座標
        self.x = x
        self.y = y
        #ピクセル座標
        self.px = x * blockSize + 130 + 1
        self.py = y * blockSize + 30 + 1

        self.destination = [x, y]
        self.vector = [0, 0]

    def Move(self, mazeMap, player:Player):
        if abs(self.px - (self.destination[0]*blockSize + 130 + 1)) < 2 and abs(self.py - (self.destination[1]*blockSize + 30 + 1)) < 2:
            self.Dest_change(mazeMap, player)

        # 移動
        self.px += self.vector[0] * self.speed
        self.py += self.vector[1] * self.speed
        self.x = int((self.px - 130) // blockSize)
        self.y = int((self.py - 30) // blockSize)

    def Dest_change(self, mazeMap, player):
        start = (self.x, self.y)
        goal = (player.x, player.y)
        path = self.Bfs(start, goal, mazeMap)
        if len(path) > 1:
            self.destination = path[1]
            dx = path[1][0] - start[0]
            dy = path[1][1] - start[1]
            self.vector = [dx, dy]
        else:
            self.vector = [0, 0]

    # 幅優先探索
    def Bfs(self, start, goal, mazeMap):
        queue = deque([start])
        visited = {start: None}

        while queue:
            current = queue.popleft()
            if current == goal:
                break
            x, y = current
            for dx, dy in [(1,0),(-1,0),(0,1),(0,-1)]:
                nx, ny = x + dx, y + dy
                if 0 <= nx < len(mazeMap) and 0 <= ny < len(mazeMap[0]):
                    if mazeMap[nx][ny] != 1 and (nx, ny) not in visited:
                        visited[(nx, ny)] = current
                        queue.append((nx, ny))

        path = []
        node = goal
        while node is not None:
            path.append(node)
            node = visited.get(node)
        path.reverse()
        return path

    def Draw(self, screen):
        pygame.draw.rect(screen, self.color, (self.px, self.py, self.width, self.height))


#追いかける
class Chaser(Enemy):
    def __init__(self, x, y, color=(255,0,0)):
        super().__init__(x, y, color=color, speed=1.5)



#先回り
class Pincer(Enemy):
    def __init__(self, x, y, color=(0, 128, 255), speed=1.9):
        super().__init__(x, y, color=color, speed=speed)
        self.predict_distance = 2  #nマス先回り

    def Dest_change(self, mazeMap, player: Player):
        start = (self.x, self.y)

        #プレイヤーの位置計算
        target_x = player.x + player.vector[0] * self.predict_distance
        target_y = player.y + player.vector[1] * self.predict_distance
        max_y = mazeSize
        max_x = mazeSize
        target_x = max(0, min(max_x - 1, target_x))
        target_y = max(0, min(max_y - 1, target_y))

        #壁の中ならプレイヤーの現在位置を目標に変更
        if mazeMap[target_x][target_y] == 1:
            goal = (player.x, player.y)
        else:
            goal = (target_x, target_y)

        #幅優先探索
        path = self.Bfs(start, goal, mazeMap)
        if len(path) > 1:
            self.destination = path[1]
            dx = path[1][0] - start[0]
            dy = path[1][1] - start[1]
            self.vector = [dx, dy]
        else:
            self.vector = [0, 0]