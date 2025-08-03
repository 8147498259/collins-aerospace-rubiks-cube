from ursina import *
from .button import ActionButton

class ControlPanel(Entity):
    """UI panel containing controls for the Rubik's Cube."""
    
    def __init__(self, cube, **kwargs):
        super().__init__(
            parent=camera.ui,
            model='quad',
            scale=(1, 0.2),
            position=(0, -0.4),
            color=color.rgba(0, 0, 0, 100)
        )
        
        self.cube = cube
        self.buttons = []
        self.move_count = 0
        self.timer = 0
        self.timer_running = False
        
        # Create buttons
        self._create_buttons()
        self._create_status_display()
        
    def _create_buttons(self):
        """Create control buttons."""
        button_data = [
            {'text': 'Scramble', 'color': color.azure, 'position': (-0.6, 0), 'action': self.on_scramble},
            {'text': 'Solve', 'color': color.green, 'position': (-0.2, 0), 'action': self.on_solve},
            {'text': 'Reset', 'color': color.red, 'position': (0.2, 0), 'action': self.on_reset},
            {'text': 'Step', 'color': color.yellow, 'position': (0.6, 0), 'action': self.on_step}
        ]
        
        for data in button_data:
            btn = ActionButton(
                text=data['text'],
                color=data['color'],
                position=data['position']
            )
            btn.on_click_action = data['action']
            self.buttons.append(btn)
    
    def _create_status_display(self):
        """Create status display elements."""
        # Move counter
        self.move_counter = Text(
            text=f"Moves: {self.move_count}",
            position=(-0.9, 0.4),
            origin=(-0.5, 0.5),
            scale=1.5
        )
        
        # Timer
        self.timer_text = Text(
            text="Time: 00:00",
            position=(0, 0.4),
            origin=(0, 0.5),
            scale=1.5
        )
        
        # Status message
        self.status_text = Text(
            text="Ready",
            position=(0.9, 0.4),
            origin=(0.5, 0.5),
            scale=1.5
        )
    
    def update(self):
        """Update timer if running."""
        if self.timer_running:
            self.timer += time.dt
            minutes = int(self.timer // 60)
            seconds = int(self.timer % 60)
            self.timer_text.text = f"Time: {minutes:02d}:{seconds:02d}"
    
    def on_scramble(self):
        """Handle scramble button click."""
        if not self.timer_running:
            self.timer_running = True
            self.move_count = 0
            self.timer = 0
            self.update_move_counter()
        
        self.status_text.text = "Scrambling..."
        scramble_moves = self.cube.scramble()
        self.animate_sequence(scramble_moves)
    
    def on_solve(self):
        """Handle solve button click."""
        self.status_text.text = "Solving..."
        # In a real implementation, you would call the solver here
        # For now, we'll just reset the cube
        self.on_reset()
    
    def on_reset(self):
        """Handle reset button click."""
        self.status_text.text = "Resetting..."
        self.timer_running = False
        self.move_count = 0
        self.update_move_counter()
        self.cube._create_cube()
        self.status_text.text = "Ready"
    
    def on_step(self):
        """Handle step button click."""
        if not self.timer_running:
            self.timer_running = True
        self.status_text.text = "Stepping..."
        # In a real implementation, this would perform one step of the solution
        # For now, we'll just rotate the right face
        self.animate_sequence(['R'])
    
    def animate_sequence(self, moves):
        """Animate a sequence of moves."""
        if not moves:
            self.status_text.text = "Ready"
            return
            
        move = moves.pop(0)
        self.cube.perform_move(move, on_complete=lambda: self.animate_sequence(moves))
        self.move_count += 1
        self.update_move_counter()
    
    def update_move_counter(self):
        """Update the move counter display."""
        self.move_counter.text = f"Moves: {self.move_count}"
