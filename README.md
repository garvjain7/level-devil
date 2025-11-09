Level Devil — small Pygame platformer

Overview
--------
This repository contains two small platformer levels (Level 1 and Level 2) that demonstrate a collapsing-platform mechanic. Level 2 introduces two collapsible sections that fall sequentially.

Project layout
--------------
- main.py              - launcher that initializes Pygame and runs levels
- utils/               - shared utilities (UI helpers)
  - ui_common.py       - shared drawing helpers (player, HUD, text)
- levels/              - level modules (each exposes run(screen, clock, font))
  - level1.py
  - level2.py

Notes
-----
- Each level is implemented as a function run(screen, clock, font) so you can run single levels or chain them from `main.py`.
- Physics and level parameters are defined inside each level file. If you want to tweak gameplay (gravity, jump strength, trigger ranges), edit the values in `levels/level1.py` and `levels/level2.py`.

Requirements
------------
- Python 3.10+ (tested with CPython 3.11)
- pygame (install with pip)

Installation (Windows / cmd.exe)
-------------------------------
# create and activate a virtual env (optional but recommended)
python -m venv .venv
.\.venv\Scripts\activate

# install pygame
python -m pip install --upgrade pip
pip install pygame

Running
-------
Run both levels in sequence (default):

python "c:\\Users\\hp\\Desktop\\computer graphics project\\main.py"

Run a single level:

python "c:\\Users\\hp\\Desktop\\computer graphics project\\main.py" 1   # level 1 only
python "c:\\Users\\hp\\Desktop\\computer graphics project\\main.py" 2   # level 2 only

Controls
--------
- Left arrow: move left
- Right arrow: move right
- Up arrow or Space: jump

Notes on behavior
-----------------
- Level 1: single collapsible platform (now same width and physics as Level 2)
- Level 2: two sequential collapsible platforms with a small solid between them
- When you reach the middle of the door/goal, the level completes and control returns to `main.py` (or transitions to the next level when run from `main.py`).

Development tips
----------------
- UI shared code lives in `utils/ui_common.py`. If you want visual changes (player look, HUD), edit it once and both levels will inherit the change.
- To change physics across levels in one place, consider extracting gravity and jump_strength into a small `config.json` and load it from levels.

If something breaks
------------------
- Make sure pygame is installed in the same Python environment you use to run the scripts.
- If the window doesn't appear or there are errors, run from cmd and check the traceback; report it and I can help fix it.

Contact / Next steps
--------------------
Tell me if you want:
- a graphical main menu
- audio (collapse sounds, jump sound)
- level editor or external level data files
- extraction of tunable constants into a single config file

Enjoy playing and let me know what to improve next.