from ursina import *
from .cubie import Cubie
import random
import math

class Cube(Entity):
    """Represents a 3x3x3 Rubik's Cube."""
    
    def __init__(self, scale=1.0):
        super().__init__()
        self.scale_val = scale
        self.cubies = []
        self.create_cubies()
    
    def create_cubies(self):
        """Create all 26 cubies (excluding the center core)."""
        for x in range(-1, 2):
            for y in range(-1, 2):
                for z in range(-1, 2):
                    # Skip the center cubie (it's not visible)
                    if x == y == z == 0:
                        continue
                    
                    # Create cubie at position (x, y, z)
                    cubie = Cubie(Vec3(x, y, z), self.scale_val)
                    cubie.parent = self
                    self.cubies.append(cubie)
    
    def get_face_cubies(self, face):
        """Get all cubies that belong to a specific face."""
        if face == 'F':
            return [c for c in self.cubies if c.logical_position.z == 1]
        elif face == 'B':
            return [c for c in self.cubies if c.logical_position.z == -1]
        elif face == 'U':
            return [c for c in self.cubies if c.logical_position.y == 1]
        elif face == 'D':
            return [c for c in self.cubies if c.logical_position.y == -1]
        elif face == 'R':
            return [c for c in self.cubies if c.logical_position.x == 1]
        elif face == 'L':
            return [c for c in self.cubies if c.logical_position.x == -1]
        return []
    
    def rotate_vector_around_axis(self, vector, axis, angle_deg):
        """Rotate a vector around an axis by a given angle in degrees."""
        angle_rad = math.radians(angle_deg)
        cos_theta = math.cos(angle_rad)
        sin_theta = math.sin(angle_rad)
        
        # Normalize the axis
        axis = axis.normalized()
        x, y, z = axis
        
        # Rotation matrix components
        rot_matrix = [
            [cos_theta + x*x*(1-cos_theta), x*y*(1-cos_theta) - z*sin_theta, x*z*(1-cos_theta) + y*sin_theta],
            [y*x*(1-cos_theta) + z*sin_theta, cos_theta + y*y*(1-cos_theta), y*z*(1-cos_theta) - x*sin_theta],
            [z*x*(1-cos_theta) - y*sin_theta, z*y*(1-cos_theta) + x*sin_theta, cos_theta + z*z*(1-cos_theta)]
        ]
        
        # Apply rotation
        new_x = rot_matrix[0][0] * vector.x + rot_matrix[0][1] * vector.y + rot_matrix[0][2] * vector.z
        new_y = rot_matrix[1][0] * vector.x + rot_matrix[1][1] * vector.y + rot_matrix[1][2] * vector.z
        new_z = rot_matrix[2][0] * vector.x + rot_matrix[2][1] * vector.y + rot_matrix[2][2] * vector.z
        
        # Round to nearest integer to avoid floating point precision issues
        return Vec3(round(new_x), round(new_y), round(new_z))
    
    def perform_move(self, move, on_complete=None):
        """Perform a move on the cube."""
        print(f"Performing move: {move}")
        cubies_to_move = self.get_face_cubies(move[0])
        print(f"Selected {len(cubies_to_move)} cubies for move {move}")
        
        if not cubies_to_move:
            print(f"Warning: No cubies selected for move {move}")
            if on_complete:
                on_complete()
            return
            
        face = move[0]
        direction = move[1:] if len(move) > 1 else 'CW'
        
        # Create a pivot at the center of the face being rotated
        pivot = Entity(parent=self)
        
        # Position the pivot at the center of the face being rotated
        if face in ['F', 'B']:
            z = 1 if face == 'F' else -1
            pivot.position = Vec3(0, 0, z) * self.scale_val
            axis = Vec3(0, 0, 1)  # Rotate around Z-axis
        elif face in ['U', 'D']:
            y = 1 if face == 'U' else -1
            pivot.position = Vec3(0, y, 0) * self.scale_val
            axis = Vec3(0, 1, 0)  # Rotate around Y-axis
        elif face in ['R', 'L']:
            x = 1 if face == 'R' else -1
            pivot.position = Vec3(x, 0, 0) * self.scale_val
            axis = Vec3(1, 0, 0)  # Rotate around X-axis
        
        # Determine rotation angle (90 degrees CW or CCW)
        angle = 90 if direction == 'CW' else -90
        
        # For back, down, and left faces, reverse the rotation direction
        if face in ['B', 'D', 'L']:
            angle = -angle
        
        # Parent the cubies to the pivot
        for cubie in cubies_to_move:
            cubie.world_parent = pivot
        
        # Animate the rotation - convert the axis to a tuple before multiplying
        pivot.animate_rotation(
            (axis[0] * angle, axis[1] * angle, axis[2] * angle),
            duration=0.3,
            curve=curve.in_out_quad
        )
        
        def update_state():
            # Update the logical positions of the cubies
            for cubie in cubies_to_move:
                # Update logical position
                relative_pos = cubie.logical_position - (pivot.position / self.scale_val)
                cubie.logical_position = self.rotate_vector_around_axis(
                    relative_pos, 
                    axis, 
                    angle
                ) + (pivot.position / self.scale_val)
                
                # Round to nearest integer to fix floating point errors
                cubie.logical_position = Vec3(
                    round(cubie.logical_position.x),
                    round(cubie.logical_position.y),
                    round(cubie.logical_position.z)
                )
                
                # Update the cubie's visual representation
                cubie.update_face_visibility()
                
                # Reset parent and position
                cubie.world_parent = self
                cubie.position = cubie.logical_position * self.scale_val
            
            # Clean up
            destroy(pivot)
            if on_complete:
                on_complete()
        
        # Schedule the state update after the animation
        invoke(update_state, delay=0.3)
    
    def reset(self):
        """Reset the cube to its initial state."""
        print("Resetting cube to initial state...")
        
        # Destroy all cubies
        for cubie in self.cubies:
            destroy(cubie)
        self.cubies = []
        
        # Recreate all cubies
        self.create_cubies()
        
        # Reset rotation and position
        self.rotation = (0, 0, 0)
        self.position = (0, 0, 0)
        
        print("Cube reset complete")
    
    def scramble(self, moves=20, on_complete=None):
        """Scramble the cube with random moves."""
        print(f"Scrambling cube with {moves} random moves...")
        possible_moves = [
            'FCW', 'FCCW',  # Front
            'BCW', 'BCCW',  # Back
            'UCW', 'UCCW',  # Up
            'DCW', 'DCCW',  # Down
            'RCW', 'RCCW',  # Right
            'LCW', 'LCCW'   # Left
        ]
        
        def do_move(i=0):
            if i >= moves:
                print("Scramble complete!")
                if on_complete:
                    on_complete()
                return
                
            # Choose a random move
            move = random.choice(possible_moves)
            print(f"Move {i+1}/{moves}: {move}")
            
            # Perform the move and schedule the next one
            self.perform_move(move, on_complete=lambda: do_move(i + 1))
        
        # Start the sequence of moves
        do_move()
