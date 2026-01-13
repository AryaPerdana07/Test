import pygame
import sys
import random
import time

pygame.init()

# Buat layar game
screen = pygame.display.set_mode((1280, 720))
pygame.display.set_caption("Reaction Time Test")

# Load gambar (sesuaikan nama file)
img_start = pygame.image.load("assets/start.png")
img_waiting = pygame.image.load("assets/waiting.png")
img_go = pygame.image.load("assets/go.png")
img_result = pygame.image.load("assets/result.png")

# State awal
state = "start"
start_time = 0
reaction_time = 0

# Untuk tulis angka hasil
font = pygame.font.Font("assets/Anton-Regular.ttf", 120)
white = (255, 255, 255)

def draw_text(text, y):
    img = font.render(text, True, white)
    rect = img.get_rect(center=(640, y))
    screen.blit(img, rect)


running = True
delay_time = 0

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        # Klik mouse
        if event.type == pygame.MOUSEBUTTONDOWN:
            if state == "start":
                # Player mulai → masuk mode tunggu
                state = "waiting"
                delay_time = time.time() + random.uniform(2, 5)

            elif state == "waiting":
                # Klik terlalu cepat → Jump Start
                state = "jump"
                reaction_time = 0

            elif state == "go":
                # Hitung reaksi
                reaction_time = (time.time() - start_time) * 1000
                state = "result"

            elif state in ("result", "jump"):
                # Klik untuk restart game
                state = "start"

    # Ubah status otomatis
    if state == "waiting":
        if time.time() >= delay_time:
            state = "go"
            start_time = time.time()

    # Tampilkan gambar sesuai state
    if state == "start":
        screen.blit(img_start, (0, 0))

    elif state == "waiting":
        screen.blit(img_waiting, (0, 0))

    elif state == "go":
        screen.blit(img_go, (0, 0))

    elif state == "result":
        screen.blit(img_result, (0, 0))
        draw_text(f"{reaction_time:.0f} ms", 450)

    elif state == "jump":
        screen.blit(img_waiting, (0, 0))
        draw_text("Jump Start!", 450)

    pygame.display.update()

