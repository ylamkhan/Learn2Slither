class Interpreter:
    @staticmethod
    def extract_state(board):
        snake = board["snake"]
        hx, hy = snake[0]
        size = board["size"]
        
        def look(dx, dy):
            vision = ""
            x, y = hx + dx, hy + dy
            while 0 <= x < size and 0 <= y < size:
                pos = (x, y)
                if pos in snake: vision += "S" # Snake body segment [cite: 94]
                elif pos in board["green"]: vision += "G" # Green apple [cite: 95]
                elif pos in board["red"]: vision += "R" # Red apple [cite: 97]
                else: vision += "0" # Empty space [cite: 98]
                x += dx
                y += dy
            return vision + "W" # Cap with Wall [cite: 92]

        # Subject asks for vision in 4 directions [cite: 80]
        up = look(0, -1)
        down = look(0, 1)
        left = look(-1, 0)
        right = look(1, 0)
        
        # Format string as internal key for the Agent
        state_key = f"{up},{down},{left},{right}"
        return state_key, up, down, left, right

    @staticmethod
    def print_terminal_vision(up, down, left, right):
        # Displays the cross-shaped vision in the terminal [cite: 81-87]
        print("\nVision:")
        for char in reversed(up[:-1]): print(f"  {char}  ")
        print(f"{left[::-1]}H{right}")
        for char in down[:-1]: print(f"  {char}  ")
        print()