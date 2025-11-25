import random

class Domino:
	def __init__(self, a=None, b=None):
		if a is None:
			a = random.randrange(0, 7)
		
		if b is None:
			b = random.randrange(0, 7)
		
		self.a = a
		self.b = b

class Map:
	def __init__(self, num_dominoes)

# Generate a pips puzzle
def new_puzzle(num_dominoes):
	dominoes = []
	for i in range(num_dominoes):
		dominoes.append(Domino())
	
	