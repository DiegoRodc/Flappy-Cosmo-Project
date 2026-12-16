# Flappy Cosmo

A BYU-themed side-scrolling arcade game written in Python with Pygame. Players guide Cosmo the Cougar through Lavell Edwards Stadium, flying between the stadium pillars without hitting them or the ground.

**▶ Play it in your browser: [cosmo.diego-orozco.com](https://cosmo.diego-orozco.com)**

The project was developed as a personal programming project to explore game development concepts and gain hands-on experience with Python and Pygame.

## Overview

The game features:
- Custom BYU-themed graphics, with stadium pillars drawn in code.
- Player movement with gravity-based physics and keyboard-controlled jumping.
- Randomized obstacle generation.
- Collision detection between the player, obstacles, and environment.
- A scoring system that tracks successfully passed obstacles.
- A start menu and game-over screen.

## Technologies

- Python
- Pygame

## Controls

| Key | Action |
|---|---|
| `SPACE` / click / tap | Start the game / Make Cosmo jump |
| `R` / click / tap | Restart after a game over |

## Installation and Execution

### Requirements

- Python 3.x
- Pygame

### Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/DiegoRodc/Flappy-Cosmo-Project.git
   ```

2. Navigate to the project directory:

   ```bash
   cd Flappy-Cosmo-Project/FreeCoding
   ```

3. Install the required dependency:

   ```bash
   pip install pygame
   ```

4. Start the game:

   ```bash
   python main.py
   ```

## Project Structure

```
Flappy-Cosmo-Project/
├── FreeCoding/
│   ├── images/          # Cosmo, stadium background, ground
│   └── main.py          # The game
├── build.sh             # Browser build (pygbag)
├── deploy/_headers      # Security headers for the hosted version
├── wrangler.jsonc       # Cloudflare Workers hosting config
└── README.md
```

## Browser Version

The same `main.py` runs in the browser through [pygbag](https://github.com/pygame-web/pygbag), which packages the game for Python compiled to WebAssembly. The game loop is `async` and yields once per frame with `await asyncio.sleep(0)`, so the browser stays responsive, and it also accepts mouse clicks and touch so it works on phones.

`build.sh` builds it (`FreeCoding/build/web`), and Cloudflare Workers hosts it at [cosmo.diego-orozco.com](https://cosmo.diego-orozco.com), rebuilding automatically on every push.

## Technical Concepts

This project incorporates several fundamental programming and game development concepts:

- **Object-Oriented Programming:** Implemented separate classes for the player, obstacles, and ground elements.
- **Game Loop Management:** Used a continuous game loop to process input, update game objects, and render each frame.
- **Collision Detection:** Used Pygame sprite collision functionality to detect interactions between game objects.
- **Basic Physics:** Implemented gravity, velocity, and keyboard-controlled upward movement.
- **Randomized Generation:** Generated obstacles at varying vertical positions and intervals to create dynamic gameplay.
- **Sprite Management:** Used Pygame sprite groups to organize and manage game objects.

## Project Background

This project was developed independently as an opportunity to experiment with Python game development and apply programming fundamentals in a practical setting. It was inspired by the original Flappy Bird game and adapted with BYU-themed graphics and characters.
