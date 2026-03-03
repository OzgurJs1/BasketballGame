from .vector import Vector2D

class Body:
    def __init__(self, x, y, mass=1.0, radius=20, color=(0,255,200), is_static=False):
        self.position = Vector2D(x, y)
        self.velocity = Vector2D(0, 0)
        self.acceleration = Vector2D(0, 0)

        self.mass = mass
        self.radius = radius
        self.color = color
        self.is_static = is_static

        self.restitution = 0.8
        self.friction = 0.99
        
        self.passed_upper_gate = False
        self.is_launched = False 

    def apply_force(self, force: Vector2D):
        if self.is_static:
            return

        force_mass = force / self.mass
        self.acceleration += force_mass
    
    def update(self, dt=1.0):
        if self.is_static: return
        
        # 1. Hızı güncelle
        self.velocity += self.acceleration * dt
        max_speed = 35.0 
        if self.velocity.length() > max_speed:
            self.velocity = self.velocity.normalize() * max_speed
        self.position += self.velocity * dt
        self.velocity *= self.friction
        self.acceleration = Vector2D(0, 0)
    
    def __repr__(self):
        type_str = "Static" if self.is_static else "Dynamic"
        return f"Body({type_str}, Pos={self.position}, mass={self.mass})"