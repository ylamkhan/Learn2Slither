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
            return self.get_board_state(), -1000, True

        head_x, head_y = self.snake[0]
        
        # Calculate distance to nearest green apple BEFORE moving
        def get_dist_to_nearest():
            if not self.green_apples: return 0
            return min(abs(head_x - ax) + abs(head_y - ay) for ax, ay in self.green_apples)

        dist_before = get_dist_to_nearest()

        # Execute Movement
        if action == "UP": head_y -= 1
        elif action == "RIGHT": head_x += 1
        elif action == "DOWN": head_y += 1
        elif action == "LEFT": head_x -= 1

        new_head = (head_x, head_y)

        # Collision Check
        if (head_x < 0 or head_x >= self.size or 
            head_y < 0 or head_y >= self.size or 
            new_head in self.snake):
            self.game_over = True
            return self.get_board_state(), -1000, True

        self.snake.insert(0, new_head)
        
        # Calculate distance AFTER moving
        dist_after = get_dist_to_nearest()

        # --- REWARD SHAPING ---
        reward = -0.5 # Base penalty for living
        
        # Distance Bonus: Break the infinite loop!
        if dist_after < dist_before:
            reward += 5 # Reward for getting closer
        else:
            reward -= 5 # Penalty for moving away or looping

        # Apple Rewards
        if new_head in self.green_apples:
            self.green_apples.remove(new_head)
            self.spawn_apples(green_count=1)
            reward = 500 # Massive reward for eating
        elif new_head in self.red_apples:
            self.red_apples.remove(new_head)
            if len(self.snake) > 0: self.snake.pop()
            if len(self.snake) > 0: self.snake.pop()
            self.spawn_apples(red_count=1)
            reward = -100
            if len(self.snake) == 0:
                self.game_over = True
                return self.get_board_state(), -1000, True
        else:
            self.snake.pop()

        return self.get_board_state(), reward, self.game_over

    def get_board_state(self):
        return {
            "snake": self.snake,
            "green": self.green_apples,
            "red": self.red_apples,
            "size": self.size
        }