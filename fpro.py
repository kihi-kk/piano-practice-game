#kawashima 2023/2/22
#ピアノの練習プログラム
#参考にした動画：https://www.youtube.com/watch?v=47c_1wOa2so
#あとはコマンドラインで曲選択とボタン配置の調整

import pygame
import piano_lists as pl
from pygame import mixer
import time
import csv
from fpro_set import *
from fpro_game import Game
import sys

pygame.init()
pygame.mixer.set_num_channels(50)

font = pygame.font.Font(None, 48)
medium_font = pygame.font.Font(None, 28)
small_font = pygame.font.Font(None, 16)
real_small_font = pygame.font.Font(None, 12)
timer = pygame.time.Clock()
screen = pygame.display.set_mode([WIDTH, HEIGHT])
white_sounds = []
black_sounds = []
active_whites = []
active_blacks = []

left_hand = pl.left_hand
right_hand = pl.right_hand
white_notes = pl.white_notes
black_notes = pl.black_notes
black_labels = pl.black_labels

#デフォルトのオクターブ
left_oct = 4
right_oct = 5

for i in range(len(white_notes)):
    white_sounds.append(mixer.Sound(f'assets/notes/{white_notes[i]}.wav'))

for i in range(len(black_notes)):
    black_sounds.append(mixer.Sound(f'assets/notes/{black_notes[i]}.wav'))
    
img_notes=pygame.image.load('assets/pict/notes.png')

#colorkey=img_notes.get_at((0,0))
#img_notes.set_colorkey(colorkey,pygame.RLEACCEL)
img_notes=pygame.transform.rotozoom(img_notes,0,0.05)

args = sys.argv
if len(args) > 2:
    print('error args = 2')
    exit()

pygame.display.set_caption("piano lesson")

game = Game()

def draw_piano(whites, blacks):
    white_rects = []
    for i in range(52):
        rect = pygame.draw.rect(screen, white, [i * one_wid, HEIGHT - 300,one_wid, 300], 0, 2)
        pygame.draw.line(screen,purple,(i * one_wid, 0),(i * one_wid, HEIGHT), 2)
        white_rects.append(rect)
        pygame.draw.rect(screen, black, [i * one_wid, HEIGHT - 300, one_wid, 300], 2, 2)
        key_label = small_font.render(white_notes[i], True, black)
        screen.blit(key_label, (i * one_wid + 3, HEIGHT - 20))
    skip_count = 0
    last_skip = 2
    skip_track = 2
    black_rects = []
    for i in range(36):
        rect = pygame.draw.rect(screen, black, [23 + (i * one_wid) + (skip_count * one_wid), HEIGHT - 300, 24, 200], 0, 2)
        for q in range(len(blacks)):
            if blacks[q][0] == i:
                if blacks[q][1] > 0:
                    pygame.draw.rect(screen, green, [23 + (i * one_wid) + (skip_count * one_wid), HEIGHT - 300, 24, 200], 2, 2)
                    blacks[q][1] -= 1

        key_label = real_small_font.render(black_labels[i], True, white)
        screen.blit(key_label, (25 + (i * one_wid) + (skip_count * one_wid), HEIGHT - 120))
        black_rects.append(rect)
        skip_track += 1
        if last_skip == 2 and skip_track == 3:
            last_skip = 3
            skip_track = 0
            skip_count += 1
        elif last_skip == 3 and skip_track == 2:
            last_skip = 2
            skip_track = 0
            skip_count += 1

    return white_rects, black_rects


