import pygame

class GameDisplay:
    def __init__(self, size=10, cell_size=40):
        pygame.init()
        self.size = size
        self.cell_size = cell_size
        self.screen = pygame.display.set_mode((size * cell_size, size * cell_size))
        pygame.display.set_caption("Learn2Slither") #[cite: 67, 71]

    def draw(self, board):
        self.screen.fill((240, 240, 240)) # Background
        
        # Draw grid lines
        for x in range(0, self.size * self.cell_size, self.cell_size):
            pygame.draw.line(self.screen, (200, 200, 200), (x, 0), (x, self.size * self.cell_size))
        for y in range(0, self.size * self.cell_size, self.cell_size):
            pygame.draw.line(self.screen, (200, 200, 200), (0, y), (self.size * self.cell_size, y))

        # Draw Green Apples [cite: 68]
        for ax, ay in board["green"]:
            pygame.draw.rect(self.screen, (0, 255, 0), (ax*self.cell_size, ay*self.cell_size, self.cell_size, self.cell_size))
            
        # Draw Red Apples [cite: 69]
        for rx, ry in board["red"]:
            pygame.draw.rect(self.screen, (255, 0, 0), (rx*self.cell_size, ry*self.cell_size, self.cell_size, self.cell_size))

        # Draw Snake (Blue) [cite: 70]
        for sx, sy in board["snake"]:
            pygame.draw.rect(self.screen, (0, 0, 255), (sx*self.cell_size, sy*self.cell_size, self.cell_size, self.cell_size))

        pygame.display.flip()

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
        return True