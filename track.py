import pygame

class Track:
    def __init__(self, theme):
        self.theme = theme
        self.track_color = (128, 128, 128)
        self.background_color = (0, 128, 0) # Default green
        self.decorations = []

        if theme == "desert":
            self.background_color = (194, 178, 128) # Sandy color
            self.track_color = (153, 132, 86)
            # Add some cacti
            self.decorations.append(pygame.Rect(50, 50, 20, 40))
            self.decorations.append(pygame.Rect(750, 400, 20, 60))
            self.decorations.append(pygame.Rect(200, 500, 30, 50))


        self.track_outer = pygame.Rect(100, 100, 600, 400)
        self.track_inner = pygame.Rect(150, 150, 500, 300)
        self.finish_line = pygame.Rect(100, 200, 10, 100)
        self.bounds = [
            pygame.Rect(100, 100, 600, 5), # Top outer
            pygame.Rect(100, 495, 600, 5), # Bottom outer
            pygame.Rect(100, 100, 5, 400), # Left outer
            pygame.Rect(695, 100, 5, 400), # Right outer
            pygame.Rect(150, 150, 500, 5), # Top inner
            pygame.Rect(150, 445, 500, 5), # Bottom inner
            pygame.Rect(150, 150, 5, 300), # Left inner
            pygame.Rect(645, 150, 5, 300), # Right inner
        ]

    def draw(self, win):
        win.fill(self.background_color)
        pygame.draw.rect(win, self.track_color, self.track_outer)
        pygame.draw.rect(win, self.background_color, self.track_inner)
        pygame.draw.rect(win, (255, 255, 255), self.finish_line)

        # Draw decorations
        for dec in self.decorations:
            pygame.draw.rect(win, (0, 100, 0), dec) # Green cacti
