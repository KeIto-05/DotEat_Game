import sys
import pygame
from pygame.locals import *
import makeMaze
import charactor
import enemy
from makeMaze import blockSize, mazeSize
import random

clock = pygame.time.Clock()
SCREEN_SIZE = (800, 600)

def main():
    # Pygameの初期化
    pygame.init()  
    screen = pygame.display.set_mode(SCREEN_SIZE)
    pygame.display.set_caption("DotEat") 
    screen.fill((0, 0, 0))
    font = pygame.font.Font(None, 72)

    def reset_game():
        #迷路生成
        mazeMap = makeMaze.MakeMaze(screen)
        end = 7
        #キャラ配置
        player = charactor.Player(1, 1)
        chaser = enemy.Chaser(mazeSize-2, mazeSize-2)
        pincer = enemy.Pincer(mazeSize-2, 1)

        #通路のリスト
        path_list = []
        for x in range(len(mazeMap)):
            for y in range(len(mazeMap[0])):
                if mazeMap[x][y] == 0 and [x, y] != [player.x, player.y]:
                    path_list.append([x, y])             
        #アイテム配置
        num_items = min(end, len(path_list))
        item_positions = random.sample(path_list, num_items)
        items = [charactor.Item(x, y) for x, y in item_positions]
        
        return mazeMap, player, chaser, pincer, items, end

    mazeMap, player, chaser, pincer, items, end = reset_game()


    while True:
        clock.tick(60)  # 60FPS

        #ゲームオーバー
        if end == -1:
            text = font.render("GAME OVER", True, (255, 0, 0))
            text_rect = text.get_rect(center=(SCREEN_SIZE[0]//2, SCREEN_SIZE[1]//2))
            screen.blit(text, text_rect)

        #クリア
        elif end == 0:
            text = font.render("GAME CLEAR", True, (255, 255, 255))
            text_rect = text.get_rect(center=(SCREEN_SIZE[0]//2, SCREEN_SIZE[1]//2))
            screen.blit(text, text_rect)

        #通常
        else :
            #キャラ移動
            player.Move(mazeMap)
            chaser.Move(mazeMap, player)
            pincer.Move(mazeMap, player)

            #画面描画
            screen.fill((0, 0, 0))
            makeMaze.DrawMaze(mazeMap, screen)
            player.Draw(screen)
            chaser.Draw(screen)
            pincer.Draw(screen)
            for i in items:
                i.Draw(screen)
            
            #終了判定
            player_rect = pygame.Rect(player.px, player.py, player.width, player.height)
            chaser_rect = pygame.Rect(chaser.px, chaser.py, chaser.width, chaser.height)
            pincer_rect = pygame.Rect(pincer.px, pincer.py, pincer.width, pincer.height)
            for i in items:
                end -= i.CheckCollision(player)

            if player_rect.colliderect(chaser_rect) or player_rect.colliderect(pincer_rect):
                end = -1

        # 画面を更新
        pygame.display.flip()  

        # イベント処理
        for event in pygame.event.get():
            # 閉じるボタンが押されたら終了
            if event.type == QUIT:  
                pygame.quit()  
                sys.exit()
            elif event.type == KEYDOWN:
                if event.key == K_RETURN:
                    #エンターでリセット
                    mazeMap, player, chaser, pincer, items, end = reset_game()



if __name__ == "__main__":
    main()