import random
import  pygame
#########################################################################################################
#기본 초기화 (반드시 해야 하는 것들)

pygame.init()  

# 화면크기설정
screen_width=480
screen_height=640
screen = pygame.display.set_mode((screen_width, screen_height))

#배경넣기
background=pygame.image.load("C:\\csy\\09_phthon\\pygame1\\bg.jpg")

#캐릭터 넣기
character=pygame.image.load("C:\\csy\\09_phthon\\pygame1\\cha.png")
character = character.convert_alpha()  # 투명배경 있을 경우 권장
character_original = character  # 원본 저장
character_size=character.get_rect().size #이미지 크기를 구해옴
character_width=character_size[0] #캐릭터의 가로 크기
character_height=character_size[1] #캐릭터의 세로 크기
character_x_pos=(screen_width/2)-(character_width/2) #화면 정 가운데 부분
character_y_pos=screen_height - (character_height - -50) # 화면 세로 크기 가장 아랫 부분

#적캐릭터
enemy=pygame.image.load("C:\\csy\\09_phthon\\pygame1\\enemy.png")
enemy_size=enemy.get_rect().size #이미지 크기를 구해옴
enemy_width=enemy_size[0] #캐릭터의 가로 크기
enemy_height=enemy_size[1] #캐릭터의 세로 크기
enemy_x_pos=random.randint(0, screen_width - enemy_width)
enemy_y_pos=0

enemy_speed = 10

#이동할 좌표
to_x = 0

#방향 좌표
direction = "left" #기본 방향

#속도
character_speed = 10


# 화면 타이틀 설정
pygame.display.set_caption("Game1") #게임 이름

#fps
clock =pygame.time.Clock()

#폰트 정의
game_font = pygame.font.Font(None, 40) #폰트객체 생성(폰트패밀리,크기)

#총 시간
total_time = 20

#시간 정보
start_ticks = pygame.time.get_ticks()

#########################################################################################################
#1. 사용자 게임 초기화(배경, 게임이미지, 좌표, 속도, 폰트 등)

running= True 
while running:
    dt = clock.tick(60)  #게임 화면의 초당 프레임 수를 설정 숫자가 낮으면 느려지고 높으면 빨라짐
   
    #2.이벤트 처리 (키보드, 마우스 등)
    for event in pygame.event.get(): 
        if event.type == pygame.QUIT: 
            running = False 
        if event.type == pygame.KEYDOWN: #키가 눌러졌는지 확인
            if event.key == pygame.K_LEFT:
                to_x -= character_speed
                direction = "left"
            if event.key == pygame.K_RIGHT:
                to_x += character_speed
                direction = "right"
        if event.type == pygame.KEYUP: #방향키를 손에서 떼면 멈춤
            if event.key == pygame.K_LEFT or pygame.K_RIGHT:
                to_x=0

    

    #3. 게임 캐릭터 위치 정의
    character_x_pos += to_x
    #화면 밖으로 움직이지 못하게 하는 조건문
    if character_x_pos < 0 :
        character_x_pos=0
    elif character_x_pos > screen_width -character_width:
        character_x_pos = screen_width -character_width
    
    enemy_y_pos += enemy_speed

    if enemy_y_pos > screen_height:
        enemy_y_pos=0
        enemy_x_pos = random.randint(0, screen_width - enemy_width)

    #이미지 뒤집기
    if direction == "right":
        character = pygame.transform.flip(character_original, True, False)
    else:
        character = character_original
    
    #4. 충돌처리
    character_rect=character.get_rect()
    character_rect.left=character_x_pos
    character_rect.top=character_y_pos

    enemy_rect=enemy.get_rect()
    enemy_rect.left=enemy_x_pos
    enemy_rect.top=enemy_y_pos

    if character_rect.colliderect(enemy_rect):
        print("충돌하였습니다.")
        running = False


    #5. 화면그리기
    screen.blit(background, (0,0)) #배경
    screen.blit(character, (character_x_pos,character_y_pos)) #캐릭터
    screen.blit(enemy, (enemy_x_pos,enemy_y_pos)) #적

    #타이머 넣기
    delay_time=(pygame.time.get_ticks() -start_ticks) / 1000
    time=game_font.render(str(int(total_time - delay_time)), True, (255,255,255))
    screen.blit(time, (10,10))

    if total_time -delay_time <=0:
        print("타임아웃")
        running=False


    pygame.display.update()

#대기
pygame.time.delay(2000)

pygame.quit()



