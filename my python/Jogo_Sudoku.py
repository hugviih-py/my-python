import pygame
import random
 
pygame.init()
W, H = 400, 600
screen = pygame.display.set_mode((W, H))
 
CELL = 38
OX = (W - 9 * CELL) // 2
OY = 55
BTN_H = 44
NUM_Y = OY + 9 * CELL + 15
BTN_Y = NUM_Y + BTN_H + 15
 
PUZZLES = [
    [
        [5,3,0,0,7,0,0,0,0],[6,0,0,1,9,5,0,0,0],[0,9,8,0,0,0,0,6,0],
        [8,0,0,0,6,0,0,0,3],[4,0,0,8,0,3,0,0,1],[7,0,0,0,2,0,0,0,6],
        [0,6,0,0,0,0,2,8,0],[0,0,0,4,1,9,0,0,5],[0,0,0,0,8,0,0,7,9],
    ],
    [
        [0,0,0,2,6,0,7,0,1],[6,8,0,0,7,0,0,9,0],[1,9,0,0,0,4,5,0,0],
        [8,2,0,1,0,0,0,4,0],[0,0,4,6,0,2,9,0,0],[0,5,0,0,0,3,0,2,8],
        [0,0,9,3,0,0,0,7,4],[0,4,0,0,5,0,0,3,6],[7,0,3,0,1,8,0,0,0],
    ],
    [
        [0,0,0,6,0,0,4,0,0],[7,0,0,0,0,3,6,0,0],[0,0,0,0,9,1,0,8,0],
        [0,0,0,0,0,0,0,0,0],[0,5,0,1,8,0,0,0,3],[0,0,0,3,0,6,0,4,5],
        [0,4,0,2,0,0,0,6,0],[9,0,3,0,0,0,0,0,0],[0,2,0,0,0,0,1,0,0],
    ],
]
 
SOLUTIONS = [
    [
        [5,3,4,6,7,8,9,1,2],[6,7,2,1,9,5,3,4,8],[1,9,8,3,4,2,5,6,7],
        [8,5,9,7,6,1,4,2,3],[4,2,6,8,5,3,7,9,1],[7,1,3,9,2,4,8,5,6],
        [9,6,1,5,3,7,2,8,4],[2,8,7,4,1,9,6,3,5],[3,4,5,2,8,6,1,7,9],
    ],
    [
        [4,3,5,2,6,9,7,8,1],[6,8,2,5,7,1,4,9,3],[1,9,7,8,3,4,5,6,2],
        [8,2,6,1,9,5,3,4,7],[3,7,4,6,8,2,9,1,5],[9,5,1,7,4,3,6,2,8],
        [5,1,9,3,2,6,8,7,4],[2,4,8,9,5,7,1,3,6],[7,6,3,4,1,8,2,5,9],
    ],
    [
        [5,8,1,6,7,2,4,3,9],[7,9,2,8,4,3,6,5,1],[3,6,4,5,9,1,7,8,2],
        [4,3,8,9,5,7,2,1,6],[2,5,6,1,8,4,9,7,3],[1,7,9,3,2,6,8,4,5],
        [8,4,5,2,1,9,3,6,7],[9,1,3,7,6,8,5,2,4],[6,2,7,4,3,5,1,9,8],
    ],
]
 
puzzle = None
solution = None
user_grid = None
fixed = None
sel_r, sel_c = -1, -1
errors = None
solved = False
 
def new_game():
    global puzzle, solution, user_grid, fixed, sel_r, sel_c, errors, solved
    idx = random.randint(0, len(PUZZLES) - 1)
    puzzle = [row[:] for row in PUZZLES[idx]]
    solution = [row[:] for row in SOLUTIONS[idx]]
    user_grid = [row[:] for row in puzzle]
    fixed = [[puzzle[r][c] != 0 for c in range(9)] for r in range(9)]
    sel_r, sel_c = -1, -1
    errors = [[False] * 9 for _ in range(9)]
    solved = False
 
def check_errors():
    global errors, solved
    errors = [[False] * 9 for _ in range(9)]
    full = True
    for r in range(9):
        for c in range(9):
            if user_grid[r][c] == 0:
                full = False
            elif not fixed[r][c] and user_grid[r][c] != solution[r][c]:
                errors[r][c] = True
    if full and not any(errors[r][c] for r in range(9) for c in range(9)):
        solved = True
 
