# Dot Fusion – Interactive Strategy Game

### A Web-Based Multiplayer Strategy Game

## Project Overview

**Dot Fusion** is an interactive, turn-based multiplayer strategy game developed as part of the **Artificial Intelligence** subject. The game challenges players to apply strategic thinking and decision-making to capture cells, trigger chain reactions, and eliminate opponents on a shared grid.

Players take turns placing dots in cells. When a cell reaches its capacity, it bursts and distributes dots to its neighboring cells, creating chain reactions that can change the course of the game.

## Objectives

- Develop an interactive strategy-based gaming application.
- Implement turn-based multiplayer gameplay.
- Demonstrate logical decision-making through game mechanics.
- Manage dynamic board updates and chain reactions.
- Provide an engaging and user-friendly gaming experience.

## Key Features

- **Multiplayer Support:** Play with 2 to 6 players.
- **Interactive Game Board:** Dynamic grid-based gameplay.
- **Chain Reaction Mechanism:** Automatic cell explosions and dot distribution.
- **Player Elimination:** Players are eliminated when they lose all their dots.
- **Winner Detection:** Automatically identifies the last remaining player.
- **Dynamic Color Assignment:** Unique colors for each player.
- **Web Interface:** Play directly through a web browser.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core game logic |
| Flask | Backend web framework |
| HTML | Web page structure |
| CSS | Styling and layout |
| JavaScript | Interactive gameplay |
| Git & GitHub | Version control and project hosting |
| Render | Application deployment |

## Game Logic

1. Players take turns in sequence.
2. A player places a dot in an empty cell or a cell they own.
3. Each cell has a capacity based on its neighboring cells.
4. Once the capacity is reached, the cell triggers a chain reaction.
5. The reaction spreads dots to adjacent cells and changes their ownership.
6. The last remaining active player wins the game.

## Run Locally

**1. Clone the repository**
```bash
git clone https://github.com/paviachar/Dot-Fusion-Game.git
```

**2. Navigate to the project directory**
```bash
cd Dot-Fusion-Game
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

**4. Start the application**
```bash
python app.py
```

**5. Open in browser**

http://127.0.0.1:5000

## Live Deployment

**Play the Game:** [Dot Fusion – Live Demo] https://dot-fusion-game.onrender.com

## Project Structure

```text
Dot-Fusion-Game/
│
├── app.py
├── dot_fusion.py
├── requirements.txt
│
├── templates/
│   └── index.html
│
└── static/
    ├── style.css
    └── script.js
```

## Academic Information

- **Subject:** Artificial Intelligence
- **Project Title:** Dot Fusion – Interactive Strategy Game
- **Project Type:** Web-Based Multiplayer Game
- **Development:** Python and Flask

## Developer

**Pallavi Acharya**

GitHub: [@paviachar](https://github.com/paviachar)

---

*Dot Fusion – Think Strategically. Trigger the Chain. Win the Game.*
