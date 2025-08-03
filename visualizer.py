import pygame

# --- Constants ---
SCREEN_WIDTH = 600
SCREEN_HEIGHT = 480
STICKER_SIZE = 35
GAP = 5
FACE_MARGIN = 20
TEXT_AREA_HEIGHT = 100

# Calculate face and screen dimensions based on constants
FACE_DIM = 3 * STICKER_SIZE + 2 * GAP
SCREEN_WIDTH = 4 * FACE_DIM + 2 * FACE_MARGIN
SCREEN_HEIGHT = 3 * FACE_DIM + 2 * FACE_MARGIN + TEXT_AREA_HEIGHT

# --- Colors ---
COLORS = {
    # Sticker colors
    'W': (255, 255, 255), # White
    'Y': (255, 255, 0),   # Yellow
    'B': (0, 0, 255),     # Blue (sticker)
    'G': (0, 255, 0),     # Green (sticker)
    'R': (255, 0, 0),     # Red (sticker)
    'O': (255, 165, 0), # Orange
    # UI colors
    'GREY': (128, 128, 128),
    'BLUE': (66, 135, 245),   # Button Blue
    'GREEN': (80, 175, 90),  # Button Green
    'RED': (220, 50, 50),    # Button Red
    'BLACK': (0, 0, 0)
}

# --- Face Positions (top-left corner of each face) ---
FACE_POSITIONS = {
    'U': (FACE_MARGIN + FACE_DIM, FACE_MARGIN + TEXT_AREA_HEIGHT),
    'L': (FACE_MARGIN, FACE_MARGIN + TEXT_AREA_HEIGHT + FACE_DIM),
    'F': (FACE_MARGIN + FACE_DIM, FACE_MARGIN + TEXT_AREA_HEIGHT + FACE_DIM),
    'R': (FACE_MARGIN + 2 * FACE_DIM, FACE_MARGIN + TEXT_AREA_HEIGHT + FACE_DIM),
    'B': (FACE_MARGIN + 3 * FACE_DIM, FACE_MARGIN + TEXT_AREA_HEIGHT + FACE_DIM),
    'D': (FACE_MARGIN + FACE_DIM, FACE_MARGIN + TEXT_AREA_HEIGHT + 2 * FACE_DIM),
}

