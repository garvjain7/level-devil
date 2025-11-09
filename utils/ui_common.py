import pygame

# Shared UI helpers for level files

TEXT_COLOR = (255, 255, 255)


def draw_text(screen, font, text, x, y, color=TEXT_COLOR):
    """Render text at (x,y) using provided font and screen."""
    label = font.render(text, True, color)
    screen.blit(label, (x, y))


def draw_player(screen, player_rect, body_color=(0,0,0)):
    """Draw a simple humanoid stick-figure that fits inside player_rect."""
    HEAD_SIZE = min(18, player_rect.width // 2 + 2)
    head_pos = (player_rect.centerx, player_rect.top + HEAD_SIZE//2)
    pygame.draw.circle(screen, body_color, head_pos, HEAD_SIZE//2)
    body_start = (player_rect.centerx, player_rect.top + HEAD_SIZE)
    body_end = (player_rect.centerx, player_rect.bottom - 15)
    pygame.draw.line(screen, body_color, body_start, body_end, 2)
    arm_y = player_rect.top + HEAD_SIZE + 10
    pygame.draw.line(screen, body_color, (player_rect.centerx - 12, arm_y), (player_rect.centerx + 12, arm_y), 2)
    leg_start = body_end
    pygame.draw.line(screen, body_color, leg_start, (player_rect.centerx - 10, player_rect.bottom), 2)
    pygame.draw.line(screen, body_color, leg_start, (player_rect.centerx + 10, player_rect.bottom), 2)


def draw_hud(screen, font, width):
    """Draw the top-right HUD (black box with 5 life/score boxes)."""
    pygame.draw.rect(screen, (0, 0, 0), (width - 120, 10, 100, 30))
    for i in range(5):
        if i == 0:
            pygame.draw.rect(screen, (255, 255, 255), (width - 110 + i*20, 15, 15, 20))
        else:
            pygame.draw.rect(screen, (255, 255, 255), (width - 110 + i*20, 15, 15, 20), 2)
