import pygame
import random
 
pygame.init()
W, H = 400, 480
screen = pygame.display.set_mode((W, H))
 
N = 4
MARGIN = 8
TOP = 60
CELL = (W - MARGIN * (N + 1)) // N
 
COLORS = {
    0: (205, 193, 180), 2: (238, 228, 218), 4: (237, 224, 200),
    8: (242, 177, 121), 16: (245, 149, 99), 32: (246, 124, 95),
    64: (246, 94, 59), 128: (237, 207, 114), 256: (237, 204, 97),
    512: (237, 200, 80), 1024: (237, 197, 63), 2048: (237, 194, 46),
}
 
grid = [[0]*N for _ in range(N)]
score = 0
game_over = False
 
def add_tile():
    empty = [(r,c) for r in range(N) for c in range(N) if grid[r][c] == 0]
    if empty:
        r, c = random.choice(empty)
        grid[r][c] = 4 if random.random() < 0.1 else 2
 
def compress(row):
    new = [x for x in row if x != 0]
    merged = []
    s = 0
    i = 0
    while i < len(new):
        if i + 1 < len(new) and new[i] == new[i+1]:
            merged.append(new[i] * 2)
            s += new[i] * 2
            i += 2
        else:
            merged.append(new[i])
            i += 1
    return merged + [0] * (N - len(merged)), s
 
def move(direction):
    global grid, score, game_over
    old = [row[:] for row in grid]
    total = 0
    if direction == 'left':
        for r in range(N):
            grid[r], s = compress(grid[r])
            total += s
    elif direction == 'right':
        for r in range(N):
            row, s = compress(grid[r][::-1])
            grid[r] = row[::-1]
            total += s
    elif direction == 'up':
        for c in range(N):
            col = [grid[r][c] for r in range(N)]
            col, s = compress(col)
            for r in range(N): grid[r][c] = col[r]
            total += s
    elif direction == 'down':
        for c in range(N):
            col = [grid[r][c] for r in range(N)][::-1]
            col, s = compress(col)
            col = col[::-1]
            for r in range(N): grid[r][c] = col[r]
            total += s
    if grid != old:
        score += total
        add_tile()
    if not any(grid[r][c] == 0 for r in range(N) for c in range(N)):
        can_move = False
        for r in range(N):
            for c in range(N):
                if c+1<N and grid[r][c]==grid[r][c+1]: can_move=True
                if r+1<N and grid[r][c]==grid[r+1][c]: can_move=True
        if not can_move:
            game_over = True
 
def draw():
    screen.fill((187, 173, 160))
    font = pygame.font.Font(None, 30)
    t = font.render(f'2048  Score: {score}', True, (119, 110, 101))
    screen.blit(t, (MARGIN, 8))
    for r in range(N):
        for c in range(N):
            val = grid[r][c]
            x = MARGIN + c * (CELL + MARGIN)
            y = TOP + MARGIN + r * (CELL + MARGIN)
            color = COLORS.get(val, (60, 58, 50))
            pygame.draw.rect(screen, color, (x, y, CELL, CELL), border_radius=4)
            if val:
                tc = (119, 110, 101) if val <= 4 else (249, 246, 242)
                sz = 46 if val < 10 else (40 if val < 100 else (34 if val < 1000 else 26))
                f = pygame.font.Font(None, sz)
                txt = f.render(str(val), True, tc)
                tr = txt.get_rect(center=(x + CELL//2, y + CELL//2))
                screen.blit(txt, tr)
    if game_over:
        overlay = pygame.Surface((W, H))
        overlay.fill((255, 255, 255))
        overlay.set_alpha(150)
        screen.blit(overlay, (0, 0))
        bf = pygame.font.Font(None, 46)
        gt = bf.render('Game Over!', True, (119, 110, 101))
        screen.blit(gt, gt.get_rect(center=(W//2, H//2)))
        sf = pygame.font.Font(None, 26)
        st = sf.render('Tap to restart', True, (119, 110, 101))
        screen.blit(st, st.get_rect(center=(W//2, H//2 + 45)))
    pygame.display.flip()
 
add_tile()
add_tile()
draw()
 
touch_start = None
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if game_over:
                grid = [[0]*N for _ in range(N)]
                score = 0
                game_over = False
                add_tile()
                add_tile()
                draw()
            else:
                touch_start = event.pos
        elif event.type == pygame.MOUSEBUTTONUP:
            if touch_start and not game_over:
                dx = event.pos[0] - touch_start[0]
                dy = event.pos[1] - touch_start[1]
                if abs(dx) > 20 or abs(dy) > 20:
                    if abs(dx) > abs(dy):
                        move('right' if dx > 0 else 'left')
                    else:
                        move('down' if dy > 0 else 'up')
                    draw()
                touch_start = None
    pygame.time.wait(50)
 
pygame.quit()