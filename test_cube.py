from ursina import *

def main():
    app = Ursina()
    
    # Basic window setup
    window.title = '3D Cube Test'
    window.borderless = False
    window.exit_button.visible = False
    window.fps_counter.enabled = True
    
    # Set background color
    window.color = color.light_gray
    
    # Simple camera setup
    camera.position = (0, 0, -10)
    camera.look_at((0, 0, 0))
    
    # Add a simple cube
    test_cube = Entity(
        model='cube',
        color=color.red,
        scale=2,
        position=(0, 0, 0)
    )
    
    # Add some text
    Text(
        text="Can you see a red cube?",
        position=(0, 0.4),
        origin=(0, 0),
        scale=2,
        color=color.black
    )
    
    # Add help text
    Text(
        text="ESC to quit",
        position=(0, -0.4),
        origin=(0, 0),
        scale=1,
        color=color.black
    )
    
    app.run()

if __name__ == "__main__":
    main()
