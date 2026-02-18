# 定数
size = get_world_size()
total = size * size

# 変数
turn = 0

# 地面を耕す
def till_to_farm():
	if get_ground_type() != Grounds.Soil:
		till()


# 種類ごとの採掘方法定義

# 草
def t_grass():
	if can_harvest():
		harvest()

# 木 or 茂み
def t_tree():
	if can_harvest():
		harvest()

	treeable = (get_pos_x() + get_pos_y()) % 2 == 0
	plant(treeable and Entities.Tree or Entities.Bush)

# ニンジン
def t_carrot():
	if can_harvest():
		harvest()

	till_to_farm()
	plant(Entities.Carrot)

# かぼちゃ
def t_pumpkin():
	global turn

	if turn % 3 == 0:
		if can_harvest():
			harvest()

	till_to_farm()
	plant(Entities.Pumpkin)

# ひまわり
sunflower_max = 0
sunflower_max_prev = 0
def t_sunflower():
	global sunflower_max
	global sunflower_max_prev

	if can_harvest():
		m = measure()
		if m == None or m >= sunflower_max_prev:
			harvest()
			till_to_farm()

	plant(Entities.Sunflower)
	sunflower_max = max(sunflower_max, (measure() or 0))


# 種類と割合の定義
def def_types():
	G = t_grass
	T = t_tree
	C = t_carrot
	P = t_pumpkin
	S = t_sunflower
	return [
		P, P, P, P, P, P, T, T, T, T, T, T,
		P, P, P, P, P, P, T, T, T, T, T, T,
		P, P, P, P, P, P, T, T, T, T, T, T,
		P, P, P, P, P, P, T, T, T, T, T, T,
		P, P, P, P, P, P, G, G, G, G, G, G,
		P, P, P, P, P, P, G, G, G, G, G, G,
		T, T, T, T, T, T, T, T, T, T, T, T,
		T, T, T, T, T, T, T, T, T, T, T, T,
		G, G, G, G, G, G, G, G, G, G, G, G,
		C, C, C, C, C, C, C, C, C, C, S, S,
		C, C, C, C, C, C, C, C, C, C, S, S,
		C, C, C, C, C, C, S, S, S, S, S, S,
	]
types = def_types()


# 初期化
clear()
move(South)

# 周回
while True:
	turn += 1

	# sun_maxの更新
	sunflower_max_prev = sunflower_max
	sunflower_max = 0

	# 周回
	for y in range(size):
		for x in range(size):
			i = y * size + x

			# 作物の処理
			types[i % len(types)]()

			# 水やり
			if get_water() < 0.5:
				use_item(Items.Water)

			# 肥料
			if random() < 0.02:
				use_item(Items.Fertilizer)

			move(East)
		move(South)
