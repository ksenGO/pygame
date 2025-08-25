import pygame
import random
import sys

# 初始化pygame
pygame.init()

# 设置游戏窗口
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
CELL_SIZE = 20
CELL_COUNT_X = WINDOW_WIDTH // CELL_SIZE
CELL_COUNT_Y = WINDOW_HEIGHT // CELL_SIZE

# 定义颜色
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
DARK_GREEN = (0, 155, 0)

class Snake:
    def __init__(self):
        self.body = [(CELL_COUNT_X // 2, CELL_COUNT_Y // 2)]
        self.direction = (1, 0)  # 初始向右移动
        self.grow_pending = False
    
    def move(self):
        # 获取头部位置
        head_x, head_y = self.body[0]
        new_head = (head_x + self.direction[0], head_y + self.direction[1])
        
        # 添加新头部
        self.body.insert(0, new_head)
        
        # 如果不需要增长，移除尾部
        if not self.grow_pending:
            self.body.pop()
        else:
            self.grow_pending = False
    
    def change_direction(self, new_direction):
        # 防止反向移动
        if (new_direction[0] * -1, new_direction[1] * -1) != self.direction:
            self.direction = new_direction
    
    def grow(self):
        self.grow_pending = True
    
    def check_collision(self):
        head_x, head_y = self.body[0]
        
        # 检查边界碰撞
        if (head_x < 0 or head_x >= CELL_COUNT_X or 
            head_y < 0 or head_y >= CELL_COUNT_Y):
            return True
        
        # 检查自身碰撞
        if self.body[0] in self.body[1:]:
            return True
        
        return False
    
    def draw(self, screen):
        for i, segment in enumerate(self.body):
            x, y = segment
            rect = pygame.Rect(x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE)
            if i == 0:  # 蛇头
                pygame.draw.rect(screen, DARK_GREEN, rect)
            else:  # 蛇身
                pygame.draw.rect(screen, GREEN, rect)
            pygame.draw.rect(screen, BLACK, rect, 1)

class Food:
    def __init__(self):
        self.position = self.generate_position()
    
    def generate_position(self):
        x = random.randint(0, CELL_COUNT_X - 1)
        y = random.randint(0, CELL_COUNT_Y - 1)
        return (x, y)
    
    def regenerate(self, snake_body):
        while True:
            self.position = self.generate_position()
            if self.position not in snake_body:
                break
    
    def draw(self, screen):
        x, y = self.position
        rect = pygame.Rect(x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE)
        pygame.draw.rect(screen, RED, rect)

class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("贪吃蛇游戏")
        self.clock = pygame.time.Clock()
        self.snake = Snake()
        self.food = Food()
        self.score = 0
        self.game_over = False
        self.font = pygame.font.Font(None, 36)
    
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            
            if event.type == pygame.KEYDOWN:
                if self.game_over:
                    if event.key == pygame.K_SPACE:
                        self.restart()
                    elif event.key == pygame.K_ESCAPE:
                        return False
                else:
                    if event.key == pygame.K_UP:
                        self.snake.change_direction((0, -1))
                    elif event.key == pygame.K_DOWN:
                        self.snake.change_direction((0, 1))
                    elif event.key == pygame.K_LEFT:
                        self.snake.change_direction((-1, 0))
                    elif event.key == pygame.K_RIGHT:
                        self.snake.change_direction((1, 0))
        
        return True
    
    def update(self):
        if not self.game_over:
            self.snake.move()
            
            # 检查食物碰撞
            if self.snake.body[0] == self.food.position:
                self.snake.grow()
                self.score += 10
                self.food.regenerate(self.snake.body)
            
            # 检查游戏结束
            if self.snake.check_collision():
                self.game_over = True
    
    def draw(self):
        self.screen.fill(BLACK)
        
        if not self.game_over:
            self.snake.draw(self.screen)
            self.food.draw(self.screen)
            
            # 显示分数
            score_text = self.font.render(f"分数: {self.score}", True, WHITE)
            self.screen.blit(score_text, (10, 10))
        else:
            # 游戏结束画面
            game_over_text = self.font.render("游戏结束!", True, WHITE)
            score_text = self.font.render(f"最终分数: {self.score}", True, WHITE)
            restart_text = self.font.render("按空格键重新开始，ESC退出", True, WHITE)
            
            game_over_rect = game_over_text.get_rect(center=(WINDOW_WIDTH//2, WINDOW_HEIGHT//2 - 50))
            score_rect = score_text.get_rect(center=(WINDOW_WIDTH//2, WINDOW_HEIGHT//2))
            restart_rect = restart_text.get_rect(center=(WINDOW_WIDTH//2, WINDOW_HEIGHT//2 + 50))
            
            self.screen.blit(game_over_text, game_over_rect)
            self.screen.blit(score_text, score_rect)
            self.screen.blit(restart_text, restart_rect)
        
        pygame.display.flip()
    
    def restart(self):
        self.snake = Snake()
        self.food = Food()
        self.score = 0
        self.game_over = False
    
    def run(self):
        running = True
        while running:
            running = self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(10)  # 控制游戏速度
        
        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    game = Game()
    game.run()