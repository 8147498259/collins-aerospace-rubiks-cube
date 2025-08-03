from ursina import *

class Cubie(Entity):
    # Standard Rubik's cube colors
    COLORS = {
        'F': color.red,      # Front
        'B': color.orange,   # Back
        'U': color.white,    # Up
        'D': color.yellow,   # Down
        'R': color.green,    # Right
        'L': color.blue      # Left
    }
    
    def __init__(self, position, scale=1.0):
        super().__init__()
        self.scale_val = scale
        self.logical_position = position  # Track the cubie's position in the cube
        self.position = position * scale
        self.scale = scale * 0.9  # Slightly smaller to create gaps
        self.faces = {}
        self.create_faces()
    
    def create_faces(self):
        """Create colored faces for the cubie based on its position."""
        # Face offsets (normal vectors * 0.5)
        face_offsets = {
            'F': (0, 0, 0.5), 'B': (0, 0, -0.5),
            'U': (0, 0.5, 0), 'D': (0, -0.5, 0),
            'R': (0.5, 0, 0), 'L': (-0.5, 0, 0)
        }
        
        # Create all faces initially but only show the ones that should be visible
        for face, offset in face_offsets.items():
            # Create the colored face
            face_entity = Entity(
                parent=self,
                model='quad',
                color=self.COLORS[face],
                position=offset,
                scale=(0.95, 0.95, 0.95),  # Slightly smaller than the cubie
                double_sided=True
            )
            
            # Rotate the face to the correct orientation
            if face == 'F':
                face_entity.rotation = (0, 0, 0)
            elif face == 'B':
                face_entity.rotation = (0, 180, 0)
            elif face == 'U':
                face_entity.rotation = (90, 0, 0)
            elif face == 'D':
                face_entity.rotation = (-90, 0, 0)
            elif face == 'R':
                face_entity.rotation = (0, 90, 0)
            elif face == 'L':
                face_entity.rotation = (0, -90, 0)
            
            # Add a black border around the face
            border = Entity(
                parent=face_entity,
                model='quad',
                color=color.black,
                scale=1.05,  # Slightly larger than the face
                z=-0.01  # Slightly behind the face
            )
            
            self.faces[face] = face_entity
        
        # Initially update face visibility
        self.update_face_visibility()
    
    def update_face_visibility(self):
        """Update which faces should be visible based on the cubie's position."""
        x, y, z = self.logical_position
        
        # Determine which faces should be visible
        visible_faces = set()
        
        # Front and back faces
        if z == 1:
            visible_faces.add('F')
        elif z == -1:
            visible_faces.add('B')
            
        # Up and down faces
        if y == 1:
            visible_faces.add('U')
        elif y == -1:
            visible_faces.add('D')
            
        # Right and left faces
        if x == 1:
            visible_faces.add('R')
        elif x == -1:
            visible_faces.add('L')
        
        # Update visibility
        for face, entity in self.faces.items():
            entity.enabled = (face in visible_faces)