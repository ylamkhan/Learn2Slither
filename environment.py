import random

class Environment:
    def __init__(self, size=10):
        self.size = size # Board size: 10 cells by 10 cells [cite: 51]
        self.reset()

    def reset(self):
        self.snake = [(self.size//2, self.size//2), 
                      (self.size//2, self.size//2 + 1), 
                      (self.size//2, self.size//2 + 2)] # Starts with length 3 [cite: 54]
        self.green_apples = []
        self.red_apples = []
        self.game_over = False
        self.spawn_apples(green_count=2, red_count=1) # 2 green, 1 red [cite: 52, 53]
        return self.get_board_state()

    def spawn_apples(self, green_count=0, red_count=0):
        empty_cells = [(x, y) for x in range(self.size) for y in range(self.size) 
                       if (x, y) not in self.snake 
                       and (x, y) not in self.green_apples 
                       and (x, y) not in self.red_apples]
        
        for _ in range(green_count):
            if empty_cells:
                pos = random.choice(empty_cells)
                self.green_apples.append(pos)
                empty_cells.remove(pos)
                
        for _ in range(red_count):
            if empty_cells:
                pos = random.choice(empty_cells)
                self.red_apples.append(pos)
                empty_cells.remove(pos)

    def step(self, action):
        if self.game_over:
            return self.get_board_state(), -100, True

        head_x, head_y = self.snake[0]
        
        # Actions: 0:UP, 1:RIGHT, 2:DOWN, 3:LEFT [cite: 106]
        if action == "UP": head_y -= 1
        elif action == "RIGHT": head_x += 1
        elif action == "DOWN": head_y += 1
        elif action == "LEFT": head_x -= 1

        new_head = (head_x, head_y)

        # Game Over: Hit Wall [cite: 55] or Tail [cite: 56]
        if (head_x < 0 or head_x >= self.size or 
            head_y < 0 or head_y >= self.size or 
            new_head in self.snake[:-1]):
            self.game_over = True
            return self.get_board_state(), -100, True # Big negative reward [cite: 138]

        self.snake.insert(0, new_head)
        reward = -0.1 # Small penalty to encourage finding apples [cite: 137]

        # Eat Green Apple [cite: 57]
        if new_head in self.green_apples:
            self.green_apples.remove(new_head)
            self.spawn_apples(green_count=1)
            reward = 10 # Positive reward [cite: 136]
        # Eat Red Apple [cite: 58]
        elif new_head in self.red_apples:
            self.red_apples.remove(new_head)
            self.snake.pop() # Remove extra tail piece
            self.snake.pop() # Remove normal movement piece
            self.spawn_apples(red_count=1)
            reward = -10 # Negative reward [cite: 135]
            if len(self.snake) == 0: # Length drops to 0 [cite: 59]
                self.game_over = True
                return self.get_board_state(), -100, True
        else:
            self.snake.pop() # Normal movement

        return self.get_board_state(), reward, self.game_over

    def get_board_state(self):
        return {
            "snake": self.snake,
            "green": self.green_apples,
            "red": self.red_apples,
            "size": self.size
        }