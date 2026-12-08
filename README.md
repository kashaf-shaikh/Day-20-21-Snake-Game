# Day 20 & 21 – Snake Game

## Overview

This project is a classic Snake Game built using Python's Turtle graphics module.

The player controls a snake using the keyboard. The snake moves around the screen, eats food to increase its length, and earns points.

The game detects collisions with the walls and the snake's own body. When a collision occurs, the snake resets and the score returns to zero.

The game also stores the highest score in a text file, allowing the high score to remain available between game sessions.

## Features

- Control the snake using arrow keys.
- Eat food to increase the snake's length.
- Earn points for every food item collected.
- Detect collisions with walls.
- Detect collisions with the snake's own body.
- Display the current score and high score.
- Save the high score in a text file.
- Reset the snake after a collision.

## Keyboard Controls

| Key | Action |
|---|---|
| Up Arrow | Move upward |
| Down Arrow | Move downward |
| Left Arrow | Move left |
| Right Arrow | Move right |

## Project Structure

```text
Day-20-21-Snake-Game/
│
├── main.py
├── snake.py
├── food.py
├── scoreboard.py
└── data.txt
```

## How the Project Works

The project is divided into separate files, with each class responsible for a specific part of the game.

### 1. main.py – Main Game Logic

This is the main file that runs the game.

Responsibilities:

- Creates the game screen.
- Initializes the Snake, Food, and ScoreBoard objects.
- Registers keyboard controls.
- Runs the main game loop.
- Detects collisions between the snake and food.
- Detects collisions with walls and the snake's tail.

The game loop uses:

```python
while game_is_on:
    screen.update()
    time.sleep(0.1)
    snake.move_snake()
```

`screen.tracer(0)` disables automatic screen updates, while `screen.update()` manually refreshes the screen.

`time.sleep(0.1)` controls the delay between movement updates.

### 2. snake.py – Snake Class

Contains the `Snake` class, which manages the snake's body and movement.

Main responsibilities:

- Creates the initial snake using three segments.
- Moves the snake across the screen.
- Changes the snake's direction.
- Extends the snake when food is collected.
- Resets the snake after a collision.

Important methods:

| Method | Purpose |
|---|---|
| `create_snake()` | Creates the initial snake body. |
| `add_segments()` | Adds a new body segment. |
| `extend()` | Increases the snake's length. |
| `move_snake()` | Moves the snake forward. |
| `up()` | Changes direction upward. |
| `down()` | Changes direction downward. |
| `left()` | Changes direction to the left. |
| `right()` | Changes direction to the right. |
| `reset()` | Resets the snake's position and body. |

The snake moves by updating its body segments from the last segment toward the head. Each segment follows the position of the segment in front of it.

The direction methods also prevent the snake from immediately turning back into itself.

### 3. food.py – Food Class

Contains the `Food` class, which inherits from Python's Turtle class.

```python
class Food(Turtle):
```

This uses inheritance to reuse Turtle's built-in methods.

Responsibilities:

- Creates a red circular food object.
- Sets its size and drawing speed.
- Generates random X and Y coordinates.
- Moves the food to a new position after it is collected.

Important method:

| Method | Purpose |
|---|---|
| `refresh_food()` | Moves food to a random position. |

The `random.randint()` function selects random coordinates within the game screen boundaries.

### 4. scoreboard.py – ScoreBoard Class

Contains the `ScoreBoard` class, which also inherits from the Turtle class.

Responsibilities:

- Displays the current score.
- Reads the saved high score from `data.txt`.
- Increases the score when food is collected.
- Updates the high score when a new record is achieved.
- Resets the current score after a collision.

Important methods:

| Method | Purpose |
|---|---|
| `update_scoreboard()` | Updates the displayed scores. |
| `increase_score()` | Increases the current score by one. |
| `reset()` | Saves a new high score and resets the current score. |

### 5. data.txt – High Score Storage

This file stores the highest score achieved in the game.

The program reads the value when the game starts and writes a new value when the player beats the existing high score.

This demonstrates basic file handling using Python's `open()` function.

## Collision Detection

The game uses distance calculations to detect collisions.

### Food Collision

```python
if snake.head.distance(food) < 15:
```

Checks whether the snake's head is close enough to the food.

When the condition is true:

- Food moves to a new random position.
- Score increases.
- Snake grows by one segment.

### Wall Collision

The program checks whether the snake's head crosses the game boundaries.

```python
if snake.head.xcor() > 280 or snake.head.xcor() < -280 or snake.head.ycor() > 280 or snake.head.ycor() < -280:
```

If the snake crosses a boundary, the score resets and the snake returns to its starting position.

### Tail Collision

```python
for segment in snake.segments[1:]:
    if snake.head.distance(segment) < 10:
```

Checks whether the snake's head touches any of its body segments.

The first segment is excluded because it represents the snake's head.

## Python Concepts Used

- Object-Oriented Programming (OOP)
- Classes and Objects
- Inheritance
- Constructors (`__init__`)
- `super()` Function
- Instance Attributes and Methods
- Lists and Tuples
- For Loops and While Loops
- Conditional Statements
- Random Module
- Turtle Graphics
- Keyboard Event Handling
- Collision Detection
- File Handling (`open()`)
- Reading and Writing Files
- String to Integer Conversion (`int()`)
- Screen Updates and Animation

## Technologies Used

- Python 3
- VS Code
- Python Turtle Module

No external libraries are required.

## How to Run

1. Clone this repository:

```bash
git clone YOUR_REPOSITORY_URL
```

2. Open the project folder:

```bash
cd Day-20-21-Snake-Game
```

3. Run the main file:

```bash
python main.py
```

4. Use the arrow keys to control the snake.

## What I Learned

Through this project, I learned how to build a multi-file Python application using Object-Oriented Programming.

I understood how inheritance helps reuse existing class functionality, how to manage multiple objects, and how to implement movement and collision detection in a game.

I also learned how to use file handling to save and retrieve data, allowing the game to remember the highest score between sessions.

---

**Day 20 & 21 of 100 Days of Code – Python Bootcamp**