import numpy as np
import pygame
import asyncio
import platform

# Green - 1 - Front
# Red - 2 -  Right
# Blue - 3 - Back
# Orange - 4 - Left
# White - 5 - Top 
# Yellow - 6 - Bottom

# Initialize Pygame
pygame.init()

# Grid and window settings
GRID_SIZE_Width = 12 
GRID_SIZE_Height = 9  # 10x10 grid
CELL_SIZE = 50
WINDOW_SIZE_Width = GRID_SIZE_Width * CELL_SIZE
WINDOW_SIZE_Height = GRID_SIZE_Height * CELL_SIZE
screen = pygame.display.set_mode((WINDOW_SIZE_Width, WINDOW_SIZE_Height))
pygame.display.set_caption("Color Grid by Digit")

# Color mapping for digits 0-9
COLORS = {   
    1: (0, 255, 0),      # Green
    2: (255, 0, 0),      # Red
    3: (0, 0, 255),      # Blue   
    4: (255, 165, 0),    # Orange
    # 5: (255, 255, 220),  # White
    5: (217, 213, 213),  # White
    6: (255, 255, 0),    # Yellow
}


status = np.array([
    [
        # [1, 1, 1],
        # [1, 1, 1],
        # [1, 1, 1]

        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ],
    [
        [2, 2, 2],
        [2, 2, 2],
        [2, 2, 2]

        # [1, 2, 3],
        # [4, 5, 6],
        # [7, 8, 9]
    ],
    [
        [3, 3, 3],
        [3, 3, 3],
        [3, 3, 3]
    ],
    [
        [4, 4, 4],
        [4, 4, 4],
        [4, 4, 4]
                
        # [1, 2, 3],
        # [4, 5, 6],
        # [7, 8, 9]
    ],
    [
        [5, 5, 5],
        [5, 5, 5],
        [5, 5, 5]

        # [1, 2, 3],
        # [4, 5, 6],
        # [7, 8, 9]

    ],
    [
        [6, 6, 6],
        [6, 6, 6],
        [6, 6, 6]

        # [1, 2, 3],
        # [4, 5, 6],
        # [7, 8, 9]
    ]
])

# [1, 2, 3],
        # [4, 5, 6],
        # [2, 3, 5]


# status = np.array([
#     [
#         [1, 1, 1],
#         [1, 1, 1],
#         [1, 1, 1]
#     ],
#     [
#         [2, 2, 2],
#         [2, 2, 2],
#         [2, 2, 2]
#     ],
#     [
#         [3, 3, 3],
#         [3, 3, 3],
#         [3, 3, 3]
#     ],
#     [
#         [4, 4, 4],
#         [4, 4, 4],
#         [4, 4, 4]
#     ],
#     [
#         [5, 5, 5],
#         [5, 5, 5],
#         [5, 5, 5]
#     ],
#     [
#         [6, 6, 6],
#         [6, 6, 6],
#         [6, 6, 6]
#     ]
# ])


# status = np.array([
#     [
#         [11, 12, 13],
#         [14, 15, 16],
#         [17, 18, 19]
#     ],
#     [
#         [21, 22, 23],
#         [24, 25, 26],
#         [27, 28, 29]
#     ],
#     [
#         [31, 32, 33],
#         [34, 35, 36],
#         [37, 38, 39]
#     ],
#     [
#         [41, 42, 43],
#         [44, 45, 46],
#         [47, 48, 49]
#     ],
#     [
#         [51, 52, 53],
#         [54, 55, 56],
#         [57, 58, 59]
#     ],
#     [
#         [61, 62, 63],
#         [64, 65, 66],
#         [67, 68, 69]
#     ]
# ])


# Move - Top, Bottom, Left, Right, Front, Back

#Top-----------------------------------------------
status2 = np.zeros((6, 3, 3))

#changed row
for i in range(3):
    status2[0,0,i] = status[1,0,i]
    status2[1,0,i] = status[2,0,i]
    status2[2,0,i] = status[3,0,i]
    status2[3,0,i] = status[0,0,i]

#unchanged rows
for i in range(4):
    for j in range(3):
        for k in range(3):
            if j==0:
                continue
            status2[i,j,k]=status[i,j,k]

