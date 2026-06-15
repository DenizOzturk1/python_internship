# import pygame as pg
# import sys
# import matplotlib.pyplot as plt
# import pygal
# from pygal.style import LightGreenStyle



# def run_game():
#     pg.init()
#     screen = pg.display.set_mode((1200,800))
#     pg.display.set_caption("alien invesition")

#     while True:
#         for event in pg.event.get():
#             if event.type==pg.QUIT:
#                 sys.exit()
#         pg.display.flip()

# run_game()


# screen_dim=(1200,800)
# screen = pg.display.set_mode(screen_dim) 

# bg_color=(230,230,230)
# screen.fill(bg_color)

# screen_rect=screen.get_rect()

# screen_center=screen_rect.center
# screen_rect.left, screen_rect.right 
# screen_rect.top, screen_rect.bottom 
# screen_rect.centerx, screen_rect.centery 
# screen_rect.width, screen_rect.height 
 
# screen_rect.center  
# screen_rect.size 

# bullet_rect=pg.Rect(100,100,3,5)


# ship= pg.image.load("images/ship.bmp")
# ship_rect= ship.get_rect()
# ship_rect.midbotton = screen.rect.midbottom
# screen.blit(ship,ship_rect)

# x_values = list(range(1000))
# squares = [x**2 for x in x_values]

# plt.scatter(x_values,squares,s=10)
# plt.title("grap",fontsize=24)
# plt.xlabel("value",fontsize=15)
# plt.ylabel("square of value",fontsize=15)

# plt.tick_params(axis="both", which="major",labelsize=15)
# plt.axis=[0,1100,0,1100000]


# plt.show()