class CubeVisualizer:
    """Handles drawing the cube state using Pygame."""
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Rubik's Cube Visualizer")
        self.font = pygame.font.SysFont('sans-serif', 36, bold=True)
        self.small_font = pygame.font.SysFont('sans-serif', 22)
        self.button_font = pygame.font.SysFont('sans-serif', 24, bold=True)
        self.width = SCREEN_WIDTH
        self.height = SCREEN_HEIGHT
        self.sticker_size = STICKER_SIZE
        self.gap = GAP
        self.bg_color = COLORS['GREY']
        self.colors = COLORS

        # Define face positions programmatically for a clean layout
        self.face_offsets = {
            'U': (FACE_MARGIN + FACE_DIM, FACE_MARGIN + TEXT_AREA_HEIGHT),
            'L': (FACE_MARGIN, FACE_MARGIN + TEXT_AREA_HEIGHT + FACE_DIM),
            'F': (FACE_MARGIN + FACE_DIM, FACE_MARGIN + TEXT_AREA_HEIGHT + FACE_DIM),
            'R': (FACE_MARGIN + 2 * FACE_DIM, FACE_MARGIN + TEXT_AREA_HEIGHT + FACE_DIM),
            'B': (FACE_MARGIN + 3 * FACE_DIM, FACE_MARGIN + TEXT_AREA_HEIGHT + FACE_DIM),
            'D': (FACE_MARGIN + FACE_DIM, FACE_MARGIN + TEXT_AREA_HEIGHT + 2 * FACE_DIM),
        }

    def _get_sticker_rect(self, face, row, col):
        """Gets the screen coordinates for a sticker's rectangle."""
        face_off_x, face_off_y = self.face_offsets[face]
        return pygame.Rect(
            face_off_x + col * (self.sticker_size + self.gap),
            face_off_y + row * (self.sticker_size + self.gap),
            self.sticker_size,
            self.sticker_size
        )

    def _draw_stickers(self, cube_state, moving_stickers=None):
        """Draws all stickers of the cube, skipping any that are part of an active animation."""
        if moving_stickers is None:
            moving_stickers = []

        for face_char, face_colors in cube_state.faces.items():
            for r, row_colors in enumerate(face_colors):
                for c, color in enumerate(row_colors):
                    if (face_char, r, c) not in moving_stickers:
                        rect = self._get_sticker_rect(face_char, r, c)
                        pygame.draw.rect(self.screen, self.colors[color], rect)
                        pygame.draw.rect(self.screen, (0, 0, 0), rect, 2) # Black border

    def draw_cube(self, cube, title="", message=""):
        """Draws the entire cube state and any text."""
        self.screen.fill(self.bg_color)
        if title:
            title_text = self.font.render(title, True, (255, 255, 255))
            self.screen.blit(title_text, (self.width // 2 - title_text.get_width() // 2, 20))
        if message:
            msg_text = self.small_font.render(message, True, (220, 220, 220))
            self.screen.blit(msg_text, (self.width // 2 - msg_text.get_width() // 2, 65))
        
        self._draw_stickers(cube)
        # Note: Buttons are drawn from the main loop now, not here.
        pygame.display.flip()

    def animate_move(self, cube_before, move):
        """Animates the transition of a single move with sliding stickers."""
        animation_frames = 15
        clock = pygame.time.Clock()

        moving_stickers_pos = self._get_moving_stickers(move)
        animation_data = []
        for start_pos in moving_stickers_pos:
            start_face, start_r, start_c = start_pos
            color = cube_before.faces[start_face][start_r][start_c]
            start_rect = self._get_sticker_rect(start_face, start_r, start_c)
            
            end_face, end_r, end_c = self._get_sticker_destination(start_pos, move)
            end_rect = self._get_sticker_rect(end_face, end_r, end_c)

            animation_data.append({
                "color": color,
                "start_rect": start_rect,
                "end_rect": end_rect
            })

        for frame in range(animation_frames + 1):
            self.screen.fill(self.bg_color)
            # Draw the static (non-moving) part of the cube
            self._draw_stickers(cube_before, moving_stickers=moving_stickers_pos)

            progress = frame / animation_frames

            # Draw the moving stickers at their interpolated positions
            for data in animation_data:
                start_r, end_r = data['start_rect'], data['end_rect']
                curr_x = start_r.x + (end_r.x - start_r.x) * progress
                curr_y = start_r.y + (end_r.y - start_r.y) * progress
                
                rect = pygame.Rect(curr_x, curr_y, self.sticker_size, self.sticker_size)
                pygame.draw.rect(self.screen, self.colors[data['color']], rect)
                pygame.draw.rect(self.screen, (0, 0, 0), rect, 2)

            pygame.display.flip()
            clock.tick(60)

        cube_after = cube_before.copy()
        cube_after.move(move)
        self.draw_cube(cube_after) # Draw final state to ensure correctness
        return cube_after

    def _get_moving_stickers(self, move):
        """Helper to get all (face, r, c) tuples for stickers affected by a move."""
        face = move[0]
        stickers = set()
        # The face itself
        for r in range(3): 
            for c in range(3): 
                stickers.add((face, r, c))
        # The adjacent layer
        if   face == 'U': [stickers.add(s) for s in [('F',0,c) for c in range(3)] + [('R',0,c) for c in range(3)] + [('B',0,c) for c in range(3)] + [('L',0,c) for c in range(3)]]
        elif face == 'D': [stickers.add(s) for s in [('F',2,c) for c in range(3)] + [('R',2,c) for c in range(3)] + [('B',2,c) for c in range(3)] + [('L',2,c) for c in range(3)]]
        elif face == 'L': [stickers.add(s) for s in [('U',r,0) for r in range(3)] + [('F',r,0) for r in range(3)] + [('D',r,0) for r in range(3)] + [('B',2-r,2) for r in range(3)]]
        elif face == 'R': [stickers.add(s) for s in [('U',r,2) for r in range(3)] + [('F',r,2) for r in range(3)] + [('D',r,2) for r in range(3)] + [('B',2-r,0) for r in range(3)]]
        elif face == 'F': [stickers.add(s) for s in [('U',2,c) for c in range(3)] + [('L',r,2) for r in range(3)] + [('D',0,c) for c in range(3)] + [('R',r,0) for r in range(3)]]
        elif face == 'B': [stickers.add(s) for s in [('U',0,c) for c in range(3)] + [('L',r,0) for r in range(3)] + [('D',2,c) for c in range(3)] + [('R',r,2) for r in range(3)]]
        return list(stickers)

    def _get_sticker_destination(self, start_pos, move):
        """Calculates the destination (face, r, c) for a sticker given a move."""
        face, r, c = start_pos
        move_face = move[0]
        is_prime = "'" in move

        if face == move_face:
            return (face, 2-c, r) if not is_prime else (face, c, 2-r)

        # Adjacent sticker movements
        if move_face == 'U' and face in ('F','R','B','L') and r == 0:
            sides = ['F','R','B','L'] if not is_prime else ['F','L','B','R']
            return (sides[(sides.index(face) + 1) % 4], r, c)
        if move_face == 'D' and face in ('F','L','B','R') and r == 2:
            sides = ['F','L','B','R'] if not is_prime else ['F','R','B','L']
            return (sides[(sides.index(face) + 1) % 4], r, c)
        if move_face == 'L' and c == 0 and face in ('U','B','D','F'):
            if face == 'B': return ('U', 2-r, 0) if not is_prime else ('D', 2-r, 0)
            if face == 'U': return ('F', r, 0) if not is_prime else ('B', 2-r, 2)
            if face == 'F': return ('D', r, 0) if not is_prime else ('U', r, 0)
            if face == 'D': return ('B', 2-r, 2) if not is_prime else ('F', r, 0)
        if move_face == 'R' and c == 2 and face in ('U','F','D','B'):
            if face == 'U': return ('B', 2-r, 0) if not is_prime else ('F', r, 2)
            if face == 'B': return ('D', r, 2) if not is_prime else ('U', 2-r, 0)
            if face == 'D': return ('F', r, 2) if not is_prime else ('B', r, 2)
            if face == 'F': return ('U', r, 2) if not is_prime else ('D', r, 2)
        if move_face == 'F' and face in ('U','L','D','R'):
            if r == 2 and face == 'U': return ('L', 2-c, 2) if not is_prime else ('R', c, 0)
            if c == 2 and face == 'L': return ('D', 0, 2-r) if not is_prime else ('U', 2, 2-r)
            if r == 0 and face == 'D': return ('R', 2-c, 0) if not is_prime else ('L', c, 2)
            if c == 0 and face == 'R': return ('U', 2, r) if not is_prime else ('D', 0, 2-r)
        if move_face == 'B' and face in ('U','R','D','L'):
            if r == 0 and face == 'U': return ('R', c, 2) if not is_prime else ('L', 2-c, 0)
            if c == 2 and face == 'R': return ('D', 2, 2-r) if not is_prime else ('U', 0, r)
            if r == 2 and face == 'D': return ('L', c, 0) if not is_prime else ('R', 2-c, 2)
            if c == 0 and face == 'L': return ('U', 0, 2-r) if not is_prime else ('D', 2, r)
        
        return start_pos # Should not be reached for a moving sticker

    def draw_buttons(self, buttons):
        """Draws a list of buttons on the screen."""
        for button in buttons:
            pygame.draw.rect(self.screen, button['color'], button['rect'])
            text_surf = self.button_font.render(button['text'], True, (255, 255, 255))
            text_rect = text_surf.get_rect(center=button['rect'].center)
            self.screen.blit(text_surf, text_rect)

    def wait_for_keypress(self):
        """Waits for a key press to continue. Returns False if quit."""
        waiting = True
        while waiting:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    return False
                if event.type == pygame.KEYDOWN:
                    waiting = False
        return True
