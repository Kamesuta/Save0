# ジグザグに移動する関数
def move_loop(size_x, size_y, func):
	# 上右下右上右下右...
	for x in range(size_x):
		# 移動方向を決定
		direction = [North, South][x % 2]

		# 縦に移動しながらfuncを実行
		for y in range(size_y - 1):
			func()
			move(direction)
		func()

		if x < size_x - 1:
			# 最後の列でない場合は右に移動
			move(East)
		elif size_x % 2 == 1:
			# 最後の列で、奇数の場合は下に移動して終了
			for y in range(size_y - 1):
				func()
				move(South)

	# 左
	for x in range(size_x - 1):
		move(West)

# ジグザグに移動する関数
def pos_loop(size_x, size_y, func):
	# 上右下右上右下右...
	for x in range(size_x):
		# 縦に移動しながらfuncを実行
		for y in range(size_y):
			if x % 2 == 0:
				func(x, y)
			else:
				func(x, size_y - y - 1)

# 特定の座標に移動する関数
def move_to(x, y):
	current_x = get_pos_x()
	current_y = get_pos_y()

	# 横に移動
	while current_x < x:
		move(East)
		current_x += 1
	while current_x > x:
		move(West)
		current_x -= 1

	# 縦に移動
	while current_y < y:
		move(North)
		current_y += 1
	while current_y > y:
		move(South)
		current_y -= 1

# 地面を耕す
def till_to_farm():
	if get_ground_type() != Grounds.Soil:
		till()

# 地面を草地にする
def till_to_grass():
	if get_ground_type() != Grounds.Grassland:
		till()

# 水やり
def water_to_farm():
	if get_water() < 0.5:
		use_item(Items.Water)
