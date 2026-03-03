import pygame
from core.vector import Vector2D

class Renderer:
    def __init__(self, screen):
        self.screen = screen
        self.COLOR_BG = (20, 20, 25)
        self.COLOR_GRID = (40, 40, 45)
        self.COLOR_SPRING = (100, 150, 255)
        self.COLOR_TRAJECTORY = (200, 200, 200)

    def render(self, engine):
        self.screen.fill(self.COLOR_BG)
        self.draw_grid()
        for spring in engine.springs:
            pygame.draw.line(
                self.screen,
                self.COLOR_SPRING,
                (int(spring.body1.position.x), int(spring.body1.position.y)),
                (int(spring.body2.position.x), int(spring.body2.position.y)),
                2 
            )

        for body in engine.bodies:
            pygame.draw.circle(
                self.screen, 
                body.color, 
                (int(body.position.x), int(body.position.y)), 
                body.radius
            )
            
            if body.is_static:
                pygame.draw.circle(
                    self.screen, 
                    (255, 255, 255), 
                    (int(body.position.x), int(body.position.y)), 
                    body.radius,
                    2
                )

    def draw_trajectory(self, start_pos, velocity, engine, steps=30):
        curr_pos = Vector2D(start_pos.x, start_pos.y)
        curr_vel = Vector2D(velocity.x, velocity.y)
        
        for _ in range(steps):
            accel = engine.gravity + engine.wind
            
            curr_vel += accel
            curr_pos += curr_vel
            
            pygame.draw.circle(self.screen, self.COLOR_TRAJECTORY, (int(curr_pos.x), int(curr_pos.y)), 2)

    def draw_grid(self):
        for x in range(0, 1000, 50):
            pygame.draw.line(self.screen, self.COLOR_GRID, (x, 0), (x, 700))
        for y in range(0, 700, 50):
            pygame.draw.line(self.screen, self.COLOR_GRID, (0, y), (1000, y))