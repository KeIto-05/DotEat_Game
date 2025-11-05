import pygame
from makeMaze import mazeSize, Wall, blockSize

class Player:
    def __init__(self, x, y, color=(255,255,0)):
        self.width = blockSize - 2
        self.height = blockSize - 2
        #迷路座標
        self.x = x 
        self.y = y
        #ピクセル座標
        self.px = x * blockSize + 130 + 1
        self.py = y * blockSize + 30 + 1
        self.color = color
        self.speed = 2
        self.dx = 0
        self.dy = 0
        self.vector = [0, 0]
        self.new_vector = [0, 0]

    def Move(self, mazeMap):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_UP] and self.vector[1] != 1:
            self.new_vector = [0, -1]
        elif keys[pygame.K_DOWN] and self.vector[1] != -1:
            self.new_vector = [0, 1]
        elif keys[pygame.K_LEFT] and self.vector[0] != 1:
            self.new_vector = [-1, 0]
        elif keys[pygame.K_RIGHT] and self.vector[0] != -1:
            self.new_vector = [1, 0]

        #曲がりたい
        next_px = self.px + self.new_vector[0] * self.speed
        next_py = self.py + self.new_vector[1] * self.speed
        if not self.CollisionCheck(mazeMap, next_px, next_py):
            self.vector = self.new_vector

        #移動
        #前が壁なら止まる
        if not self.CollisionCheck(mazeMap, self.px + self.vector[0] * self.speed, self.py + self.vector[1] * self.speed):
            self.px = self.px + self.vector[0] * self.speed
            self.py = self.py + self.vector[1] * self.speed
            self.x = int((self.px - 130) // blockSize)
            self.y = int((self.py - 30) // blockSize)

    #衝突判定
    def CollisionCheck(self, mazeMap, next_px, next_py):
        left = next_px
        right = next_px + self.width - 1
        top = next_py
        bottom = next_py + self.height - 1
        cell_left = int((left - 130) // blockSize)
        cell_right = int((right - 130) // blockSize)
        cell_top = int((top - 30) // blockSize)
        cell_bottom = int((bottom - 30) // blockSize)

        collision = False
        for cx in range(cell_left, cell_right + 1):
            for cy in range(cell_top, cell_bottom + 1):
                if 0 <= cx < mazeSize and 0 <= cy < mazeSize:
                    if mazeMap[cx][cy] == Wall:
                        collision = True
        
        return collision


    def PlayerPosi(self):
        posi = [self.x, self.y]
        return posi
    
    def PlayerVec(self):
        return self.vector

    def Draw(self, screen):
        pygame.draw.rect(screen, self.color, (self.px, self.py, self.width, self.height))


class Item:
    def __init__(self, x, y, color=(255, 255, 0), score=10):
        #迷路座標
        self.x = x  
        self.y = y
        #ピクセル座標
        self.px = x * blockSize + 130 + blockSize/4
        self.py = y * blockSize + 30 + blockSize/4
        #サイズ
        self.width = blockSize / 2
        self.height = blockSize / 2
        self.color = color
        #回収判定
        self.collected = False  

    def Draw(self, screen):
        if not self.collected:
            pygame.draw.rect(screen, self.color, (self.px, self.py, self.width, self.height))

    #プレイヤーと接触したら回収
    def CheckCollision(self, player):
        if self.collected:
            return 0
        player_rect = pygame.Rect(player.px, player.py, player.width, player.height)
        item_rect = pygame.Rect(self.px, self.py, self.width, self.height)
        if player_rect.colliderect(item_rect):
            self.collected = True
            return 1
        return 0