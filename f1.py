# 収穫して植え直して移動
def harvest_and_plant(type):
	# 育ちきっていたら収穫
	if can_harvest():
		harvest()

	# 作物の種類ごとの処理
	if type == Entities.Bush:
		plant(type)
	elif type == Entities.Carrot:
		till()
		plant(type)

	# 移動
	move(North)

clear()

size = 4

while True:
	treeable = (get_pos_x() + get_pos_y()) % 2 == 0

	for i in range(size):
		harvest_and_plant(treeable and Entities.Bush or Entities.Tree)
	
	move(East)
	
	for i in range(size):
		harvest_and_plant(treeable and Entities.Bush or Entities.Tree)
	
	move(East)
	
	for i in range(size):
		harvest_and_plant(treeable and Entities.Bush or Entities.Tree)
	
	move(East)

	for i in range(size // 2):
		harvest_and_plant(Entities.Carrot)
	for i in range(size // 2):
		harvest_and_plant(Entities.Grass)
	
	move(East)
	