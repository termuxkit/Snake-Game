import curses
import time
import sys
import random
SNAKE_BANNER = [
	r"  ____  _   _    _    _  _______",
	r" / ___|| \ | |  / \  | |/ / ____|",
	r" \___ \|  \| | / _ \ | ' /|  _|  ",
	r"  ___) | |\  |/ ___ \| . \| |___ ",
	r" |____/|_| \_/_/   \_\_|\_\_____|",
]

def draw_banner(stdscr, start_y=2, start_x=4):
	max_y, max_x = stdscr.getmaxyx()

	for idx, line in enumerate(SNAKE_BANNER):
		y = start_y + idx
		if y < max_y and start_x < max_x:
			safe_line = line[: max_x - start_x - 1]
			stdscr.addstr(y, start_x, safe_line)

def main(screen):
	screen.clear()
##########-INITIALIZATION-###################
	curses.curs_set(0)
	draw_banner(screen)
	screen.refresh()
	time.sleep(3)
	screen.nodelay(True)
	screen.clear()
	screen.box()

##########-VARIABLES-######################
	running = True
	x = 20
	y = 20
	change_y = 0
	change_x = 0
	speed = 1
	snake_length = 0
	Trail = [x, y]
	Apples = []
	FoodCounter = 0
	snake = "0"
	height, width = screen.getmaxyx()
	MaxApples = 3
	score = 0
	Dead=False
	# Draw starting snake head at (20, 20)
	screen.addstr(y, x, snake)

#########-ADD APPLES-#####################	
	for _ in range(MaxApples):
		Apples.append(random.randint(1, width - 2))
		Apples.append(random.randint(1, height - 2))
	screen.addstr(Apples[1], Apples[0], "@")
	screen.addstr(Apples[3], Apples[2], "@")
	screen.addstr(Apples[5], Apples[4], "@")
	
############-GAMELOOP-####################
	while running:
		screen.refresh()
		
###############-GAMELOGIC-################
		key = screen.getch()

		if key == ord("q"):
			running = False

		time.sleep(0.1)
		FoodCounter += 1

############-CONTROLS SYSTEM-#############
		if key == ord("w") and change_y != speed:
			change_x = 0
			change_y = -speed
		elif key == ord("s") and change_y != -speed:
			change_x = 0
			change_y = speed
		elif key == ord("d") and change_x != -speed:
			change_y = 0
			change_x = speed
		elif key == ord("a") and change_x != speed:
			change_y = 0
			change_x = -speed
		#elif key == ord("e"):
#			snake_length += 1
		
###########-MOVEMENT SYSTEM-##############
		# Move and update trail only when moving
		if change_x != 0 or change_y != 0:
			x += change_x
			y += change_y

			# Wall collision
			if x < 1 or x >= width - 1 or y < 1 or y >= height - 1:
				running = False
				Dead = True
				break

			Trail.append(x)
			Trail.append(y)
			screen.addstr(y, x, snake)

			# Each segment is 2 items (x, y). Keep (snake_length + 1) * 2 items
			if len(Trail) > (snake_length + 1) * 2:
				old_x = Trail.pop(0)  # Removes oldest x
				old_y = Trail.pop(0)  # Removes oldest y
				screen.addstr(old_y, old_x, " ")

################-SELF COLLISION-#############
			# Slice off the last 2 items (the current head) and pair X with Y
			body_x = Trail[:-2:2]
			body_y = Trail[1:-2:2]
			if any(bx == x and by == y for bx, by in zip(body_x, body_y)):
				running = False
				Dead = True
				break
			
##############-EATING SYSTEM-###############
			if FoodCounter >= 5:
				FoodCounter = 0
				if Apples == []:
					for _ in range(MaxApples):
						Apples.append(random.randint(1, width - 2))
						Apples.append(random.randint(1, height - 2))
					screen.addstr(Apples[1], Apples[0], "@")
					screen.addstr(Apples[3], Apples[2], "@")
					screen.addstr(Apples[5], Apples[4], "@")

			# Check each (apple_x, apple_y) pair safely
			for i in range(0, len(Apples), 2):
				if Apples[i] == x and Apples[i + 1] == y:
					Apples.pop(i)      # Removes apple x
					Apples.pop(i)      # Removes apple y (which shifted into index i)
					snake_length += 1
					score += 1
					screen.addstr(1,1,"                                 ")
					break
					
			screen.addstr(1,1,"Score: " + str(score))
	
	if Dead:
		screen.nodelay(False)
		print("End Game? (Y/N)")
		k = screen.getch()
		if k == ord("y"):
			return "Thanks for Playing =). i spent many hours making. thx!"			
		elif k == ord("n"):
			curses.wrapper(main)
			

if __name__ == "__main__":
	
	print(curses.wrapper(main))
	sys.exit()
