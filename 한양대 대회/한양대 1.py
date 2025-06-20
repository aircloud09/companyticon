import pygame
import sys

pygame.init()

# 화면 크기
SCREEN_WIDTH, SCREEN_HEIGHT = 1280, 720
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("2D 게임 시점 - 캐릭터 반전")

# 맵 이미지 로드
try:
    map_image = pygame.image.load("한양대 맵.jpg").convert()
except pygame.error as e:
    print(f"맵 로딩 실패: {e}")
    pygame.quit()
    sys.exit()

MAP_WIDTH, MAP_HEIGHT = map_image.get_size()

# 캐릭터 프레임 로드 (frame_1~8, frame_7 제외)
FRAME_WIDTH, FRAME_HEIGHT = 300,270
frame_images = []
for i in range(1, 9):
    if i == 7:
        continue
    try:
        img = pygame.image.load(f"frame_{i}.png").convert_alpha()
        img = pygame.transform.scale(img, (FRAME_WIDTH, FRAME_HEIGHT))
        frame_images.append(img)
    except pygame.error as e:
        print(f"frame_{i}.png 로딩 실패: {e}")
        pygame.quit()
        sys.exit()

# 초기 상태
frame_index = 0
frame_delay = 100  # ms
last_frame_time = pygame.time.get_ticks()

char_x, char_y = MAP_WIDTH // 2, MAP_HEIGHT // 2
MOVE_SPEED = 7.5

# 방향 저장 변수
facing_left = False

clock = pygame.time.Clock()
running = True

while running:
    current_time = pygame.time.get_ticks()
    dt = clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    dx = dy = 0

    if keys[pygame.K_a]:
        dx = -MOVE_SPEED
        facing_left = True  # 왼쪽 방향 누름
    if keys[pygame.K_d]:
        dx = MOVE_SPEED
        facing_left = False  # 오른쪽 방향 누름
    if keys[pygame.K_w]:
        dy = -MOVE_SPEED
    if keys[pygame.K_s]:
        dy = MOVE_SPEED

    # 캐릭터 이동 (맵 경계 제한)
    char_x = max(0, min(MAP_WIDTH, char_x + dx))
    char_y = max(0, min(MAP_HEIGHT, char_y + dy))

    # 카메라 위치
    cam_x = char_x - SCREEN_WIDTH // 2
    cam_y = char_y - SCREEN_HEIGHT // 2
    cam_x = max(0, min(MAP_WIDTH - SCREEN_WIDTH, cam_x))
    cam_y = max(0, min(MAP_HEIGHT - SCREEN_HEIGHT, cam_y))

    # 화면 그리기
    screen.blit(map_image, (-cam_x, -cam_y))

    # 애니메이션 프레임 전환
    if current_time - last_frame_time > frame_delay:
        frame_index = (frame_index + 1) % len(frame_images)
        last_frame_time = current_time

    # 캐릭터 출력 위치
    screen_char_x = char_x - cam_x
    screen_char_y = char_y - cam_y

    char_img = frame_images[frame_index]
    if facing_left:
        char_img = pygame.transform.flip(char_img, True, False)  # 좌우 반전

    char_rect = char_img.get_rect(center=(screen_char_x, screen_char_y))
    screen.blit(char_img, char_rect)

    pygame.display.update()

pygame.quit()
