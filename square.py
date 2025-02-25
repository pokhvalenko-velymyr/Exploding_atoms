import pygame
from pygame.sprite import Sprite

class Square(Sprite):
  """class that represents one square, it inherits pygame Sprite class
     so it then can be added to a Group. Each square has its color and
     amount and method set_image updates a photo"""
  def __init__(self, ea_game, square_row, square_number):
    super().__init__()
    self.screen = ea_game.screen
    self.settings = ea_game.settings

    self.color, self.amount = ea_game.game_data.board_array[square_row][square_number]
    self.i = square_row
    self.j = square_number

    self.set_image()
    self.rect = self.image.get_rect()

    #position, that later will be changed
    self.rect.x = self.rect.width
    self.rect.y = self.rect.height

  def set_image(self):
    """changes image to represent current state of square"""
    if self.color == 0:
      self.image = pygame.image.load('images/blank.bmp')
    elif self.color == 1:
      if self.amount == 1:
        self.image = pygame.image.load('images/one_red.bmp')
      elif self.amount == 2:
        self.image = pygame.image.load('images/two_red.bmp')
      else:
        self.image = pygame.image.load('images/three_red.bmp')
    else:
      if self.amount == 1:
        self.image = pygame.image.load('images/one_blue.bmp')
      elif self.amount == 2:
        self.image = pygame.image.load('images/two_blue.bmp')
      else:
        self.image = pygame.image.load('images/three_blue.bmp')
