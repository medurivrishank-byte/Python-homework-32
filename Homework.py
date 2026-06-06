import pygame
def main():
    pygame.init()
    screen_width,screen_height=800,800
    sprite_width,sprite_height=100,50
    screen=pygame.display.set_mode((screen_width,screen_height))
    pygame.display.set_caption("Using sprites with pygame")
    red=pygame.Color('red')
    blue=pygame.Color('blue')
    x=30
    y=30
    clock=pygame.time.Clock()
    done=False
    while not done:
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                done=True
        pressed=pygame.key.get_pressed()
        if pressed[pygame.K_UP]:
            y-=3
        if pressed[pygame.K_DOWN]:
            y+=3
        if pressed[pygame.K_LEFT]:
            x-=3
        if pressed[pygame.K_RIGHT]:
            x+=3
        x=min(max(0,x),screen_width-sprite_width)
        y=min(max(0,y),screen_height-sprite_height)
        screen.fill(blue)
        pygame.draw.rect(screen,(255,125,0),(400,400,100,100))
        pygame.draw.rect(screen,red,(x,y,sprite_width,sprite_height))
        pygame.display.flip()
        clock.tick(90)
    pygame.quit()
main()