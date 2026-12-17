import pygame
from sys import exit
from random import randint
import ctypes

ctypes.windll.user32.SetProcessDPIAware()
pygame.init()   #initializes all imported pygame modules

main_screen=pygame.display.set_mode((880,500))

pygame.display.set_caption("Iron Man 1")

clock=pygame.time.Clock()

speed=15
score=0
level=1


ironman1=pygame.image.load(r"C:\Users\USER1\CLASSES\PYTHONNN\pygamee\IRONMAN _GAME\ironman1.png").convert_alpha()
ironman1=pygame.transform.smoothscale_by(ironman1,0.05)
ironman2=pygame.image.load(r"C:\Users\USER1\CLASSES\PYTHONNN\pygamee\IRONMAN _GAME\ironman2.png").convert_alpha()
ironman2=pygame.transform.scale_by(ironman2,0.049)

ironmanRect=ironman1.get_rect(midtop=(85,250))

ironmanflip1=pygame.image.load(r"C:\Users\USER1\CLASSES\PYTHONNN\pygamee\IRONMAN _GAME\ironmanflip1.png").convert_alpha()
ironmanflip1=pygame.transform.smoothscale_by(ironmanflip1,0.05)
ironmanflip2=pygame.image.load(r"C:\Users\USER1\CLASSES\PYTHONNN\pygamee\IRONMAN _GAME\ironmanflip2.png").convert_alpha()
ironmanflip2=pygame.transform.smoothscale_by(ironmanflip2,0.049)



logo=pygame.image.load(r"C:\Users\USER1\CLASSES\PYTHONNN\pygamee\IRONMAN _GAME\logo.png").convert_alpha()
logo=pygame.transform.smoothscale_by(logo,0.3)
logoRect=logo.get_rect(center=(440,250))
base_background=pygame.image.load(r"C:\Users\USER1\CLASSES\PYTHONNN\pygamee\IRONMAN _GAME\city_bg.png").convert_alpha()
background=pygame.transform.scale_by(base_background,0.8)
backgroundRect=background.get_rect(topleft=(0,0))



meteor=pygame.image.load(r"C:\Users\USER1\CLASSES\PYTHONNN\pygamee\IRONMAN _GAME\meteor.png").convert_alpha()
meteor=pygame.transform.smoothscale_by(meteor,0.25)
meteorRect=meteor.get_rect(center=(950,randint(50,430)))

meteor2=meteor
meteorRect2=meteor2.get_rect(center=(950,randint(50,430)))


t=-1


font=pygame.font.Font(r"C:\Users\USER1\CLASSES\PYTHONNN\pygamee\IRONMAN _GAME\feature_font.ttf",40)

textSurf=font.render("Press Space to start ",False,"orange")
textRect=textSurf.get_rect(midtop=(445,350))

scoreSurf=font.render(f"Score: {score}",False,"#D2C830")
scoreRect=scoreSurf.get_rect(midbottom=(440,50))

lvlSurf=font.render(f"Level: {level}",False,"#1C0A45")
if score>=20 :
    lvlRect=lvlSurf.get_rect(midbottom=(800,50)) 
else:
    lvlRect=lvlSurf.get_rect(midbottom=(770,50)) 




start_sound=pygame.mixer.Sound(r"C:\Users\USER1\CLASSES\PYTHONNN\pygamee\IRONMAN _GAME\game_theme.mp3")
start_sound.set_volume(0.3)
# game_sound=pygame.mixer.Sound(r"C:\Users\USER1\CLASSES\PYTHONNN\pygamee\IRONMAN _GAME\game_theme.mp3")
# game_sound.set_volume(0.3)
# game_sound.play(loops=-1)
blast_sound=pygame.mixer.Sound(r"C:\Users\USER1\CLASSES\PYTHONNN\pygamee\IRONMAN _GAME\blast.mp3")
blast_sound.set_volume(0.7)
start_sound.play()

# def play2():
#     global y
#     if y==1:
#         game_sound.play()
blink=True

rev=False

running=False

turn=0

x=1
y=1
while True:
    t+=1
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()
            exit()
        keys=pygame.key.get_pressed()
        if keys[pygame.K_SPACE]:
            running=True



    if t%30==0:
        blink=not blink
        
    if not running:
        x+=1
        y=1
        rev=False
        main_screen.fill("black")
        main_screen.blit(logo,logoRect)

        if turn==1:
            main_screen.blit(scoreSurf,scoreRect)
            main_screen.blit(lvlSurf,lvlRect)


        
        if blink==True:
            textSurf=font.render("Press Space to start ",False,"#000000")
        else:
            textSurf=font.render("Press Space to start ",False,"#6A0707")
        
        main_screen.blit(textSurf,textRect)

        score=0

        meteorRect.x , meteorRect2.x=950,1400
        meteorRect2.y=randint(0,430)
        meteorRect.y=randint(0,430)
        ironmanRect.x,ironmanRect.y=50,250
        





    else:  # Running
        x=1
        y+=1
        main_screen.blit(background,backgroundRect)
        if rev:
            if blink:
                main_screen.blit(ironmanflip1,ironmanRect)  
            else:
                main_screen.blit(ironmanflip2,ironmanRect)  
        else:
            if blink:
                main_screen.blit(ironman1,ironmanRect)
            else:
                main_screen.blit(ironman2,ironmanRect)


        main_screen.blit(meteor,meteorRect)
        main_screen.blit(meteor2,meteorRect2)

        scoreSurf=font.render(f"Score: {score}",False,"#D2C830")
        main_screen.blit(scoreSurf,scoreRect)
        
        lvlSurf=font.render(f"Level: {level}",False,"#89130F")
        main_screen.blit(lvlSurf,lvlRect)

        meteorRect.x-=speed
        meteorRect2.x-=speed


        if meteorRect.x<-100:
            score+=1     
            meteorRect.x=950
            meteorRect.y=ironmanRect.y

        if meteorRect2.x<-100:
            score+=1
            meteorRect2.x=950
            meteorRect2.y=randint(50,430)


        if ironmanRect.colliderect(meteorRect) or ironmanRect.colliderect(meteorRect2):
            running=False
            turn=1
            blast_sound.play()



        if (keys[pygame.K_UP] or keys[pygame.K_w]) and ironmanRect.y>10:
            ironmanRect.y-=speed
        if (keys[pygame.K_DOWN] or keys[pygame.K_s]) and ironmanRect.y<440:
            ironmanRect.y+=speed
        if (keys[pygame.K_LEFT] or keys[pygame.K_a]) and ironmanRect.x>7:
            rev=True
            ironmanRect.x-=speed
        if (keys[pygame.K_RIGHT] or keys[pygame.K_d]) and ironmanRect.x<730:
            ironmanRect.x+=speed
            rev=False

        if 0<=score<10:
            level=1
            speed=15
        elif 10<=score<15:
            level=2
            speed=20
        elif 15<=score<20:
            level=3
            speed=25
        elif 20<=score<30:
            level="Adv."
            speed=30
        else:
            speed=40

    pygame.display.update()
    clock.tick(80)
