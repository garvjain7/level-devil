import pygame, sys
from utils.ui_common import draw_text, draw_player, draw_hud

WIDTH, HEIGHT = 900, 500
BG = (139, 69, 19)
GROUND_COLOR = (255, 200, 150)
GOAL_COLOR = (192, 192, 192)

# Level 2 content based on level_devil_2.py

def run(screen, clock, font):
    # local state
    player = pygame.Rect(100, 360, 40, 60)
    vel_y = 0
    gravity = 0.7   # slightly stronger gravity for a snappier, lower arc
    jump_strength = -9  # reduced jump strength so player can't clear both collapsibles
    on_ground = False

    ground_blocks = [
        pygame.Rect(0, 420, 480, 80),
        pygame.Rect(480, 420, 60, 80),
        pygame.Rect(540, 420, 120, 80),
        pygame.Rect(660, 420, 60, 80),
        pygame.Rect(720, 420, 180, 80)
    ]

    collapsible_indices = [1, 3]
    collapsed_flags = [False for _ in collapsible_indices]
    collapsing_flags = [False for _ in collapsible_indices]
    collapse_speed = 10
    trigger_ranges = [(480,540),(0,0)]
    collapsible_map = {g:i for i,g in enumerate(collapsible_indices)}

    goal = pygame.Rect(820, 360, 40, 60)

    def reset_game():
        nonlocal player, vel_y, collapsed_flags, collapsing_flags
        player.x, player.y = 100, 360
        vel_y = 0
        for i,gidx in enumerate(collapsible_indices):
            collapsed_flags[i] = False
            collapsing_flags[i] = False
            ground_blocks[gidx].y = 420

    def handle_physics():
        nonlocal vel_y, on_ground, player
        vel_y += gravity
        player.y += vel_y

        on_ground = False
        for i, block in enumerate(ground_blocks):
            if i in collapsible_map:
                local = collapsible_map[i]
                if collapsing_flags[local] or collapsed_flags[local]:
                    continue
            if player.colliderect(block) and vel_y >= 0:
                player.bottom = block.top
                vel_y = 0
                on_ground = True

        # first collapsible trigger
        first_local = 0
        first_global = collapsible_indices[first_local]
        if not collapsed_flags[first_local] and not collapsing_flags[first_local]:
            tr = trigger_ranges[first_local]
            if tr[0] <= player.x <= tr[1]:
                collapsing_flags[first_local] = True

        # second collapsible: after first collapsed and player moves past
        second_local = 1
        second_global = collapsible_indices[second_local]
        if (not collapsed_flags[second_local] and not collapsing_flags[second_local]):
            if collapsed_flags[first_local]:
                if player.centerx >= ground_blocks[first_global].right + 2:
                    collapsing_flags[second_local] = True

        # collapse animation
        for local_idx, gidx in enumerate(collapsible_indices):
            if collapsing_flags[local_idx]:
                ground_blocks[gidx].y += collapse_speed
                if ground_blocks[gidx].y > HEIGHT:
                    collapsing_flags[local_idx] = False
                    collapsed_flags[local_idx] = True

        if player.y > HEIGHT:
            pygame.time.wait(500)
            reset_game()

    def check_goal():
        goal_center_x = goal.x + goal.width / 2
        if player.colliderect(goal) and player.centerx >= goal_center_x:
            draw_text(screen, font, "Level Complete!", 340, 200)
            pygame.display.flip()
            pygame.time.wait(1000)
            return True
        return False

    # level loop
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
            return

        # draw
        screen.fill(BG)
        for i, block in enumerate(ground_blocks):
            if i in collapsible_map and collapsed_flags[collapsible_map[i]]:
                continue
            pygame.draw.rect(screen, GROUND_COLOR, block)
            pygame.draw.line(screen, (200,150,100), (block.left, block.top),(block.right, block.top),2)
        pygame.draw.rect(screen, GOAL_COLOR, goal)
        draw_player(screen, player)
        draw_hud(screen, font, WIDTH)
        if any(collapsing_flags):
            draw_text(screen, font, "Oops... It collapsed!", 320, 60)

        pygame.display.update()
        clock.tick(60)
