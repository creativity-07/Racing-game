import pygame

def get_creature_graphic(creature_id, color):
    image = pygame.Surface([50, 40])
    image.fill((0,0,0,0)) # Transparent background
    image.set_colorkey((0,0,0,0))
    
    if creature_id == 1:
        pygame.draw.rect(image, color, (0, 10, 50, 30))
        pygame.draw.circle(image, (255, 255, 0), (25, 10), 10)
    elif creature_id == 2:
        pygame.draw.rect(image, color, (10, 10, 30, 30))
        pygame.draw.polygon(image, (255, 255, 0), [(10, 10), (40, 10), (25, 0)])
    elif creature_id == 3:
        pygame.draw.polygon(image, color, [(15, 40), (0, 20), (15, 0), (35, 0), (50, 20), (35, 40)])

    return image

class Car(pygame.sprite.Sprite):
    def __init__(self, x, y, creature_id=1):
        super().__init__()
        self.image = get_creature_graphic(creature_id, (255, 0, 0))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.speed = 5

    def update(self, track_bounds, finish_line):
        old_rect = self.rect.copy()
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT]:
            self.rect.x += self.speed
        if keys[pygame.K_UP]:
            self.rect.y -= self.speed
        if keys[pygame.K_DOWN]:
            self.rect.y += self.speed

        if self.rect.collidelist(track_bounds) != -1:
            self.rect = old_rect

        if self.rect.colliderect(finish_line):
            return "player1"
        return None

class Player2Car(Car):
    def __init__(self, x, y, creature_id=1):
        super().__init__(x, y, creature_id)
        self.image = get_creature_graphic(creature_id, (0, 255, 0))


    def update(self, track_bounds, finish_line):
        old_rect = self.rect.copy()
        keys = pygame.key.get_pressed()
        if keys[pygame.K_a]:
            self.rect.x -= self.speed
        if keys[pygame.K_d]:
            self.rect.x += self.speed
        if keys[pygame.K_w]:
            self.rect.y -= self.speed
        if keys[pygame.K_s]:
            self.rect.y += self.speed

        if self.rect.collidelist(track_bounds) != -1:
            self.rect = old_rect

        if self.rect.colliderect(finish_line):
            return "player2"
        return None

class AICar(Car):
    def __init__(self, x, y, creature_id=1):
        super().__init__(x, y, creature_id)
        self.image = get_creature_graphic(creature_id, (0, 0, 255))

    def update(self, track_bounds, finish_line):
        old_rect = self.rect.copy()
        self.rect.y -= self.speed / 2

        if self.rect.collidelist(track_bounds) != -1:
            self.rect = old_rect
            self.rect.x += self.speed # Turn right

        if self.rect.colliderect(finish_line):
            return "ai"
        return None