#changed top
status2[4,0,2]=status[4,0,0]
status2[4,1,2]=status[4,0,1]
status2[4,2,2]=status[4,0,2]
status2[4,0,1]=status[4,1,0]
status2[4,1,1]=status[4,1,1]
status2[4,2,1]=status[4,1,2]
status2[4,0,0]=status[4,2,0]
status2[4,1,0]=status[4,2,1]
status2[4,2,0]=status[4,2,2]

#unchanged bottom
for j in range(3):
    for k in range(3):
        status2[5,j,k] = status[5,j,k]

print(status2)
# status = status2


#Top inverse --------------------------
status3 = np.zeros((6, 3, 3))

#changed row
for i in range(3):
    status3[0,0,i] = status[3,0,i]
    status3[1,0,i] = status[0,0,i]
    status3[2,0,i] = status[1,0,i]
    status3[3,0,i] = status[2,0,i]

#unchanged rows
for i in range(4):
    for j in range(3):
        for k in range(3):
            if j==0:
                continue
            status3[i,j,k]=status[i,j,k]

#changed top
status3[4,2,0]=status[4,0,0]
status3[4,1,0]=status[4,0,1]
status3[4,0,0]=status[4,0,2]
status3[4,2,1]=status[4,1,0]
status3[4,1,1]=status[4,1,1]
status3[4,0,1]=status[4,1,2]
status3[4,2,2]=status[4,2,0]
status3[4,1,2]=status[4,2,1]
status3[4,0,2]=status[4,2,2]

#unchanged bottom
for j in range(3):
    for k in range(3):
        status3[5,j,k] = status[5,j,k]

print(status3) 
# status = status3


#Bottom---------------------------------------
status4 = np.zeros((6, 3, 3))

#changed row
for i in range(3):
    status4[0,2,i] = status[3,2,i]
    status4[1,2,i] = status[0,2,i]
    status4[2,2,i] = status[1,2,i]
    status4[3,2,i] = status[2,2,i]

#unchanged rows
for i in range(4):
    for j in range(3):
        for k in range(3):
            if j==2:
                continue
            status4[i,j,k]=status[i,j,k]

#changed bottom
status4[5,0,2]=status[5,0,0]
status4[5,1,2]=status[5,0,1]
status4[5,2,2]=status[5,0,2]
status4[5,0,1]=status[5,1,0]
status4[5,1,1]=status[5,1,1]
status4[5,2,1]=status[5,1,2]
status4[5,0,0]=status[5,2,0]
status4[5,1,0]=status[5,2,1]
status4[5,2,0]=status[5,2,2]

#unchanged top
for j in range(3):
    for k in range(3):
        status4[4,j,k] = status[4,j,k]

print(status4)
# status = status4


#Bottom inverse---------------------------------------
status4 = np.zeros((6, 3, 3))

#changed row
for i in range(3):
    status4[0,2,i] = status[1,2,i]
    status4[1,2,i] = status[2,2,i]
    status4[2,2,i] = status[3,2,i]
    status4[3,2,i] = status[0,2,i]

#unchanged rows
for i in range(4):
    for j in range(3):
        for k in range(3):
            if j==2:
                continue
            status4[i,j,k]=status[i,j,k]

#changed bottom
status4[5,2,0]=status[5,0,0]
status4[5,1,0]=status[5,0,1]
status4[5,0,0]=status[5,0,2]
status4[5,2,1]=status[5,1,0]
status4[5,1,1]=status[5,1,1]
status4[5,0,1]=status[5,1,2]
status4[5,2,2]=status[5,2,0]
status4[5,1,2]=status[5,2,1]
status4[5,0,2]=status[5,2,2]


#unchanged bottom
for j in range(3):
    for k in range(3):
        status4[4,j,k] = status[4,j,k]

print(status4)
# status = status4


#Right---------------------------------------
status5 = np.zeros((6, 3, 3))

#changed column
for i in range(3):
    status5[4,i,2] = status[0,i,2]
    status5[2,i,2] = status[4,i,2]
    status5[5,i,2] = status[2,i,2]
    status5[0,i,2] = status[5,i,2]


change_face = [0, 4, 2, 5]
#unchanged columns
for i in change_face:
    for j in range(3):
        for k in range(3):
            if k==2:
                continue
            status5[i,j,k]=status[i,j,k]

