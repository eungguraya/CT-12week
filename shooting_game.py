# 13주차 간단 슈팅 게임 (pygame)
# 구조: 초기화 init() -> 메인 루프[handle_input -> update_game -> render] -> 종료
import os
import sys
import random
import pygame

# ---------- 전역 변수 ----------
화면_너비, 화면_높이 = 600, 800
FPS = 60
화면, 시계 = None, None
우주선_이미지, 적_이미지 = None, None
우주선_사각형 = None

적_수 = 5                 # Added: 실습 - 적 캐릭터 수 3 -> 5로 증가
적_목록 = []
적_속도_목록 = []

미사일_속도 = -8
미사일_목록 = []
우주선_속도 = 5


def 자원_경로(파일명):
    """py 실행 / exe 실행 모두에서 이미지 경로를 찾는다 (PyInstaller 대응)"""
    기준 = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(기준, 파일명)


def 적_생성(이미지, 위쪽_랜덤=False):
    """적 사각형과 속도를 하나 만든다"""
    x = random.randint(50, 화면_너비 - 50)
    y = random.randint(-150, -50) if 위쪽_랜덤 else 30
    사각형 = 이미지.get_rect(center=(x, y))
    속도 = random.uniform(2, 7)
    return 사각형, 속도


# ---------- 1. 게임 초기화 ----------
def init():
    global 화면, 시계, 우주선_이미지, 적_이미지
    global 우주선_사각형, 적_목록, 적_속도_목록, 미사일_목록

    pygame.init()
    화면 = pygame.display.set_mode((화면_너비, 화면_높이))
    pygame.display.set_caption("간단 슈팅 게임")
    시계 = pygame.time.Clock()

    # 이미지 불러오기 (실패 시 종료)
    try:
        우주선_이미지 = pygame.image.load(자원_경로("img1.png")).convert_alpha()
        적_이미지 = pygame.image.load(자원_경로("img2.png")).convert_alpha()
    except Exception as 오류:
        print("이미지를 불러올 수 없습니다:", 오류)
        pygame.quit()
        sys.exit()

    # 우주선 초기 위치: 하단 중앙
    우주선_사각형 = 우주선_이미지.get_rect(center=(화면_너비 // 2, 화면_높이 - 60))

    # 적 초기 위치(상단 랜덤 x좌표)와 랜덤 속도
    적_목록 = []
    적_속도_목록 = []
    for _ in range(적_수):
        사각형, 속도 = 적_생성(적_이미지)
        적_목록.append(사각형)
        적_속도_목록.append(속도)

    # Added: 미사일 목록 초기화
    미사일_목록 = []


# ---------- 2. 입력 처리 ----------
def handle_input():
    # 이벤트 처리: 종료, 스페이스바(미사일 발사)
    for 이벤트 in pygame.event.get():
        if 이벤트.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        elif 이벤트.type == pygame.KEYDOWN:          # Added: 키를 누를 때만 동작
            if 이벤트.key == pygame.K_SPACE:
                미사일 = pygame.Rect(0, 0, 5, 15)     # Added: 미사일 생성
                미사일.centerx = 우주선_사각형.centerx
                미사일.bottom = 우주선_사각형.top
                미사일_목록.append(미사일)

    # 좌우 방향키 (누르고 있어도 동작)
    키 = pygame.key.get_pressed()
    if 키[pygame.K_LEFT]:
        우주선_사각형.x -= 우주선_속도
    if 키[pygame.K_RIGHT]:
        우주선_사각형.x += 우주선_속도

    # Added: 화면 경계 제한
    우주선_사각형.clamp_ip(화면.get_rect())


# ---------- 3. 게임 업데이트 ----------
def update_game():
    # 적 이동: 아래로 내려오며, 화면 밖으로 나가면 위에서 다시 생성
    for i in range(len(적_목록)):
        적_목록[i].y += 적_속도_목록[i]
        if 적_목록[i].top > 화면_높이:
            사각형, 속도 = 적_생성(적_이미지, 위쪽_랜덤=True)
            적_목록[i].center = 사각형.center
            적_속도_목록[i] = 속도

    # Added: 미사일 이동, 화면 밖으로 나가면 제거
    for 미사일 in 미사일_목록[:]:
        미사일.y += 미사일_속도
        if 미사일.bottom < 0:
            미사일_목록.remove(미사일)


# ---------- 4. 출력 처리 ----------
def render():
    화면.fill((0, 0, 0))
    화면.blit(우주선_이미지, 우주선_사각형)          # 우주선 출력
    for 사각형 in 적_목록:                           # 적 출력
        화면.blit(적_이미지, 사각형)
    for 미사일 in 미사일_목록:                       # Added: 미사일 출력
        pygame.draw.rect(화면, (255, 255, 255), 미사일)
    pygame.display.flip()


# ---------- 5. 실행 ----------
def run_game():
    init()
    while True:
        handle_input()
        update_game()
        render()
        시계.tick(FPS)


if __name__ == "__main__":
    run_game()
