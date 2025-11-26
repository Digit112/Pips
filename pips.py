import random

class Domino:
	def __init__(self, a=None, b=None):
		if a is None:
			a = random.randrange(0, 7)
		
		if b is None:
			b = random.randrange(0, 7)
		
		if a > b:
			self.a = a
			self.b = b
		else:
			self.a = b
			self.b = a

class Tile:
	def __init__(self, group=None):
		self.value = None
		self.group = group
		self.candidates = [0, 1, 2, 3, 4, 5, 6]
	
	def __str__(self, with_condition):
		lchar = '#' if self.value is None else str(self.value)
		
		if self.group is None:
			return lchar + "#"
		
		else:
			if self.group.cond == "all equal":
				return lchar + "=="
			
			elif self.group.cond == "all inequal":
				return lchar + "!="
			
			elif self.group.cond == "equals":
				if self.group.value < 10:
					return lchar + "=" + str(self.group.value)
			
				if self.group.value < 100:
					return lchar + str(self.group.value)
				
				else:
					return lchar + "=!"
			
			elif self.group.cond == "lesser":
				if self.group.value < 10:
					return lchar + "<" + str(self.group.value)
			
				elif self.group.value < 36:
					return lchar + "<" + str(chr(self.group.value + 87))
				
				else:
					return lchar + "<!"
			
			elif self.group.cond == "greater":
				if self.group.value < 10:
					return lchar + ">" + str(self.group.value)
			
				elif self.group.value < 36:
					return lchar + ">" + str(chr(self.group.value + 87))
				
				else:
					return lchar + ">!"
			
			else:
				raise Error(f"Invalid condition '{self.group.cond}'.")

class Connection:
	def __init__(self, vertical):
		self.spanned = None
		self.intragroup = False
		self.vertical = vertical
	
	def __str__(self, halfwide):
		if halfwide and self.vertical:
			raise Error("Vertical connectors, which never overlap with group identifiers, must not be halfwide.")
		
		retchar = ''
		if not self.intragroup:
			if self.spanned is None:
				retchar = ":"
			
			elif self.spanned:
				if self.vertical:
					return '||'
				
				else:
					retchar = '-'
			
			else:
				retchar = " "
		else:
			if self.spanned is None:
				retchar = ";"
			
			elif self.spanned:
				if self.vertical:
					return '[]'
				
				else:
					retchar = '~'
			
			else:
				retchar = "'"
		
		if halfwide:
			return retchar
		
		else:
			return retchar*2

class Group:
	def __init__(self, cond, value=None):
		if cond not in ("equals", "greater", "lesser", "all equal", "all inequal"):
			raise Error(f"Invalid cond '{cond}'.")
		
		if cond not in ("all equal", "all inequal") and (value is None or type(value) is not int or value < 0):
			raise Error(f"Invalid value '{value}' for condition '{cond}'. Must be non-negative integer.")
		
		self.cond = cond
		self.value = value

class Map:
	def __init__(self, num_dominoes):
		self.width = None
		self.height = None
		
		self.tiles = None
		
		self.dominoes = []
		for i in range(num_dominoes):
			self.dominoes.append(Domino())
	
	def generate_random_map(self, width, height):
		self.width = width
		self.height = height
		
		if width < 1 or height < 1 or width+height < 3:
			raise Error(f"Invalid map dimensions {width} by {height}.")
		
		num_blank_spaces = width*height - len(self.num_dominoes)*2
		if num_blank_spaces < 0:
			raise Error(f"Map of size {width} by {height} cannot hold {len(self.dominoes)} dominoes.")
		
		# Generate map
		self.tiles = [[None for x in range(width)] for y in range(height)]
		
		num_placement_attempts = 0
		while True:
			if num_placement_attempts >= 100000:
				raise Error("Failed to generate map.")
			
			
	
	def get_random_coord(self):
		return (random.randrange(0, self.width), random.randrange(0, self.height))
	
	def get_neighbors(self, coord):
		self.validate_coord(self, coord)
		
		neighbors = []
		if coord[0] > 0:
			neighbors.append((coord[0]-1, coord[1]))
		
		if coord[0] < self.width-1:
			neighbors.append((coord[0]+1, coord[1]))
		
		if coord[1] > 0:
			neighbors.append((coord[0], coord[1]-1))
		
		if coord[1] < self.height-1:
			neighbors.append((coord[0], coord[1]+1))
		
		return neighbors
	
	def validate_coord(self, coord):
		if coord[0] < 0 or coord[0] >= self.width or coord[1] < 0 or coord[1] >= self.height:
			raise Error(f"Invalid coord ({coord[0]}, {coord[1]}).")

# Generate a pips puzzle
def new_puzzle(num_dominoes):
	dominoes = []
	for i in range(num_dominoes):
		dominoes.append(Domino())
	
	