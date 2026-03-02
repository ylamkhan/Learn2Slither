class Interpreter:
    @staticmethod
    def extract_state(board):
        snake = board["snake"]
        if not snake: return "DEAD", "W", "W", "W", "W"
        hx, hy = snake[0]
        size = board["size"]
        
        # --- 1. Line of Sight Vision (Your existing 3-bit logic) ---
        def get_dir_data(dx, dy):
            nx, ny = hx + dx, hy + dy
            danger = "1" if (nx < 0 or nx >= size or ny < 0 or ny >= size or (nx, ny) in snake) else "0"
            green = "1" if any((hx+dx*i == ax and hy+dy*i == ay) for i in range(1, size) for ax, ay in board["green"]) else "0"
            red = "1" if any((hx+dx*i == rx and hy+dy*i == ry) for i in range(1, size) for rx, ry in board["red"]) else "0"
            return f"{danger}{green}{red}"

        up, down, left, right = get_dir_data(0,-1), get_dir_data(0,1), get_dir_data(-1,0), get_dir_data(1,0)

        # --- 2. Quadrant Logic (The "Compass") ---
        # Tells the snake generally where the nearest green apple is
        if board["green"]:
            ax, ay = board["green"][0]
            rel_x = "1" if ax > hx else "0" # Right
            rel_y = "1" if ay > hy else "0" # Down
            quadrant = f"{rel_x}{rel_y}"
        else:
            quadrant = "00"

        # New State Key includes Line of Sight + General Direction
        state_key = f"{up}|{down}|{left}|{right}|{quadrant}"
        return state_key, up, down, left, right

        # Get simplified 3-bit data for each direction
        up = get_dir_data(0, -1)
        down = get_dir_data(0, 1)
        left = get_dir_data(-1, 0)
        right = get_dir_data(1, 0)
        
        # State is now much smaller (e.g., "010,000,100,001")
        # This allows the Q-Table to learn 100x faster.
        return f"{up}|{down}|{left}|{right}", up, down, left, right

    @staticmethod
    def print_terminal_vision(up, down, left, right):
        # Displays the cross-shaped vision in the terminal [cite: 81-87]
        print("\nVision:")
        for char in reversed(up[:-1]): print(f"  {char}  ")
        print(f"{left[::-1]}H{right}")
        for char in down[:-1]: print(f"  {char}  ")
        print()