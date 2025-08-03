from ursina import *
from core.cube import Cube

class RubiksCubeApp(Ursina):
    """Main application class for the Rubik's Cube Solver."""
    
    def __init__(self):
        super().__init__()
        print("Initializing Rubik's Cube Solver...")
        self.setup_window()
        self.setup_scene()
        self.setup_cube()
        self.setup_ui()
        print("Application initialized successfully.")
        
    def setup_window(self):
        """Configure the application window."""
        print("Setting up window...")
        window.title = 'Rubik\'s Cube Solver'
        window.borderless = False
        window.exit_button.visible = False
        window.fps_counter.enabled = True
        
        # Disable vsync for better performance
        window.vsync = False
        
    def setup_scene(self):
        """Set up the 3D scene."""
        print("Setting up scene...")
        
        # Set background color to dark gray for better contrast
        scene.background = color.rgb(40, 40, 50)
        
        # Set up lighting
        DirectionalLight(parent=scene, y=2, z=3, shadows=False, color=color.white * 0.8)
        DirectionalLight(parent=scene, y=2, z=-3, shadows=False, color=color.white * 0.8)
        AmbientLight(color=color.rgba(200, 200, 210, 0.2))
        
        # Set up camera
        camera.position = (6, 6, -8)
        camera.look_at((0, 0, 0))
        camera.fov = 30
        
        # Add mouse controls for camera
        self.editor_camera = EditorCamera(rotation_speed=200, pan_speed=(1, 1))
        
        # Add a reference to the camera for later use
        self.main_camera = camera
        
        # Set up grid
        grid = Entity(
            model=Grid(20, 20), 
            scale=20, 
            color=color.rgba(100, 100, 100, 40), 
            rotation_x=90,
            z=1  # Ensure it's behind the cube
        )
        
    def setup_cube(self):
        """Initialize the Rubik's Cube."""
        print("Creating Rubik's Cube...")
        self.cube = Cube(scale=1.5)  
        self.cube.position = (0, 0, 0)
        self.cube.rotation = (20, 40, 0)
        print("Cube created successfully")
        
        # Add a small delay before starting any animations
        invoke(self.start_animation, delay=1.0)
    
    def start_animation(self):
        """Start the cube animation after a short delay."""
        print("Starting cube animation...")
        # Start with a simple rotation to test visibility
        self.cube.animate_rotation((0, 360, 0), duration=10, curve=curve.linear, loop=True)
        
    def setup_ui(self):
        """Set up the user interface."""
        print("Setting up UI...")
        
        # Scramble button
        def on_scramble_click():
            print("Scrambling cube...")
            self.cube.scramble(20)
            
        self.scramble_btn = Button(
            text='Scramble',
            color=color.azure,
            scale=(0.2, 0.05),
            position=(-0.7, 0.4),
            on_click=on_scramble_click
        )
        
        # Reset button
        def on_reset_click():
            print("Resetting cube...")
            self.cube.reset()
            
        self.reset_btn = Button(
            text='Reset',
            color=color.red,
            scale=(0.2, 0.05),
            position=(-0.7, 0.3),
            on_click=on_reset_click
        )
        
        # Add face rotation buttons
        faces = ['F', 'B', 'U', 'D', 'R', 'L']
        for i, face in enumerate(faces):
            Button(
                text=f'Rotate {face}',
                color=color.light_gray,
                scale=(0.15, 0.05),
                position=(-0.8 + (i%3)*0.3, 0.2 - (i//3)*0.1),
                on_click=Func(self.cube.perform_move, f"{face}CW")
            )
        
        # Add help text
        Text(
            text='Drag to rotate view | Scroll to zoom | Right-click to pan | ESC to quit',
            position=(0, -0.45),
            origin=(0, 0.5),
            scale=0.7,
            color=color.white
        )
        
        print("UI setup complete.")
        
    def reset_view(self):
        """Reset the camera view to the default position."""
        self.main_camera.position = (6, 6, -8)
        self.main_camera.look_at((0, 0, 0))
        self.main_camera.rotation = (0, 0, 0)
        self.cube.rotation = (20, 40, 0)
        self.cube.position = (0, 0, 0)  # Ensure cube is centered

def main():
    """Entry point of the application."""
    print("Starting Rubik's Cube Solver...")
    app = RubiksCubeApp()
    app.run()

if __name__ == "__main__":
    main()