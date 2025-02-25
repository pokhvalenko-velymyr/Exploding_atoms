class Settings:
  def __init__(self): #basic data
    #window represents program window on user's screen
    self.squares_horizontal = 8
    self.squares_vertical = 6

    #default size of square is 100px/100px
    self.window_width = self.squares_horizontal * 110 + 10
    self.window_height = self.squares_vertical * 110 + 110
    self.bg_color = (45, 45, 90)