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

front_face = 0
right_face = 1
back_face = 2
left_face = 3
top_face = 4
bottom_face = 5

rotate_top = 0
rotate_bottom = 2
rotate_left = 0
rotate_right = 2
rotate_rare = 0
rotate_front = 2


status_input = np.array([
    [
        [1, 1, 1],
        [1, 1, 1],
        [1, 1, 1]
    ],
    [
        [2, 2, 2],
        [2, 2, 2],
        [2, 2, 2]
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
    ],
    [
        [5, 5, 5],
        [5, 5, 5],
        [5, 5, 5]
    ],
    [
        [6, 6, 6],
        [6, 6, 6],
        [6, 6, 6]
    ]
])


# status_input = np.array([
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
# status_input = np.array([
#     [
#         [2, 2, 2,],
#   [1, 1, 1,],
#   [1, 1, 1,]],

#  [[3, 3, 3,],
#   [2, 2, 2,],
#   [2, 2, 2,]],

#  [[4, 4, 4,],
#   [3, 3, 3,],
#   [3, 3, 3,]],

#  [[1, 1, 1,],
#   [4, 4, 4,],
#   [4, 4, 4,]],

#  [[5, 5, 5,],
#   [5, 5, 5,],
#   [5, 5, 5,]],

#  [[6, 6, 6,],
#   [6, 6, 6,],
#   [6, 6, 6,]]]
# 
# )


# Move - Top, Middle(Top & Bottom), Bottom, Left, Middle(Left and Right), Right, Front, Middle(Front and Back), Back

#Top ---------------------------------------
# status2 = np.zeros((6, 3, 3))

def move(check, arr, rotate_index, rotate_face, non_rotate_face, input_status):
    output_status = np.zeros((6, 3, 3))
    for i in range(4):
        for j in range(3):
            output_status[arr[np.mod(i,4)],rotate_index,j] = input_status[arr[np.mod(i+1,4)],rotate_index,j]
    
    for i in range(4):
        for j in range(3):
            for k in range(3):
                if j==rotate_index:
                    continue
                output_status[i,j,k]=input_status[i,j,k]

    for i in range(3):
        for j in range(3):
            if check==0:
                output_status[rotate_face, j, 2-i] = input_status[rotate_face, i, j] 
            if check==1:
                output_status[rotate_face, 2-j, i] = input_status[rotate_face, i, j] 

    for i in range(3):
        for j in range(3):
            output_status[non_rotate_face,i,j] = input_status[non_rotate_face,i,j]
    return output_status

status = move(0,np.array([0, 1, 2, 3]),0,4,5,status_input)
# print(status)
# status_out = status
# # print(status1)
# status = move(0,np.array([0, 1, 2, 3]),0,4,5,status)
# print(status)
# status = move(0,np.array([0, 1, 2, 3]),0,4,5,status)
# print(status)
# status = move(0,np.array([0, 1, 2, 3]),0,4,5,status)

# status = move(1,np.array([3, 2, 1, 0]),0,4,5,status)
# status = move(0,np.array([0, 1, 2, 3]),0,4,5,status)
status = move(0,np.array([0, 1, 2, 3]),rotate_top,top_face,bottom_face,status)
status = move(0, np.array([0, 1, 2, 3]), rotate_bottom, bottom_face, top_face, status)

#bottom
# status = move(np.array([0, 1, 2, 3]),2,4,5,status)
# status = move(np.array([0, 1, 2, 3]),2,4,5,status)
# status = move(np.array([3, 2, 1, 0]),2,4,5,status)

print(status)


# #changed row
# for i in range(4):
#     for j in range(3):
#         status2[np.mod(i,4),0,j] = status[np.mod(i+1,4),0,j]

# #unchanged rows
# for i in range(4):
#     for j in range(3):
#         for k in range(3):
#             if j==0:
#                 break
#             status2[i,j,k]=status[i,j,k]

# #changed top
# for i in range(3):
#     for j in range(3):
#         status2[4, j, 2-i] = status[4, i, j] 

# #unchanged bottom
# for i in range(1):
#     for j in range(3):
#         for k in range(3):
#             status2[5,j,k] = status[5,j,k]

# print(status2)

# # status = status2
# print(status)

# #Top inverse --------------------------------------------------
# status3 = np.zeros((6, 3, 3))
# for i in range(4):
#     print(i)
#     for j in range(3):
#         status3[np.mod(i,4),0,j] = status[np.mod((i-1)+4,4),0,j]

# for i in range(4):
#     for j in range(3):
#         for k in range(3):
#             if j==0:
#                 break
#             status3[i,j,k]=status[i,j,k]

# for i in range(3):
#     for j in range(3):
#         status3[4, 2-j, i] = status[4, i, j] 

# for i in range(1):
#     for j in range(3):
#         for k in range(3):
#             status3[5,j,k] = status[5,j,k]

# # status = status3
# print(status3) 

# #Bottom inverse---------------------------------------
# status4 = np.zeros((6, 3, 3))
# #changed row
# for i in range(4):
#     for j in range(3):
#         status4[np.mod(i,4),2,j] = status[np.mod(i+1,4),2,j]

