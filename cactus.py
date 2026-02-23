# 定数
size = get_world_size()
total = size * size

# 変数
turn = 0

# 地面を耕す
def till_to_farm():
	if get_ground_type() != Grounds.Soil:
		till()

# サボテンを植えて全部measureし、配列に保存
def init_cactus():
	clear()
	move(South)
	
	change_hat(Hats.Cactus_Hat)

	table = {}
	for y in range(size):
		for x in range(size):
			i = y * size + x

			if can_harvest():
				harvest()

			till_to_farm()
			plant(Entities.Cactus)

			table[i] = measure()

			move(East)
		move(South)

	return table

table = init_cactus()

print(table)
			