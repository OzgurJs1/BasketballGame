from core.vector import Vector2D

class Spring:
    def __init__(self, body1, body2, length, stiffness=0.1, damping=0.05):
        self.body1 = body1
        self.body2 = body2
        self.rest_length = length  
        self.stiffness = stiffness 
        self.damping = damping 

    def update(self):
        diff = self.body1.position - self.body2.position
        current_length = diff.length()
        
        if current_length == 0: return
        extension = current_length - self.rest_length
        force_magnitude = self.stiffness * extension
        

        force_dir = diff.normalize()
        spring_force = force_dir * force_magnitude
        relative_velocity = self.body1.velocity - self.body2.velocity
        damping_force = force_dir * (relative_velocity.dot(force_dir) * self.damping)

        total_force = spring_force + damping_force
        self.body1.apply_force(total_force * -1)
        self.body2.apply_force(total_force)