class Move:
	def __init__(self,position:tuple[int,int]=(1,1)) -> None:
		self.x:int = position[0]
		self.y:int = position[1]

		self.x_algebraic:str = ""
		self.y_algebraic:str = ""
		self.algebraic:str = ""
