from . import Board
from . import Move

class Piece:
	def __init__(self,algebraic_name:str="") -> None:
		self.algebraic_name:str = algebraic_name
	
	def isLegalMove(self,board:Board,move:Move) -> bool:
		return False
	
	def isValidMove(self,board:Board,move:Move) -> bool:
		if board.chatgpt_level_moves or board.transcendant_moves or (not board.legal_moves):
			return True
		return False