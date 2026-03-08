import pygame
import sys, pygame


def main():
    pygame.init()

    size = width, height = 1280, 720
    speed = [1, 1]
    bgcolor = 0, 0, 0

    screen = pygame.display.set_mode(size)

    ball = pygame.image.load("ball.png")
    ballrect = (ball.get_rect())

    clock = pygame.time.Clock()
    dt = 0

    player_pos = pygame.Vector2(screen.get_width() / 2, screen.get_height() / 2)
    pygame.display.set_caption("My Game")
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()

        screen.fill(bgcolor)

        ballrect = ballrect.move(speed)
        if ballrect.left < 0 or ballrect.right > width:
            speed[0] = -speed[0]
        if ballrect.top < 0 or ballrect.bottom > height:
            speed[1] = -speed[1]
        
        screen.blit(ball, ballrect)
        pygame.draw.circle(screen, "red", player_pos, 40)


        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            player_pos.y -= 300 * dt
            if player_pos.y < 0:
                player_pos.y = height
        if keys[pygame.K_s]:
            player_pos.y += 300 * dt
            if player_pos.y > height:
                player_pos.y = 0
        if keys[pygame.K_a]:
            player_pos.x -= 300 * dt
            if player_pos.x < 0:
                player_pos.x = width
        if keys[pygame.K_d]:
            player_pos.x += 300 * dt
            if player_pos.x > width:
                player_pos.x = 0

        # flip() the display to put your work on screen
        pygame.display.flip()

        # limits FPS to 60
        # dt is delta time in seconds since last frame, used for framerate-
        # independent physics.
        dt = clock.tick(60) / 1000
    pygame.quit()


if __name__ == "__main__":
    main()
