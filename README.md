# Snake Game Web App 🐍

A classic Snake game built with HTML5 Canvas, CSS, JavaScript, and Flask for local web hosting.

## Features

- 🎮 Classic Snake gameplay
- 🍎 Collect apples to grow and increase score
- 📊 Score tracking with local high score storage
- 🎨 Modern, responsive design with gradient backgrounds
- 🔄 Game restart functionality
- ⌨️ Arrow key controls

## Project Structure

```
sample-app/
├── app.py              # Flask web server
├── templates/
│   └── index.html      # Game HTML template
├── static/
│   ├── style.css       # Game styling
│   └── game.js         # Game logic and controls
├── src/
│   ├── app.py          # Alternative Flask server
│   └── fibonacci.py    # Fibonacci series generator
└── README.md           # This file
```

## How to Run

1. **Install Flask** (if not already installed):
   ```bash
   pip3 install flask
   ```

2. **Start the server**:
   ```bash
   python3 app.py
   ```

3. **Open your browser** and go to:
   ```
   http://localhost:5000
   ```

## How to Play

1. **Start**: Press any arrow key to begin the game
2. **Move**: Use arrow keys (↑ ↓ ← →) to control the snake
3. **Eat**: Collect red apples to grow the snake and increase your score
4. **Avoid**: Don't hit the walls or your own tail
5. **Restart**: Click "Restart Game" or "Play Again" after game over

## Technologies Used

- **Backend**: Python with Flask
- **Frontend**: HTML5, CSS3, JavaScript
- **Graphics**: HTML5 Canvas API
- **Storage**: Local Storage for high scores

## Development

The game includes:
- Collision detection for walls and self-collision
- Food generation with collision avoidance
- Score tracking and persistent high scores
- Responsive design with modern CSS styling
- Game state management (running, paused, game over)

## Additional Features

- **Fibonacci Generator**: Located in `src/fibonacci.py` - generates Fibonacci series

## Contributing

Feel free to fork this project and submit pull requests for any improvements!

## License

This project is open source and available under the MIT License.
