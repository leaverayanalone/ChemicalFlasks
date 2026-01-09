Magical Flask Game
🧪 Overview

This project is a command-line puzzle game implemented in Python that uses bounded stacks and queues to simulate the distribution and sorting of magical chemicals into flasks. The objective is to correctly arrange chemicals so that each flask contains only one type of chemical.

The game emphasizes data structure concepts such as stacks, queues, and controlled capacity, making it both an educational and interactive assignment.

🎯 Game Objective

Each flask can hold a limited number of chemical units

A flask is considered sealed when it is full and contains only one type of chemical

The player wins when all flasks are sealed

📂 Project Structure
.
├── assignment3advfv.py
├── bstacks.py          # BoundedStack implementation
├── bqueue.py           # BoundedQueue implementation
├── text.txt            # Game configuration and input data
└── README.md

⚙️ How the Game Works

The program reads:

Number of flasks

Number of chemicals

Chemical types

Initial distribution instructions
from text.txt

Chemicals are first stored in a bounded queue

Chemicals are distributed into flasks using predefined instructions

The player:

Selects a source flask

Selects a destination flask

Pours one chemical at a time (if valid)

The game continues until:

All flasks are sealed (You Win!), or

The user types exit

▶️ How to Run

Ensure you have Python 3.x installed

Make sure the following files are in the same directory:

assignment3advfv.py

bstacks.py

bqueue.py

text.txt

Run the game:

python assignment3advfv.py

🕹️ Controls

Enter the flask number to pour from

Enter the destination flask number

Type exit at any prompt to quit the game

🛠️ Requirements

Python 3.x

No external libraries required

🧠 Concepts Used

Stack (LIFO)

Queue (FIFO)

Bounded data structures

File handling

Game loop logic

Input validation

✍️ Author

Rayan Ahmed
