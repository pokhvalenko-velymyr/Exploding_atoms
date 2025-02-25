import pygame.font

class Info_drawer:
  """this class draws on screen scores, and who's player turn it is
     + at the end of the game it outputs who won the game"""
  def __init__(self, ea_game):
    self.ea_game = ea_game
    self.screen = ea_game.screen
    self.screen_rect = self.screen.get_rect()
    self.settings = ea_game.settings
    self.game_data = ea_game.game_data

    self.text_color = (255, 255, 255)
    self.blue_color = (0, 0, 255)
    self.red_color = (255, 0, 0)
    self.font = pygame.font.SysFont(None, 48)

    self.prep_turn()
    self.prep_score()

  def prep_turn(self):
    """makes an object that tells show who's turn it is"""
    #check who's turn it is to adjust color and text of message
    if self.game_data.person_on_go == 2:
      turn_str = "BLUE'S TURN"
      text_color = self.blue_color
    else:
      turn_str = "RED'S TURN"
      text_color = self.red_color

    #creates image of text to show on display
    self.turn_image = self.font.render(turn_str, True, text_color, self.settings.bg_color)

    #positioning of image
    self.turn_rect = self.turn_image.get_rect()
    self.turn_rect.right = self.screen_rect.right - 25
    self.turn_rect.top = 35

  def prep_score(self):
    """makes an object that tells the score in format red-blue"""
    self.score_red = self.game_data.score[0]
    self.score_blue = self.game_data.score[1]

    #score consists of three parts, that's why it's devided in three images, each one has it's color
    #to represent better who information belong to
    self.red_score_image = self.font.render(str(self.score_red), True, self.red_color, self.settings.bg_color)
    self.divider_image = self.font.render("-", True, self.text_color, self.settings.bg_color)
    self.blue_score_image = self.font.render(str(self.score_blue), True, self.blue_color, self.settings.bg_color)

    #positioning of three images side by side in left top corner
    self.divider_rect = self.divider_image.get_rect()
    self.divider_rect.centerx = 100
    self.divider_rect.top = 33
    self.red_score_rect = self.red_score_image.get_rect()
    self.red_score_rect.top = 35
    self.red_score_rect.right = self.divider_rect.left
    self.blue_score_rect = self.blue_score_image.get_rect()
    self.blue_score_rect.top = 35
    self.blue_score_rect.left = self.divider_rect.right

  def prep_winner(self):
    """makes an object that tells who has won"""
    #the winner is opposite to gamer who's tur it is
    #because the turn is changed before evaluation on opposite
    if self.game_data.person_on_go == 1:
      winner_str = "BLUE HAS WON"
      text_color = self.blue_color
    else:
      winner_str = "RED HAS WON"
      text_color = self.red_color

    self.winner_image = self.font.render(winner_str, True, text_color, self.settings.bg_color)

    #draws itself so it overlaps image who's turn it is
    self.winner_rect = self.winner_image.get_rect()
    self.winner_rect.right = self.screen_rect.right - 25
    self.winner_rect.top = 35

  def draw_info(self):
    """draws all the objects on the screen"""
    #get's text images and positions them
    self.prep_turn()
    self.prep_score()
    #draw's eho winner is if there is one, otherwise who's turn it is
    if (self.game_data.game_active == False):
      self.prep_winner()
      self.screen.blit(self.winner_image, self.winner_rect)
    else:
      self.screen.blit(self.turn_image, self.turn_rect)

    #draw's images on the screen

    self.screen.blit(self.divider_image, self.divider_rect)
    self.screen.blit(self.red_score_image, self.red_score_rect)
    self.screen.blit(self.blue_score_image, self.blue_score_rect)