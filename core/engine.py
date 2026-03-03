from core.vector import Vector2D

class PhysicsEngine:
    def __init__(self):
        self.bodies = []
        self.springs = []
        self.gravity = Vector2D(0, 0.5)
        self.wind = Vector2D(0, 0)

    def add_body(self, body):
        self.bodies.append(body)

    def add_spring(self, spring): 
        self.springs.append(spring)
    
    def set_wind(self, strength_x):
        self.wind.x = strength_x
    
    def update(self):
        for spring in self.springs:
            spring.update()
        for i, body in enumerate(self.bodies):
            if not body.is_static:
                gravity_force = self.gravity * body.mass
                body.apply_force(gravity_force)
                body.apply_force(self.wind)
            body.update()
            for j in range(i + 1, len(self.bodies)):
                self.resolve_collision(body, self.bodies[j])
            self.handle_boundaries(body)
    def resolve_collision(self, b1, b2):
        dist_vec = b1.position - b2.position
        distance = dist_vec.length()
        min_dist = b1.radius + b2.radius
        if distance < min_dist and distance > 0:
            overlap = min_dist - distance
            normal = dist_vec.normalize()
            if not b1.is_static:
                b1.position += normal * (overlap * 0.5)
            if not b2.is_static:
                b2.position -= normal * (overlap * 0.5)
            rel_vel = b1.velocity - b2.velocity
            vel_along_normal = rel_vel.dot(normal)
            if vel_along_normal > 0:
                return
            e = min(b1.restitution, b2.restitution)
            j = -(1 + e) * vel_along_normal
            inv_mass1 = 1 / b1.mass if not b1.is_static else 0
            inv_mass2 = 1 / b2.mass if not b2.is_static else 0
            
            if inv_mass1 + inv_mass2 == 0:
                return
            j /= (inv_mass1 + inv_mass2)
        
            impulse = normal * j
            if not b1.is_static:
                b1.velocity += impulse * inv_mass1
            if not b2.is_static:
                b2.velocity -= impulse * inv_mass2

    def handle_boundaries(self, body):
        WIDTH, HEIGHT = 1000, 700
        if body.position.y + body.radius > HEIGHT:
            body.position.y = HEIGHT - body.radius
            body.velocity.y *= -body.restitution
        elif body.position.y - body.radius < 0:
            body.position.y = body.radius
            body.velocity.y *= -body.restitution
        if body.position.x + body.radius > WIDTH:
            body.position.x = WIDTH - body.radius
            body.velocity.x *= -body.restitution
        elif body.position.x - body.radius < 0:
            body.position.x = body.radius
            body.velocity.x *= -body.restitution
    def cleanup(self):
        WIDTH, HEIGHT = 1000, 700
        MARGIN = 200 
        self.bodies = [
            body for body in self.bodies 
            if (body.is_static or 
                (-MARGIN < body.position.x < WIDTH + MARGIN and 
                 -MARGIN < body.position.y < HEIGHT + MARGIN))
        ]
        body_ids = {id(b) for b in self.bodies}
        self.springs = [
            s for s in self.springs 
            if id(s.body1) in body_ids and id(s.body2) in body_ids
        ]