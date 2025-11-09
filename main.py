import sys
import pygame
from levels import level1, level2

WIDTH, HEIGHT = 900, 500


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("LEVEL DEVIL - Main")
    clock = pygame.time.Clock()
    font = pygame.font.SysFont("Arial", 28)

    # Command line options: none = run level1 then level2; '1' = run only level1; '2' = run only level2
    args = sys.argv[1:]
    if len(args) == 0:
        # run both sequentially
        level1.run(screen, clock, font)
        # small pause then level2
        pygame.time.wait(300)
        level2.run(screen, clock, font)
    elif args[0] == '1':
        level1.run(screen, clock, font)
    elif args[0] == '2':
        level2.run(screen, clock, font)
    else:
        print("Usage: python main.py [1|2]")

if __name__ == '__main__':
    main()