# #unchanged rows
# for i in range(4):
#     for j in range(3):
#         for k in range(3):
#             if j==2:
#                 break
#             status4[i,j,k]=status[i,j,k]

# #changed bottom
# for i in range(3):
#     for j in range(3):
#         status4[5, j, 2-i] = status[5, i, j] 

# #unchanged top
# for i in range(1):
#     for j in range(3):
#         for k in range(3):
#             status4[4,j,k] = status[4,j,k]

# print("Shahinur1")
# print(status4)
# # status = status4

# #Bottom---------------------------------------
# status5 = np.zeros((6, 3, 3))
# for i in range(4):
#     print(i)
#     for j in range(3):
#         status5[np.mod(i,4),2,j] = status[np.mod((i-1)+4,4),2,j]

# for i in range(4):
#     for j in range(3):
#         for k in range(3):
#             if j==2:
#                 break
#             status5[i,j,k]=status[i,j,k]

# for i in range(3):
#     for j in range(3):
#         status5[5, 2-j, i] = status[5, i, j] 

# for i in range(1):
#     for j in range(3):
#         for k in range(3):
#             status5[4,j,k] = status[4,j,k]

# print(status5)
# # status = status5


# #Right-------------------
# status6 = np.zeros((6, 3, 3))
# rt =np.array([0, 4, 2, 5])

# #changed row
# # for i in range(3):
# #     status6[0,i,2] = status[5,i,2]
# #     status6[4,i,2] = status[0,i,2]
# #     status6[2,i,2] = status[4,i,2]
# #     status6[5,i,2] = status[0,i,2]
# # for i in range(3):
# #     status6[0,i,2] = status[5,i,2]
# #     status6[4,i,2] = status[0,i,2]
# #     status6[2,i,2] = status[4,i,2]
# #     status6[5,i,2] = status[0,i,2]
# for i in range(4):
#     for j in range(3):
#         print("Sa")
#         status6[rt[np.mod(i,4)],j,2] = status[rt[np.mod(i+3,4)],j,2]

# #unchanged rows
# for i in range(4):
#     for j in range(3):
#         for k in range(3):
#             if k==2:
#                 break
#             status6[rt[i],j,k]=status[rt[i],j,k]

# #changed top
# for i in range(3):
#     for j in range(3):
#         status6[1, j, 2-i] = status[1, i, j] 

# #unchanged bottom
# for i in range(1):
#     for j in range(3):
#         for k in range(3):
#             status6[3,j,k] = status[3,j,k]

# print(status6)
# # status = status6
    



# #Right inverse-------------------
# status7 = np.zeros((6, 3, 3))
# rtr =np.array([5, 2, 4, 0])

# #changed row
# for i in range(4):
#     for j in range(3):
#         print("Sa2")
#         status7[rtr[np.mod(i,4)],j,2] = status[rtr[np.mod(i+3,4)],j,2]

# #unchanged rows
# for i in range(4):
#     for j in range(3):
#         for k in range(3):
#             if k==2:
#                 break
#             status7[rtr[i],j,k]=status[rtr[i],j,k]

# #changed top
# for i in range(3):
#     for j in range(3):
#         # status7[3, j, 2-i] = status[3, i, j] 
#         status7[1, 2-j, i] = status[1, i, j] 

# #unchanged bottom
# for i in range(1):
#     for j in range(3):
#         for k in range(3):
#             status7[3,j,k] = status[3,j,k]

# print(status7)
# # status = status7

# #Left reverse-------------------
# status8 = np.zeros((6, 3, 3))
# rt =np.array([0, 4, 2, 5])

# #changed row
# for i in range(4):
#     for j in range(3):
#         print("Sa")
#         status8[rt[np.mod(i,4)],j,0] = status[rt[np.mod(i+3,4)],j,0]

# #unchanged rows
# for i in range(4):
#     for j in range(3):
#         for k in range(3):
#             if k==0:
#                 continue
#             status8[rt[i],j,k]=status[rt[i],j,k]

# #changed top
# for i in range(3):
#     for j in range(3):
#         status8[3, j, 2-i] = status[3, i, j] 

# #unchanged bottom
# for i in range(1):
#     for j in range(3):
#         for k in range(3):
#             status8[1,j,k] = status[1,j,k]

# print(status8)
# # status = status8


# #Left-------------------
# status9 = np.zeros((6, 3, 3))
# rtr =np.array([5, 2, 4, 0])

# #changed row
# for i in range(4):
#     for j in range(3):
#         print("Sa2")
#         status9[rtr[np.mod(i,4)],j,0] = status[rtr[np.mod(i+3,4)],j,0]

# #unchanged rows
# for i in range(4):
#     for j in range(3):
#         for k in range(3):
#             if k==0:
#                 continue
#             status9[rtr[i],j,k]=status[rtr[i],j,k]

# #changed top
# for i in range(3):
#     for j in range(3):
#         # status7[3, j, 2-i] = status[3, i, j] 
#         status9[3, 2-j, i] = status[3, i, j] 

# #unchanged bottom
# for i in range(1):
#     for j in range(3):
#         for k in range(3):
#             status9[1,j,k] = status[1,j,k]

# print(status9)
# status = status9
    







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
