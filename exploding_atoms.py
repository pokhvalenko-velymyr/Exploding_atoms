# Hra Explodujicí atomy
# Pokhvalenko Velymyr, I. ročník
# zimní semestr 2024/2025
# Programování 	NPRG030

import sys
import pygame

from settings import Settings
from square import Square
from game_data import GameData
from button import Button
from info_drawer import Info_drawer

class exploding_atoms:
  """Class that creates an array with squares to represend the board.
     Moreover, it draws on display all the elements of game.
     Also, it records mouse events from user and calls needed functions
     to update game information."""
  def __init__(self):
    pygame.init()

    # reduce fps amount to 30
    clock = pygame.time.Clock()
    clock.tick(30)
    self.settings = Settings()
    self.screen = pygame.display.set_mode((self.settings.window_width, self.settings.window_height))

    pygame.display.set_caption("Exploding atoms")

    self.board = pygame.sprite.Group()
    self.game_data = GameData(self)
    self._create_board()
    self.reset_button = Button(self, "Reset game")
    self.info_drawer = Info_drawer(self)

  def run_game(self):

    while True:

      #checking actions from user
      for event in pygame.event.get():
        if event.type == pygame.QUIT:
          #checking if program should be ended
          sys.exit()
        if event.type == pygame.MOUSEBUTTONDOWN:
          #checking mouse events (I prefer all mouse events to be recorded)
          #mouse position will be provided to check if game elements were clicked
          mouse_pos = pygame.mouse.get_pos()
          self._check_reset_button(mouse_pos)

          #board will respond if the game is not over
          if self.game_data.game_active == True:
            self._check_board(mouse_pos)

      #updating variables and drawing a new picture
      self._update_screen()

  def _check_reset_button(self, mouse_pos):
    """checks if button was clicked and if needed, calls it"""
    button_clicked = self.reset_button.rect.collidepoint(mouse_pos)
    #if button was clicked resets the game
    if button_clicked:
      self._reset_game()

  def _reset_game(self):
    """resets some of game data"""
    self.game_data.reset()
    #board update will update squares data according to resetted board array
    self._update_board()

  def _update_screen(self):
    """places all objects on screen and shows them"""
    self.screen.fill(self.settings.bg_color)

    self.board.draw(self.screen)
    self.reset_button.draw_button()
    self.info_drawer.draw_info()

    pygame.display.flip()

  def _create_board(self):
    """creates needed amount of squares and puts them in object Group"""
    amount_of_columns = self.settings.squares_horizontal
    amount_of_rows = self.settings.squares_vertical

    for row_number in range(amount_of_rows):
      for square_number in range(amount_of_columns):
        self._create_square(square_number, row_number)

  def _create_square(self, square_number, row_number):
    """creates a square and sets it's position on display + adds to Group object"""
    square = Square(self, row_number, square_number)
    square_height, square_width = square.rect.size
    #places square on it's position with 10px gap inbetween
    square.rect.x = square_number * square_width + (square_number + 1) * 10
    square.rect.y = row_number * square_height + (row_number + 1) * 10 + 100

    self.board.add(square)

  def _update_square(self, square, color, amount):
    square.color = color
    square.amount = amount
    square.set_image()

  def _update_board(self):
    """updates square's images according to array if data has changed"""
    for square in self.board:
      i, j = square.i, square.j
      square_data = self.game_data.board_array[i][j]
      #cehck if data about square has changed
      if square.color != square_data[0] or square.amount != square_data[1]:
        self._update_square(square, square_data[0], square_data[1])

  def _check_board(self, mouse_pos):
    """checks if board needs changes and if so, applies them and switches player"""
    i, j = -1, -1
    
    for square in self.board.sprites():
      square_clicked = square.rect.collidepoint(mouse_pos)

      if square_clicked and (square.color == self.game_data.person_on_go or square.color == 0):
        i = square.i
        j = square.j
        break
    
    if i != -1 and j != -1:
      #if square was clicked, then i and j will be changed and the array 
      # and squares should be updated
      self.game_data.board_array[i][j][0] = self.game_data.person_on_go
      self.game_data.board_array[i][j][1] += 1
      self.game_data.update_array(i, j)
      self._update_board()
      self._swap_player()

  def _swap_player(self):
    #another players turn
    if self.game_data.person_on_go == 1:
      self.game_data.person_on_go = 2
    else:
      self.game_data.person_on_go = 1

if __name__ == "__main__":
  ea = exploding_atoms()
  ea.run_game()