def draw():
    screen.fill((245, 245, 250))
    font = pygame.font.Font(None, 30)
    title = font.render("Sudoku", True, (50, 50, 50))
    screen.blit(title, title.get_rect(center=(W // 2, 25)))
 
    if solved:
        sf = pygame.font.Font(None, 28)
        st = sf.render("Solved!", True, (0, 160, 0))
        screen.blit(st, st.get_rect(center=(W // 2, 47)))
 
    nf = pygame.font.Font(None, 28)
    for r in range(9):
        for c in range(9):
            x = OX + c * CELL
            y = OY + r * CELL
            if r == sel_r and c == sel_c:
                pygame.draw.rect(screen, (200, 220, 255), (x, y, CELL, CELL))
            elif (r // 3 + c // 3) % 2 == 0:
                pygame.draw.rect(screen, (230, 230, 240), (x, y, CELL, CELL))
            else:
                pygame.draw.rect(screen, (255, 255, 255), (x, y, CELL, CELL))
            pygame.draw.rect(screen, (180, 180, 180), (x, y, CELL, CELL), 1)
            val = user_grid[r][c]
            if val != 0:
                if errors[r][c]:
                    color = (220, 50, 50)
                elif fixed[r][c]:
                    color = (30, 30, 30)
                else:
                    color = (30, 80, 200)
                t = nf.render(str(val), True, color)
                screen.blit(t, t.get_rect(center=(x + CELL // 2, y + CELL // 2)))
 
    for i in range(4):
        lx = OX + i * 3 * CELL
        pygame.draw.line(screen, (40, 40, 40), (lx, OY), (lx, OY + 9 * CELL), 2)
    for i in range(4):
        ly = OY + i * 3 * CELL
        pygame.draw.line(screen, (40, 40, 40), (OX, ly), (OX + 9 * CELL, ly), 2)
 
    num_rects = []
    nbw = 38
    total = 9 * nbw + 8 * 3
    nx_start = (W - total) // 2
    for i in range(9):
        nx = nx_start + i * (nbw + 3)
        rect = pygame.Rect(nx, NUM_Y, nbw, BTN_H)
        pygame.draw.rect(screen, (70, 130, 180), rect, border_radius=6)
        nt = nf.render(str(i + 1), True, (255, 255, 255))
        screen.blit(nt, nt.get_rect(center=rect.center))
        num_rects.append(rect)
 
    bf = pygame.font.Font(None, 24)
    check_rect = pygame.Rect(W // 2 - 120, BTN_Y, 100, 38)
    pygame.draw.rect(screen, (80, 160, 80), check_rect, border_radius=8)
    ct = bf.render("Check", True, (255, 255, 255))
    screen.blit(ct, ct.get_rect(center=check_rect.center))
 
    new_rect = pygame.Rect(W // 2 + 20, BTN_Y, 100, 38)
    pygame.draw.rect(screen, (180, 100, 60), new_rect, border_radius=8)
    nt2 = bf.render("New", True, (255, 255, 255))
    screen.blit(nt2, nt2.get_rect(center=new_rect.center))
 
    clr_rect = pygame.Rect(W // 2 - 35, BTN_Y + 48, 70, 34)
    pygame.draw.rect(screen, (150, 150, 160), clr_rect, border_radius=6)
    clt = bf.render("Clear", True, (255, 255, 255))
    screen.blit(clt, clt.get_rect(center=clr_rect.center))
 
    pygame.display.flip()
    return num_rects, check_rect, new_rect, clr_rect
 
new_game()
num_rects, check_rect, new_rect, clr_rect = draw()
 
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            mx, my = event.pos
            if new_rect.collidepoint(mx, my):
                new_game()
                num_rects, check_rect, new_rect, clr_rect = draw()
                continue
            if check_rect.collidepoint(mx, my):
                check_errors()
                num_rects, check_rect, new_rect, clr_rect = draw()
                continue
            if clr_rect.collidepoint(mx, my):
                if 0 <= sel_r < 9 and 0 <= sel_c < 9 and not fixed[sel_r][sel_c]:
                    user_grid[sel_r][sel_c] = 0
                    errors[sel_r][sel_c] = False
                    num_rects, check_rect, new_rect, clr_rect = draw()
                continue
            if not solved:
                for i, rect in enumerate(num_rects):
                    if rect.collidepoint(mx, my):
                        if 0 <= sel_r < 9 and 0 <= sel_c < 9 and not fixed[sel_r][sel_c]:
                            user_grid[sel_r][sel_c] = i + 1
                            errors[sel_r][sel_c] = False
                        num_rects, check_rect, new_rect, clr_rect = draw()
                        break
                else:
                    c = (mx - OX) // CELL
                    r = (my - OY) // CELL
                    if 0 <= r < 9 and 0 <= c < 9:
                        sel_r, sel_c = r, c
                    else:
                        sel_r, sel_c = -1, -1
                    num_rects, check_rect, new_rect, clr_rect = draw()
 
    pygame.time.wait(30)
 
pygame.quit()
 