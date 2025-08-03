from ursina import *

class ActionButton(Button):
    """Custom button with hover and click effects."""
    
    def __init__(self, text='', color=color.white, highlight_color=color.azure, **kwargs):
        super().__init__(
            text=text,
            color=color,
            highlight_color=highlight_color,
            scale=(0.2, 0.08),
            text_origin=(0, 0),
            **kwargs
        )
        self.highlight_scale = 1.1
        self.original_scale = self.scale
        self.hovered = False
        
    def on_mouse_enter(self):
        """Handle mouse enter event."""
        self.hovered = True
        self.animate_scale(self.original_scale * self.highlight_scale, duration=0.1)
        
    def on_mouse_exit(self):
        """Handle mouse exit event."""
        self.hovered = False
        self.animate_scale(self.original_scale, duration=0.1)
        
    def on_click(self):
        """Handle click event with sound effect."""
        if hasattr(self, 'click_sound'):
            self.click_sound.play()
        if hasattr(self, 'on_click_action'):
            self.on_click_action()