def draw_hands(rightOct, leftOct, rightHand, leftHand):
    # left hand
    pygame.draw.rect(screen, white_gray, [(leftOct * keyword_wid) - 184, HEIGHT - 60, keyword_wid, 30], 0, 4)
    text = small_font.render(leftHand[0], False, black_gray)
    screen.blit(text, ((leftOct * keyword_wid) - 170, HEIGHT - 55))
    text = small_font.render(leftHand[2], True, black_gray)
    screen.blit(text, ((leftOct * keyword_wid) - 135, HEIGHT - 55))
    text = small_font.render(leftHand[4], True, black_gray)
    screen.blit(text, ((leftOct * keyword_wid) - 95, HEIGHT - 55))
    text = small_font.render(leftHand[5], True, black_gray)
    screen.blit(text, ((leftOct * keyword_wid) - 60, HEIGHT - 55))
    text = small_font.render(leftHand[7], True, black_gray)
    screen.blit(text, ((leftOct * keyword_wid) - 23, HEIGHT - 55))
    text = small_font.render(leftHand[9], True, black_gray)
    screen.blit(text, ((leftOct * keyword_wid) + 13, HEIGHT - 55))
    text = small_font.render(leftHand[11], True, black_gray)
    screen.blit(text, ((leftOct * keyword_wid) + 50, HEIGHT - 55))
    text = real_small_font.render(leftHand[1], True, black)
    screen.blit(text, ((leftOct * keyword_wid) - 146, HEIGHT - 90))
    text = real_small_font.render(leftHand[3], True, black)
    screen.blit(text, ((leftOct * keyword_wid) - 109, HEIGHT - 90))
    text = real_small_font.render(leftHand[6], True, black)
    screen.blit(text, ((leftOct * keyword_wid) - 35, HEIGHT - 90))
    text = real_small_font.render(leftHand[8], True, black)
    screen.blit(text, ((leftOct * keyword_wid) + 2, HEIGHT - 90))
    text = real_small_font.render(leftHand[10], True, black)
    screen.blit(text, ((leftOct * keyword_wid) + 39, HEIGHT - 90))
    # right hand
    pygame.draw.rect(screen, white_gray, [(rightOct * keyword_wid) - 184, HEIGHT - 60, keyword_wid, 30], 0, 4)
    text = small_font.render(rightHand[0], True, black_gray)
    screen.blit(text, ((rightOct * keyword_wid) - 170, HEIGHT - 55))
    text = small_font.render(rightHand[2], True, black_gray)
    screen.blit(text, ((rightOct * keyword_wid) - 135, HEIGHT - 55))
    text = small_font.render(rightHand[4], True, black_gray)
    screen.blit(text, ((rightOct * keyword_wid) - 95, HEIGHT - 55))
    text = small_font.render(rightHand[5], True, black_gray)
    screen.blit(text, ((rightOct * keyword_wid) - 60, HEIGHT - 55))
    text = small_font.render(rightHand[7], True, black_gray)
    screen.blit(text, ((rightOct * keyword_wid) - 23, HEIGHT - 55))
    text = small_font.render(rightHand[9], True, black_gray)
    screen.blit(text, ((rightOct * keyword_wid) + 13, HEIGHT - 55))
    text = small_font.render(rightHand[11], True, black_gray)
    screen.blit(text, ((rightOct * keyword_wid) + 50, HEIGHT - 55))
    text = real_small_font.render(rightHand[1], True, black)
    screen.blit(text, ((rightOct * keyword_wid) - 146, HEIGHT - 90))
    text = real_small_font.render(rightHand[3], True, black)
    screen.blit(text, ((rightOct * keyword_wid) - 109, HEIGHT - 90))
    text = real_small_font.render(rightHand[6], True, black)
    screen.blit(text, ((rightOct * keyword_wid) - 35, HEIGHT - 90))
    text = real_small_font.render(rightHand[8], True, black)
    screen.blit(text, ((rightOct * keyword_wid) + 2, HEIGHT - 90))
    text = real_small_font.render(rightHand[10], True, black)
    screen.blit(text, ((rightOct * keyword_wid) + 39, HEIGHT - 90))


def draw_hand_space(rightOct, leftOct):
    for i in range(7):
        j = i * one_wid
        pygame.draw.rect(screen, purple, [(leftOct * keyword_wid) - 185 + j, HEIGHT - 60, one_wid, 30], 3, 2)
        pygame.draw.rect(screen, purple, [(rightOct * keyword_wid) - 185 + j, HEIGHT - 60, one_wid, 30], 3, 2)


def draw_active(whites):
    for i in range(len(whites)):
        if whites[i][1] > 0:
            j = whites[i][0]
            pygame.draw.rect(screen, green, [j * one_wid, HEIGHT - 60, one_wid, 30], 4, 2)
            whites[i][1] -= 1
    return whites


def draw_notes(notes_x,notes_y):
    for i in range(len(notes_x)):
        screen.blit(img_notes,(notes_x[i],notes_y[i]))

notes = {}
song = []
#args[1]は曲のcsvファイル
with open(args[1],'r') as f:
    reader = csv.reader(f)
    next(reader)
    next(reader)
    for row in reader:
        row[0] = float(row[0])+3.0
        notes = {'time':row[0],'key':row[1],'hand':row[2]}
        song.append(notes)

song_len=len(song)
#print(song_len)
#print(song)

