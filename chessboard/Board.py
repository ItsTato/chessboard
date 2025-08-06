from .Piece import Piece

class Board:
	def __init__(
			self,
			size:tuple[int,int]=(8,8),
			pieces:list[Piece]=[], # Pieces to be allowed in the board.
			legal_moves:bool=True, # Legal moves disabled means pieces can move anywhere.
			transcendant_moves:bool = False, # New pieces can be created at will with .piece_at().
			chatgpt_level_moves:bool = False # Anything can happen. All checks are skipped.
		) -> None:
		self.board_size_x:int = size[0]
		self.board_size_y:int = size[1]
		self.legal_moves:bool = True
		self.transcendant_moves:bool = False
		self.chatgpt_level_moves:bool = chatgpt_level_moves

		# You CAN have legal moves, transcendant moves and chatgpt level moves all disabled.
		# You CANNOT have legal moves enabled alongside any of the other two enabled.
		# transcendant moves and chatgpt level moves can be enabled, but chatgpt level moves includes transcendant moves
		assert self.legal_moves and (self.transcendant_moves == False and self.chatgpt_level_moves == False), "Can't have legal moves with non-legal moves!"

	
