import utils

size = 10
width = 20

# 1ひまわりを植える関数
def plant_sunflower(for_harvest=False):
	# 収穫
	harvest()

	# 耕されてなければ耕す
	if not get_ground_type() == Grounds.Soil:
		till()

	# ひまわりを植える
	plant(Entities.Sunflower)
	
	# 肥料をまく
	if for_harvest:
		while not can_harvest():
			use_item(Items.Fertilizer)

		# 感染解除
		use_item(Items.Weird_Substance)

# ひまわり一連の処理
def sunflower(use_fertilizer=False):
	# size-1個は全部はなびら最小のひまわりを植える
	for i in range(size - 1):
		# ひまわりを測定し、7じゃなかったらやり直す
		while measure() != 7:
			# ひまわりを植える
			plant_sunflower()

		# 移動
		move(East)

	# 大きい順に採取
	pos_x = get_pos_x()
	pos_y = get_pos_y()
	while True:
		if use_fertilizer:
			# 最後のひまわりを植える
			plant_sunflower(True)
		else:
			flowers = []
			# 植えて記憶しておく
			for x in range(pos_x, pos_x + width):
				# 移動
				utils.move_to(x, pos_y)
				# 水やり
				utils.water_to_farm()
				# ひまわりを植える
				plant_sunflower()
				# 測定結果を追加
				m = measure()
				flowers.append((m, x))
			# 測定結果が大きい順に処理
			for power in range(15, 6, -1):
				for flower, x in flowers:
					if flower == power:
						# 移動
						utils.move_to(x, pos_y)
						# 育つまで待つ
						while not can_harvest():
							pass
						# 収穫
						harvest()

# メイン
if __name__ == "__main__":
	set_world_size(size + width)
	#set_execution_speed(0.5)
	clear()

	change_hat(Hats.Sunflower_Hat)

	sunflower()
