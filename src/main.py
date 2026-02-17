import pygame
import random
import sys

# ---------------- INIT ----------------
pygame.init()
pygame.mixer.init()

WIDTH, HEIGHT = 700, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Guess The Number 🎮")

clock = pygame.time.Clock()

# ---------------- LOAD SOUNDS ----------------
win_sound = pygame.mixer.Sound("sounds/win.wav")
lose_sound = pygame.mixer.Sound("sounds/lose.wav")
type_sound = pygame.mixer.Sound("sounds/type.wav")

# ---------------- FONTS ----------------
FONT = pygame.font.SysFont("arial", 32)
BIG = pygame.font.SysFont("arial", 45)

# ---------------- GAME VARIABLES ----------------
secret = random.randint(1, 50)
message = "Guess number between 1 - 50"
user_text = ""
attempts = 5
game_over = False

# ---------------- DRAW FUNCTION ----------------
def draw(text, font, color, x, y):
    img = font.render(text, True, color)
    screen.blit(img, (x, y))

def reset_game():
    global secret, message, user_text, attempts, game_over
    secret = random.randint(1, 50)
    message = "Guess number between 1 - 50"
    user_text = ""
    attempts = 5
    game_over = False

# ---------------- MAIN LOOP ----------------
while True:
    screen.fill((20, 25, 40))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:

            # Restart
            if game_over and event.key == pygame.K_r:
                reset_game()

            # Typing
            elif not game_over:

                if event.key == pygame.K_RETURN:
                    if user_text.isdigit():
                        guess = int(user_text)

                        if guess < secret:
                            message = "Too Low!"
                            attempts -= 1

                        elif guess > secret:
                            message = "Too High!"
                            attempts -= 1

                        else:
                            message = "Correct! You Win!"
                            win_sound.play()
                            game_over = True

                        user_text = ""

                        if attempts == 0 and not game_over:
                            message = f"💀 Game Over! Number was {secret}"
                            lose_sound.play()
                            game_over = True

                elif event.key == pygame.K_BACKSPACE:
                    user_text = user_text[:-1]

                else:
                    if event.unicode.isdigit():
                        user_text += event.unicode
                        type_sound.play()

    # ---------------- UI ----------------
    draw(message, BIG, (0,255,150), 120, 70)
    draw("Your Guess:", FONT, (255,255,255), 170, 200)

    pygame.draw.rect(screen, (220,220,220), (350,195,140,45))
    draw(user_text, FONT, (0,0,0), 360, 200)

    draw(f"Attempts Left: {attempts}", FONT, (255,120,120), 230, 300)

    if game_over:
        draw("Press R to Restart", FONT, (255,255,0), 220, 360)

    pygame.display.update()
    clock.tick(60)