notes_x = []
notes_y = []
note = 0
remove_id = -1
run = True
start = time.time()
while run:
    left_dict = {'Z': f'C{left_oct}',#ド
                 'S': f'C#{left_oct}',#
                 'X': f'D{left_oct}',#レ
                 'D': f'D#{left_oct}',#
                 'C': f'E{left_oct}',#ミ
                 'V': f'F{left_oct}',#ファ
                 'G': f'F#{left_oct}',#
                 'B': f'G{left_oct}',#ソ
                 'H': f'G#{left_oct}',#
                 'N': f'A{left_oct}',#ラ
                 'J': f'A#{left_oct}',#
                 'M': f'B{left_oct}'}#シ

    right_dict = {'R': f'C{right_oct}',
                  '5': f'C#{right_oct}',
                  'T': f'D{right_oct}',
                  '6': f'D#{right_oct}',
                  'Y': f'E{right_oct}',
                  'U': f'F{right_oct}',
                  '8': f'F#{right_oct}',
                  'I': f'G{right_oct}',
                  '9': f'G#{right_oct}',
                  'O': f'A{right_oct}',
                  '0': f'A#{right_oct}',
                  'P': f'B{right_oct}'}
    timer.tick(fps)
    #screen.fill('gray')
    
    #ゲームクラスの実行
    game.run()
    
    white_keys, black_keys = draw_piano(active_whites, active_blacks)
    draw_hands(right_oct, left_oct, right_hand, left_hand)
    draw_hand_space(right_oct, left_oct)
    active_whites = draw_active(active_whites)
    
    end=time.time() - start
    #print(song[note]['time'])
    if note < song_len:
        if float(song[note]['time']) - end < 0.1:
            if song[note]['hand'] == 'left':
                if song[note]['key'][0] == 'C':
                    notes_x.append((left_oct * keyword_wid) - 182)
                    notes_y.append(0)
                elif song[note]['key'][0] == 'D':
                    notes_x.append((left_oct * keyword_wid) - 146)
                    notes_y.append(0)
                elif song[note]['key'][0] == 'E':
                    notes_x.append((left_oct * keyword_wid) - 108)
                    notes_y.append(0)
                elif song[note]['key'][0] == 'F':
                    notes_x.append((left_oct * keyword_wid) - 72)
                    notes_y.append(0)
                elif song[note]['key'][0] == 'G':
                    notes_x.append((left_oct * keyword_wid) - 37)
                    notes_y.append(0)
                elif song[note]['key'][0] == 'A':
                    notes_x.append((left_oct * keyword_wid) + 5)
                    notes_y.append(0)
                elif song[note]['key'][0] == 'B':
                    notes_x.append((left_oct * keyword_wid) + 40)
                    notes_y.append(0)
                else:
                    print('ノーツがありません')
            elif song[note]['hand'] == 'right':
                if song[note]['key'][0] == 'C':
                    notes_x.append((right_oct * keyword_wid) - 182)
                    notes_y.append(0)
                elif song[note]['key'][0] == 'D':
                    notes_x.append((right_oct * keyword_wid) - 146)
                    notes_y.append(0)
                elif song[note]['key'][0] == 'E':
                    notes_x.append((right_oct * keyword_wid) - 108)
                    notes_y.append(0)
                elif song[note]['key'][0] == 'F':
                    notes_x.append((right_oct * keyword_wid) - 72)
                    notes_y.append(0)
                elif song[note]['key'][0] == 'G':
                    notes_x.append((right_oct * keyword_wid) - 37)
                    notes_y.append(0)
                elif song[note]['key'][0] == 'A':
                    notes_x.append((right_oct * keyword_wid) + 5)
                    notes_y.append(0)
                elif song[note]['key'][0] == 'B':
                    notes_x.append((right_oct * keyword_wid) + 40)
                    notes_y.append(0)
                else:
                    print('ノーツがありません')
            #print(note)
            #print(end)
            note+=1
            
        #left_oct = int(song[note]['key'][1])
        #print(left_oct)
    
    
    if len(notes_x) != 0:
        draw_notes(notes_x,notes_y)
        for i in range(len(notes_y)):
            if notes_y[i]>=792:
                remove_id=i
            notes_y[i]+=4
        if remove_id != -1:
            notes_x.pop(remove_id)
            notes_y.pop(remove_id)
        remove_id=-1
        
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            black_key = False
            for i in range(len(black_keys)):
                if black_keys[i].collidepoint(event.pos):
                    black_sounds[i].play(0, 1000)
                    black_key = True
                    active_blacks.append([i, 30])
            for i in range(len(white_keys)):
                if white_keys[i].collidepoint(event.pos) and not black_key:
                    white_sounds[i].play(0, 3000)
                    active_whites.append([i, 30])
        if event.type == pygame.TEXTINPUT:
            if event.text.upper() in left_dict:
                if left_dict[event.text.upper()][1] == '#':
                    index = black_labels.index(left_dict[event.text.upper()])
                    black_sounds[index].play(0, 1000)
                    active_blacks.append([index, 30])
                else:
                    index = white_notes.index(left_dict[event.text.upper()])
                    white_sounds[index].play(0, 1000)
                    active_whites.append([index, 30])
            if event.text.upper() in right_dict:
                if right_dict[event.text.upper()][1] == '#':
                    index = black_labels.index(right_dict[event.text.upper()])
                    black_sounds[index].play(0, 1000)
                    active_blacks.append([index, 30])
                else:
                    index = white_notes.index(right_dict[event.text.upper()])
                    white_sounds[index].play(0, 1000)
                    active_whites.append([index, 30])

#今後のためにオクターブの変更を追加しておく
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RIGHT:
                if right_oct < 8:
                    right_oct += 1
            if event.key == pygame.K_LEFT:
                if right_oct > 0:
                    right_oct -= 1
            if event.key == pygame.K_UP:
                if left_oct < 8:
                    left_oct += 1
            if event.key == pygame.K_DOWN:
                if left_oct > 0:
                    left_oct -= 1

    pygame.display.flip()
pygame.quit()
