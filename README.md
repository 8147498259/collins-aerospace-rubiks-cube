# Collins Aerospace - 3D Rubik's Cube Simulator

An interactive 3D Rubik's Cube simulator developed for Collins Aerospace, built with Python and Ursina engine. This application demonstrates:
- 3D visualization and manipulation of a Rubik's Cube
- Real-time face rotations and animations
- Interactive UI with intuitive controls
- Smooth camera movements and lighting effects

## Features
- Realistic 3D rendering of a standard 3x3x3 Rubik's Cube
- Interactive controls for rotating individual faces
- Scramble and reset functionality
- Smooth animations for all cube operations
- Camera controls for different viewing angles

## Requirements
- Python 3.8+
- Ursina Engine
- Dependencies listed in requirements.txt

## Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/collinsaerospace/rubiks-cube-simulator.git
   cd rubiks-cube-simulator
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage
Run the application:
```bash
python main.py
```

### Controls
- **Left-click and drag**: Rotate the view
- **Right-click and drag**: Pan the view
- **Scroll**: Zoom in/out
- **UI Buttons**: 
  - Scramble: Randomly scramble the cube
  - Reset: Return the cube to solved state
  - Face Buttons: Rotate the specified face clockwise

## Project Structure
- `main.py`: Application entry point
- `core/`: Core cube implementation
  - `cube.py`: Main Cube class
  - `cubie.py`: Individual cubie implementation
- `requirements.txt`: Project dependencies

## License
 2025 Collins Aerospace. All rights reserved.
