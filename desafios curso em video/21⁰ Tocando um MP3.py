# faça um programa que consiga tocar um arquivo de audio mp3

import pygame

pygame.init()
pygame.mixer.music.load('/home/valci/Music')
pygame.mixer.music.play()
pygame.event.wait()