#changed right
status5[1,0,2]=status[1,0,0]
status5[1,1,2]=status[1,0,1]
status5[1,2,2]=status[1,0,2]
status5[1,0,1]=status[1,1,0]
status5[1,1,1]=status[1,1,1]
status5[1,2,1]=status[1,1,2]
status5[1,0,0]=status[1,2,0]
status5[1,1,0]=status[1,2,1]
status5[1,2,0]=status[1,2,2]

#unchanged left
for j in range(3):
    for k in range(3):
        status5[3,j,k] = status[3,j,k]

print(status5)
# status = status5


#Right reverse---------------------------------------
status6 = np.zeros((6, 3, 3))

#changed column
for i in range(3):
    status6[4,i,2] = status[2,i,2]
    status6[2,i,2] = status[5,i,2]
    status6[5,i,2] = status[0,i,2]
    status6[0,i,2] = status[4,i,2]


change_face = [0, 4, 2, 5]
#unchanged columns
for i in change_face:
    for j in range(3):
        for k in range(3):
            if k==2:
                continue
            status6[i,j,k]=status[i,j,k]

#changed right
status6[1,2,0]=status[1,0,0]
status6[1,1,0]=status[1,0,1]
status6[1,0,0]=status[1,0,2]
status6[1,2,1]=status[1,1,0]
status6[1,1,1]=status[1,1,1]
status6[1,0,1]=status[1,1,2]
status6[1,2,2]=status[1,2,0]
status6[1,1,2]=status[1,2,1]
status6[1,0,2]=status[1,2,2]

#unchanged left
for j in range(3):
    for k in range(3):
        status6[3,j,k] = status[3,j,k]

print(status6)
# status = status6


#Left---------------------------------------
status7 = np.zeros((6, 3, 3))

#changed column
for i in range(3):
    status7[4,i,0] = status[2,i,0]
    status7[2,i,0] = status[5,i,0]
    status7[5,i,0] = status[0,i,0]
    status7[0,i,0] = status[4,i,0]


change_face = [0, 4, 2, 5]
#unchanged columns
for i in change_face:
    for j in range(3):
        for k in range(3):
            if k==0:
                continue
            status7[i,j,k]=status[i,j,k]

#changed left
status7[3,0,2]=status[3,0,0]
status7[3,1,2]=status[3,0,1]
status7[3,2,2]=status[3,0,2]
status7[3,0,1]=status[3,1,0]
status7[3,1,1]=status[3,1,1]
status7[3,2,1]=status[3,1,2]
status7[3,0,0]=status[3,2,0]
status7[3,1,0]=status[3,2,1]
status7[3,2,0]=status[3,2,2]

#unchanged right
for j in range(3):
    for k in range(3):
        status7[1,j,k] = status[1,j,k]

print(status7)
# status = status7



#Left reverse---------------------------------------
status8 = np.zeros((6, 3, 3))

#changed column
for i in range(3):
    status8[4,i,0] = status[0,i,0]
    status8[2,i,0] = status[4,i,0]
    status8[5,i,0] = status[2,i,0]
    status8[0,i,0] = status[5,i,0]


change_face = [0, 4, 2, 5]
#unchanged columns
for i in change_face:
    for j in range(3):
        for k in range(3):
            if k==0:
                continue
            status8[i,j,k]=status[i,j,k]

#changed left
status8[3,2,0]=status[3,0,0]
status8[3,1,0]=status[3,0,1]
status8[3,0,0]=status[3,0,2]
status8[3,2,1]=status[3,1,0]
status8[3,1,1]=status[3,1,1]
status8[3,0,1]=status[3,1,2]
status8[3,2,2]=status[3,2,0]
status8[3,1,2]=status[3,2,1]
status8[3,0,2]=status[3,2,2]

#unchanged right
for j in range(3):
    for k in range(3):
        status8[1,j,k] = status[1,j,k]

print(status8)
# status = status8


#--------------------------------------------------------------------------

#Front---------------------------------------
status9 = np.zeros((6, 3, 3))

#changed row
for i in range(3):
    status9[4,2,i] = status[3,2,i]
    status9[1,2,i] = status[4,2,i]
    status9[5,2,i] = status[1,2,i]
    status9[3,2,i] = status[5,2,i]

