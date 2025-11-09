import pygame, sys
from utils.ui_common import draw_text, draw_player, draw_hud

WIDTH, HEIGHT = 900, 500

BG = (139, 69, 19)
GROUND_COLOR = (255, 200, 150)
GOAL_COLOR = (192, 192, 192)

# Level 1 content based on original level_devil.py

def run(screen, clock, font):
    # Local state
    player = pygame.Rect(100, 360, 40, 60)
    vel_y = 0
    gravity = 0.7
    jump_strength = -9
    on_ground = False

    ground_blocks = [
        pygame.Rect(0, 420, 480, 80),
        pygame.Rect(480, 420, 60, 80),
        pygame.Rect(540, 420, 360, 80)
    ]
    collapsible_index = 1
    collapsed = False
    collapsing = False
    collapse_speed = 10
    trigger_range = (480, 540)

    goal = pygame.Rect(820, 360, 40, 60)

    def reset_game():
        nonlocal player, vel_y, collapsed, collapsing
        player.x, player.y = 100, 360
        vel_y = 0
        collapsed = False
        collapsing = False
        ground_blocks[collapsible_index].y = 420

    def handle_physics():
        nonlocal vel_y, on_ground, collapsing, collapsed, player
        vel_y += gravity
        player.y += vel_y

        on_ground = False
        for i, block in enumerate(ground_blocks):
            if i == collapsible_index and (collapsed or collapsing):
                continue
            if player.colliderect(block) and vel_y >= 0:
                player.bottom = block.top
                vel_y = 0
                on_ground = True

        if not collapsed and not collapsing and trigger_range[0] <= player.x <= trigger_range[1]:
            collapsing = True

        if collapsing:
            ground_blocks[collapsible_index].y += collapse_speed
            if ground_blocks[collapsible_index].y > HEIGHT:
                collapsing = False
                collapsed = True

        if player.y > HEIGHT:
            pygame.time.wait(200)
            reset_game()

    def check_goal():
        # return True when level is complete
        goal_center_x = goal.x + goal.width / 2
        if player.colliderect(goal) and player.centerx >= goal_center_x:
            draw_text(screen, font, "Level Complete!", 340, 200)
            pygame.display.flip()
            pygame.time.wait(1000)
            return True
        return False

    # Level loop
    while True:
        screen.fill(BG)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            player.x -= 5
        if keys[pygame.K_RIGHT]:
            player.x += 5
        if (keys[pygame.K_UP] or keys[pygame.K_SPACE]) and on_ground:
            vel_y = jump_strength

        handle_physics()
        if check_goal():
            return  # return to caller (main)
        # draw
        screen.fill(BG)
        for i, block in enumerate(ground_blocks):
            if i == collapsible_index and collapsed:
                continue
            pygame.draw.rect(screen, GROUND_COLOR, block)
            pygame.draw.line(screen, (200,150,100),(block.left, block.top),(block.right, block.top),2)
        pygame.draw.rect(screen, GOAL_COLOR, goal)
        draw_player(screen, player)
        draw_hud(screen, font, WIDTH)
        if collapsing:
            draw_text(screen, font, "Oops... It collapsed!", 320, 60)

        pygame.display.update()
        clock.tick(60)
