class GameData():
  def __init__(self, ea_game):
    #0 - black, 1 - red, 2 - blue
    self.person_on_go = 1
    self.settings = ea_game.settings
    self.x = self.settings.squares_horizontal
    self.y = self.settings.squares_vertical
    self.game_active = True
    self.turn = 0
    self._create_blank_board()
    self._create_max_amount_array()
    self.score = [0, 0]

  def _create_blank_board(self):
    """creates board that will than be changet accordingly to each square"""
    self.board_array = []
    for i in range(self.y):
      self.board_array.append([])

      for j in range(self.x):
        #[x1, x2] (first color, than amount), provided to each square
        self.board_array[i].append([0, 0])

  def _create_max_amount_array(self):
    """creates an array that tells what max amount can be in a square before it explodes
       the max amount in square is the same as amount of neighbours on right, left, bottom and top"""
    self.max_amount_array = []
  
    for i in range(self.y):
      self.max_amount_array.append([None] * self.x)
  
    #squares that have 4 neighbours
    for i in range(1, self.y - 1):
      for j in range(1, self.x - 1):
        self.max_amount_array[i][j] = 4

    #squares that have 3 neighbours
    for i in range(1, self.y - 1):
      self.max_amount_array[i][0] = 3
      self.max_amount_array[i][self.x - 1] = 3
    
    for i in range(1, self.x - 1):
      self.max_amount_array[0][i] = 3
      self.max_amount_array[self.y - 1][i] = 3

    #squares that have 2 neighbours (corners)
    self.max_amount_array[0][0] = 2
    self.max_amount_array[0][self.x - 1] = 2
    self.max_amount_array[self.y - 1][0] = 2
    self.max_amount_array[self.y - 1][self.x - 1] = 2

  def update_array(self, i, j):
    """adds 1 to current square in array and then checks all the changes of other squares in board"""
    self.turn += 1
    fronta = []
    if self.board_array[i][j][1] >= self.max_amount_array[i][j]:
      #queue has all squares that need to be checked and updated
      fronta.append([i, j])
    
    neighbour_squares = [[-1, 0], [1, 0], [0, -1], [0, 1]]

    while(fronta != []):
      #loop will go until all changed squares are changed
      i1, j1 = fronta.pop(0)
      #resetting squares color and amount
      self.board_array[i1][j1][1] -= self.max_amount_array[i1][j1]
      if self.board_array[i1][j1][1] == 0:
        self.board_array[i1][j1][0] = 0

      for neighbour in neighbour_squares:
        i2 = i1 + neighbour[0]
        j2 = j1 + neighbour[1]
        if i2 >= 0 and j2 >= 0 and i2 < self.y and j2 < self.x:
          self.board_array[i2][j2][1] += 1
          self.board_array[i2][j2][0] = self.person_on_go
          if self.board_array[i2][j2][1] >= self.max_amount_array[i2][j2] and [i2, j2] not in fronta:
            fronta.append([i2, j2])

    self._update_score()

  def _update_score(self):
    """counts all points for blue and red + checks if there are still thwo players left"""
    #score is sum of all "amount" for red and blue squares [red, blue]
    score = [0, 0]
    for i in range(self.y):
      for j in range(self.x):
        if self.board_array[i][j][0] == 1:
          score[0] += self.board_array[i][j][1]
        elif self.board_array[i][j][0] == 2:
          score[1] += self.board_array[i][j][1]

    #if score is 0 and two turns were made already that there is a winner on the board
    if score[0] == 0 or score[1] == 0 and self.turn > 2:
      self.game_active = False
    self.score = score

  def reset(self):
    """returns data to the default values"""
    self._create_blank_board()
    self.person_on_go = 1
    self.game_active = True
    self.turn = 0
    self.score = [0, 0]