#unchanged rows
change_face = [4, 1, 5, 3]
for i in change_face:
    for j in range(3):
        for k in range(3):
            if j==2:
                continue
            status9[i,j,k]=status[i,j,k]

#changed front
status9[0,0,2]=status[0,0,0]
status9[0,1,2]=status[0,0,1]
status9[0,2,2]=status[0,0,2]
status9[0,0,1]=status[0,1,0]
status9[0,1,1]=status[0,1,1]
status9[0,2,1]=status[0,1,2]
status9[0,0,0]=status[0,2,0]
status9[0,1,0]=status[0,2,1]
status9[0,2,0]=status[0,2,2]

#unchanged back
for j in range(3):
    for k in range(3):
        status9[2,j,k] = status[2,j,k]

print(status9)
status = status9


#Bottom inverse---------------------------------------
status4 = np.zeros((6, 3, 3))

#changed row
for i in range(3):
    status4[0,2,i] = status[1,2,i]
    status4[1,2,i] = status[2,2,i]
    status4[2,2,i] = status[3,2,i]
    status4[3,2,i] = status[0,2,i]

#unchanged rows
for i in range(4):
    for j in range(3):
        for k in range(3):
            if j==2:
                continue
            status4[i,j,k]=status[i,j,k]

#changed bottom
status4[5,2,0]=status[5,0,0]
status4[5,1,0]=status[5,0,1]
status4[5,0,0]=status[5,0,2]
status4[5,2,1]=status[5,1,0]
status4[5,1,1]=status[5,1,1]
status4[5,0,1]=status[5,1,2]
status4[5,2,2]=status[5,2,0]
status4[5,1,2]=status[5,2,1]
status4[5,0,2]=status[5,2,2]


#unchanged bottom
for j in range(3):
    for k in range(3):
        status4[4,j,k] = status[4,j,k]

print(status4)
# status = status4













grid = np.zeros((9,12))

for i in range(9):
    for j in range(12):
        if i<=2 and j<=2:
            grid[i,j]=0
        elif i<=2 and j>5:
            grid[i,j]=0
        elif i>5 and j<=2:
            grid[i,j]=0
        elif i>5 and j>5:
            grid[i,j]=0
        elif i<=2 and j<=5 and j>2:
            grid[i,j]=status[4,i,j-3]
        elif i<=5 and j<=2 and i>2:
            grid[i,j]=status[3, i-3, j]
        elif i<=5 and j<=5 and i>2 and j>2:
            grid[i,j]=status[0, i-3, j-3]
        elif i<=5 and j<=8 and i>2 and j>5:
            grid[i,j]=status[1, i-3, j-6]
        elif i<=5 and j>8 and i>2:
            grid[i,j]=status[2, i-3, j-9]
        elif i>5 and j<=5 and j>2:
            grid[i,j]=status[5, i-6, j-3]


print(grid)
grid = grid.astype(int)

# Font for displaying numbers
font = pygame.font.SysFont("arial", 36)  # Use Arial font, size 36

def draw_grid():
    screen.fill((200, 200, 200))  # Background color
    for row in range(GRID_SIZE_Height):
        for col in range(GRID_SIZE_Width):
            digit = grid[row][col]
            color = COLORS.get(digit, (255, 255, 255))  # Default to white if digit not in COLORS
            pygame.draw.rect(screen, color,
                           (col * CELL_SIZE, row * CELL_SIZE, CELL_SIZE, CELL_SIZE))
            # Draw grid lines
            pygame.draw.rect(screen, (0, 0, 0),
                           (col * CELL_SIZE, row * CELL_SIZE, CELL_SIZE, CELL_SIZE), 1)
            # Render the digit as text
            text = font.render(str(digit), True, (0, 0, 0))  # Black text
            text_rect = text.get_rect(center=(col * CELL_SIZE + CELL_SIZE // 2,
                                            row * CELL_SIZE + CELL_SIZE // 2))
            screen.blit(text, text_rect)
    pygame.display.flip()

def setup():
    draw_grid()

async def main():
    setup()
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        await asyncio.sleep(1.0 / 60)  # 60 FPS
    pygame.quit()

if platform.system() == "Emscripten":
    asyncio.ensure_future(main())
else:
    if __name__ == "__main__":
        asyncio.run(main())
