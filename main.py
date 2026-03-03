import pygame
import sys
import random
from core.vector import Vector2D
from core.body import Body
from core.spring import Spring
from core.engine import PhysicsEngine
from ui.renderer import Renderer

def main():
    pygame.init()
    WIDTH, HEIGHT = 1000, 700
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Physics Basketball 2026")
    clock = pygame.time.Clock()

    engine = PhysicsEngine()
    renderer = Renderer(screen)

    score = 0
    basket_timer = 0
    pygame.font.init()
    font_score = pygame.font.SysFont("Consolas", 40, bold=True)
    font_basket = pygame.font.SysFont("Arial", 80, bold=True)
    basket_text_surf = font_basket.render("BASKET!", True, (50, 255, 50))

    def create_hoop(engine, old_bodies=None):
        if old_bodies:
            for b in old_bodies:
                if b in engine.bodies: engine.bodies.remove(b)
        
        hx = random.randint(650, 850)
        hy = random.randint(200, 450)
        panya = Body(hx + 80, hy - 80, mass=100, radius=50, color=(80, 80, 80), is_static=True)
        rim_l = Body(hx - 40, hy, mass=100, radius=6, color=(255, 0, 0), is_static=True)
        rim_r = Body(hx + 40, hy, mass=100, radius=6, color=(255, 0, 0), is_static=True)
        
        engine.add_body(panya)
        engine.add_body(rim_l)
        engine.add_body(rim_r)
        
        return hx, hy, [panya, rim_l, rim_r]

    hoop_x, hoop_y, hoop_parts = create_hoop(engine)

    selected_body = None
    drag_spring = None
    launch_force_multiplier = 0.5

    running = True
    while running:
        mx, my = pygame.mouse.get_pos()
        mouse_pos = Vector2D(mx, my)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if mx < 400:
                    new_ball = Body(mx, my, mass=1.5, radius=20, color=(255, 100, 0))
                    engine.add_body(new_ball)
            
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 3:
                for body in engine.bodies:
                    dist = (body.position - mouse_pos).length()
                    if dist < body.radius and not body.is_static:
                        selected_body = body
                        mouse_anchor = Body(body.position.x, body.position.y, is_static=True)
                        drag_spring = Spring(mouse_anchor, selected_body, length=0, stiffness=0.2, damping=0.1)
                        engine.add_spring(drag_spring)
                        break

            if event.type == pygame.MOUSEBUTTONUP and event.button == 3:
                if drag_spring:
                    launch_vel = (selected_body.position - mouse_pos) * launch_force_multiplier
                    selected_body.velocity = launch_vel
                    selected_body.is_launched = True 
                    if drag_spring in engine.springs:
                        engine.springs.remove(drag_spring)
                selected_body = None
                drag_spring = None

        if drag_spring:
            drag_spring.body1.position = mouse_pos

        engine.update()
        engine.cleanup() 

        for body in engine.bodies:
            if not body.is_static and not hasattr(body, 'scored') and getattr(body, 'is_launched', False):
                l_lim, r_lim = hoop_x - 45, hoop_x + 45
                
                if l_lim < body.position.x < r_lim and hoop_y + 10 < body.position.y < hoop_y + 40:
                    if body.velocity.y < 0: body.is_invalid = True

                if l_lim < body.position.x < r_lim and hoop_y - 80 < body.position.y < hoop_y - 40:
                    if not getattr(body, 'is_invalid', False): body.passed_upper_gate = True
                if l_lim < body.position.x < r_lim and hoop_y - 5 < body.position.y < hoop_y + 15:
                    if (body.velocity.y > 0 and 
                        getattr(body, 'passed_upper_gate', False) and 
                        not getattr(body, 'is_invalid', False)):
                        
                        score += 1
                        body.scored = True
                        basket_timer = 60
                        engine.bodies = [b for b in engine.bodies if b.is_static]
                        engine.springs = []
                        hoop_x, hoop_y, hoop_parts = create_hoop(engine, hoop_parts)
                        break

        renderer.render(engine)
        screen.blit(font_score.render(f"SCORE: {score}", True, (255, 255, 255)), (40, 40))
        if basket_timer > 0:
            rect = basket_text_surf.get_rect(center=(WIDTH//2, 150))
            screen.blit(basket_text_surf, rect)
            basket_timer -= 1
    
        if drag_spring and selected_body:
            prediction_vel = (selected_body.position - mouse_pos) * launch_force_multiplier
            renderer.draw_trajectory(selected_body.position, prediction_vel, engine)
        
        pygame.display.flip()
        clock.tick(60)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()