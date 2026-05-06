import pygame
import math
import time

COLOR_MAP = {
    'RED': (255, 0, 0),
    'GREEN': (0, 255, 0),
    'BLUE': (0, 0, 255),
    'BLACK': (0, 0, 0),
    'WHITE': (255, 255, 255),
    'YELLOW': (255, 255, 0),
    'CYAN': (0, 255, 255),
    'MAGENTA': (255, 0, 255),
    'GRAY': (128, 128, 128),
    'ORANGE': (255, 165, 0)
}

class Renderer:
    def __init__(self, width=800, height=600):
        pygame.init()
        self.width = width
        self.height = height
        self.screen = pygame.display.set_mode((width, height))
        pygame.display.set_caption("SensiPath DSL")
        self.screen.fill((255, 255, 255)) # Default white background
        
        self.x = width // 2
        self.y = height // 2
        self.angle = 0 # 0 degrees is right (East)
        self.pen_color = (0, 0, 0)
        
        pygame.display.flip()

    def _pump_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit(0)

    def set_color(self, color_name: str):
        if color_name in COLOR_MAP:
            self.pen_color = COLOR_MAP[color_name]

    def set_pos(self, x: float, y: float):
        self.x = x
        self.y = y

    def turn(self, angle: float):
        self.angle = (self.angle + angle) % 360

    def move(self, distance: float):
        rad = math.radians(self.angle)
        new_x = self.x + distance * math.cos(rad)
        new_y = self.y + distance * math.sin(rad)
        
        pygame.draw.line(self.screen, self.pen_color, (self.x, self.y), (new_x, new_y), 2)
        self.x = new_x
        self.y = new_y
        
        self._pump_events()
        pygame.display.flip()
        # Sleep a little bit for animation effect
        time.sleep(0.01)

    def draw_rect(self, x1, y1, x2, y2):
        w = abs(x2 - x1)
        h = abs(y2 - y1)
        pygame.draw.rect(self.screen, self.pen_color, (min(x1, x2), min(y1, y2), w, h), 2)
        self._pump_events()
        pygame.display.flip()

    def is_on_color(self, color_name: str) -> bool:
        if color_name not in COLOR_MAP:
            return False
            
        target_color = COLOR_MAP[color_name]
        
        # Look 3 pixels ahead to avoid reading the turtle's own newly drawn trail
        rad = math.radians(self.angle)
        check_x = int(self.x + 3 * math.cos(rad))
        check_y = int(self.y + 3 * math.sin(rad))
        
        # Check bounds
        if 0 <= check_x < self.width and 0 <= check_y < self.height:
            pixel_color = self.screen.get_at((check_x, check_y))
            # Pygame color is RGBA, target is RGB
            return (pixel_color[0], pixel_color[1], pixel_color[2]) == target_color
        return False

    def wait_for_close(self):
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
        pygame.quit()
