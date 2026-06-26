import pygame
class Beyblade():
    def __init__(self,player,x,y,img,angle):
        self.player = player
        self.image = pygame.image.load(img).convert_alpha()
        self.image_mirror = self.image
        self.bey = self.image
        self.rect = self.bey.get_rect()
        self.rect.x , self.rect.y = x,y
        self.rotate = 0
        self.RPM = angle
        self.mask = pygame.mask.from_surface(self.image)
            
    def move(self, screen_width, screen_height,angle,target):
        speed = 5
        botspeed= 4
        dx = 0
        dy = 0
        self.prevx,self.prevy = self.rect.x,self.rect.y
        self.image = pygame.transform.rotate(self.image_mirror,self.rotate)
        self.rect = self.image.get_rect(center=self.rect.center)
        if self.player == 0:
            if target.rect.x<=self.rect.x:
                dx -= botspeed
                self.RPM-=25
            if target.rect.x>self.rect.x:
                dx += botspeed
                self.RPM-=25
            if target.rect.y<=self.rect.y:
                dy -= botspeed
                self.RPM-=25
            if target.rect.y>self.rect.y:
                dy += botspeed
                self.RPM-=25
        key= pygame.key.get_pressed()
        if self.player == 1:

            if key[pygame.K_a]:
                self.image = pygame.transform.rotate(self.image_mirror, angle)
                dx = -speed
                self.RPM-=35
            if key[pygame.K_d]:
                self.image = pygame.transform.rotate(self.image_mirror, angle)
                dx = speed
                self.RPM-=35
            if key[pygame.K_w]:
                self.image = pygame.transform.rotate(self.image_mirror, angle)
                dy = -speed
                self.RPM-=35
            if key[pygame.K_s]:
                self.image = pygame.transform.rotate(self.image_mirror, angle)
                dy = speed
                self.RPM-=35
        if self.player == 2:

            if key[pygame.K_j]:
                self.image = pygame.transform.rotate(self.image_mirror, angle)
                dx = -speed
                self.RPM-=35
            if key[pygame.K_l]:
                self.image = pygame.transform.rotate(self.image_mirror, angle)
                dx = speed
                self.RPM-=35
            if key[pygame.K_i]:
                self.image = pygame.transform.rotate(self.image_mirror, angle)
                dy = -speed
                self.RPM-=35
            if key[pygame.K_k]:
                self.image = pygame.transform.rotate(self.image_mirror, angle)
                dy = speed
                self.RPM-=35
        if self.rect.colliderect(target.rect):
            if self.player!=0:
                if self.rect.x<=220:
                    dx= -2
                    target.rect.x+= botspeed  
                    if self.rect.y<=150:
                        dy= -2
                        target.rect.y+= botspeed  
                    else:
                        dy= +2
                        target.rect.y-= botspeed  
                if self.rect.x>220:
                    dx= +2
                    target.rect.x-= botspeed  
                    if self.rect.y<=150:
                        dy= -2
                        target.rect.y+= botspeed
                    else:
                        dy= +2
                        target.rect.y-= botspeed  
                self.RPM-=20
            if self.player==0:
                if self.rect.x<=220:
                    dx= -2.5
                    target.rect.x+= speed  
                    if self.rect.y<=150:
                        dy= -2.5
                        target.rect.y+= speed
                    else:
                        dy= +2.5
                        target.rect.y-= speed  
                if self.rect.x>220:
                    dx= +2.5
                    target.rect.x-= speed  
                    if self.rect.y<=150:
                        dy= -2.5
                        target.rect.y+= speed
                    else:
                        dy= +2.5
                        target.rect.y-= speed  
                self.RPM-=20


        if self.rect.left + dx < 0:
            dx = -self.rect.left
        if self.rect.right + dx > screen_width:
            dx = screen_width - self.rect.right
        if self.rect.top + dx < 0:
            dy = -self.rect.top
        if self.rect.bottom + dx > screen_height:
            dy = screen_height - self.rect.bottom



        self.rect.x+=dx
        self.rect.y+=dy
    def draw(self, surface,angle):
        key= pygame.key.get_pressed()
        if key == True:
            surface.blit(self.image,(self.rect.x,self.rect.y))
        else:
            self.image = pygame.transform.rotate(self.image_mirror, angle)
            self.RPM-=15
            surface.blit(self.image,(self.rect.x,self.rect.y))
