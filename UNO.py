import random
import pygame
from pathlib import Path

pygame.init()

SCREEN_WIDTH = 1024
SCREEN_HEIGHT = 512

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
CARPETA = Path(__file__).parent
#imagenes
colores = {"r": pygame.image.load(CARPETA / "rojo.png"), "g": pygame.image.load(CARPETA / "verde.png"),"y": pygame.image.load(CARPETA / "amarillo.png"),"b": pygame.image.load(CARPETA / "azul.png"),"q": pygame.image.load(CARPETA / "negro.png")} 
numeros = [pygame.image.load(CARPETA / "1.png"),pygame.image.load(CARPETA / "2.png"),pygame.image.load(CARPETA / "3.png"),pygame.image.load(CARPETA / "4.png"),pygame.image.load(CARPETA / "5.png"),pygame.image.load(CARPETA / "6.png"),pygame.image.load(CARPETA / "7.png"),pygame.image.load(CARPETA / "8.png"),pygame.image.load(CARPETA / "9.png"),pygame.image.load(CARPETA / "+2.png"),pygame.image.load(CARPETA / "reversa.png"),pygame.image.load(CARPETA / "bloqueo.png"),pygame.image.load(CARPETA / "color.png"),pygame.image.load(CARPETA / "+4.png")]

clock = pygame.time.Clock()
FPS = 60
#imgjeff = pygame.transform.scale(imgjeff,(50,50))
#imgplr = pygame.transform.scale(imgplr,(50,50))
#imgbull = pygame.transform.scale(imgplr,(10,10))

class carta(pygame.Rect):
	def __init__(self, ncolor, nvalor):
		pygame.Rect.__init__(self, 400, 300, 50, 50)
		self.color = ncolor
		self.valor = nvalor
		self.image = colores[ncolor]
		self.image = pygame.transform.scale(self.image,(80,100))
		subimg = pygame.Rect.__new__
mazo = []
manoj1 = []
manoj2 = []
tope = carta("q", 1)
turn = True
cartaalzada = 0
poderjugar = True

def drawcard(player, hidden = False):
	t = player
	r = random.randint(0, len(mazo))
	c = mazo.pop(r)
	t.append(c)
	#updatehand(player)
	#if hidden:
	#	t[-1].get_node("Sprite").modulate = Color(0,0,0)

def playcard(player, id, check = False):
	global tope
	global turn
	t = player
	c = t[id]
	sw = False
	if t[id].color == tope.color or t[id].valor == tope.valor or tope.color == "q" or t[id].color == "q":
		if check:
			return True
		match t[id].valor:
			case 10:
				if player == manoj1:
					for i in range(2):
						drawcard(manoj2)
				if player == manoj2:
					for i in range(2):
						drawcard(manoj1)
        
			case 11 | 12:
				sw = True
			case 13:
				cl = "r"
				for c in t:
					if c.color != "q":
						cl = c.color
						break
				t[id] = carta(cl, 13)
				t[id].image = pygame.transform.scale(colores[cl], (80, 100))
			case 14:
				if player == manoj1:
					for i in range(4):
						drawcard(manoj2)
				if player == manoj2:
					for i in range(4):
						drawcard(manoj1)
				cl = "r"
				for c in t:
					if c.color != "q":
						cl = c.color
						break
				t[id] = carta(cl, 14)
				t[id].image = pygame.transform.scale(colores[cl], (80, 100))
		tope = t.pop(id)
		#if sw:
		#	turn = not turn
		#tope.get_node("Sprite").modulate = Color(1,1,1)
		#if wild and t.size() > 0:
		#	tope.value[1] = t[0].value[1]
		tope.center = (954, 38)
		return True
	return False

def deckcheck(mano):
	for i in range(len(mano)):
		if playcard(mano, i, True):
			return True
	return False
for i in range(12):
	c = carta("r", i + 1)
	mazo.append(c)
for i in range(12):
	c = carta("g", i + 1)
	mazo.append(c)
for i in range(12):
	c = carta("y", i + 1)
	mazo.append(c)
for i in range(12):
	c = carta("b", i + 1)
	mazo.append(c)
for i in range(4):
	c = carta("q",13)
	mazo.append(c)
for i in range(4):
	c = carta("q", 14)
	mazo.append(c)
for c in mazo:
	print(c.color + "/" + str(c.valor))
for i in range(5):
	drawcard(manoj1)
	c = manoj1[i]
for i in range(5):
	drawcard(manoj2)
	c = manoj2[i]
	c.move_ip(i*50, 0)


running = True
ultimoturno = 0

while(running):
	time = pygame.time.get_ticks()
	print(cartaalzada)
	tope.center = (954, 38)
	screen.fill((0,0,0))
	for i in range(len(manoj1)):
		c = manoj1[i]
		c.center = (400 + i*50, 100 - 50*(i == cartaalzada))
		screen.blit(c.image, c)
		numeros[c.valor - 1] = pygame.transform.scale(numeros[c.valor - 1],(80,100))
		screen.blit(numeros[c.valor - 1], c)
	for i in range(len(manoj2)):
		c = manoj2[i]
		screen.blit(c.image, c)
		numeros[c.valor - 1] = pygame.transform.scale(numeros[c.valor - 1],(80,100))
		screen.blit(numeros[c.valor - 1], c)
		c.center = (400 + i*50, 300)
	screen.blit(tope.image, tope)
	numeros[tope.valor - 1] = pygame.transform.scale(numeros[tope.valor - 1],(80,100))
	screen.blit(numeros[tope.valor - 1], tope)	
	pygame.display.update()
	for event in pygame.event.get():
		if event.type == pygame.QUIT:
			running = False
		if event.type == pygame.KEYDOWN:
			
			if event.key == pygame.K_LEFT:
				cartaalzada -= 1
				if cartaalzada < 0:
					cartaalzada += len(manoj1)
			if event.key == pygame.K_RIGHT:
				cartaalzada += 1
				if cartaalzada >= len(manoj1):
					cartaalzada -= len(manoj1)
			if event.key == pygame.K_KP_ENTER:
				if playcard(manoj1, cartaalzada):
					if tope.valor == 11 or tope.valor == 12:
						turn = True
					else:
						if turn == True:
							turn = False
	if time - ultimoturno >= 1000:
		ultimoturno = time
		if turn == False:
			turn = True
			p = False
			for i in range(len(manoj2)):
				p = playcard(manoj2, i)
				if p:
					break
			if not p:
				drawcard(manoj2)
				turn = True
			if (tope.valor == 11 or tope.valor == 12) and p:
				turn = False
			else:
				if deckcheck(manoj1):
					turn = True
				else:
					drawcard(manoj1)
					turn = False

