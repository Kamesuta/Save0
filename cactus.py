import utils

# 定数
size = get_world_size()
total = size * size
# 高さを3等分
chunk_size = size // 3
# 3等分して初期化
levels = [range(0, 4), range(4, 7), range(7, 11)]
ranges = [range(0, chunk_size), range(chunk_size, chunk_size * 2), range(chunk_size * 2, size)]
# 最大のチャンクサイズ
max_chunk_size = ranges[-1][1] - ranges[-1][0]

# 隣のサボテンと比較。
# ソート済みと判定できるならTrueを返し、全マスがTrueなら収穫可能。
def check_and_sort(direction):
	# 現在地と隣のサボテンの高さを取得
	m_this = measure()
	m_that = measure(direction)
	if m_this == None or m_that == None:
		return True
	
	# 隣のサボテンの方が低い場合は入れ替える
	if m_that < m_this:
		# 入れ替えできた=まだソートの余地があるのでFalseを返す
		if swap(direction):
			# Swapできない=サボテン以外なので無視
			return False

	return True

def sort_line(chunk_size):
	pos_x = get_pos_x()
	pos_y = get_pos_y()

	for i in range(chunk_size):
		for y in range(size):
			# ソート
			check_and_sort(North)
			check_and_sort(East)
			check_and_sort(West)

			# 次の行へ
			move(North)

	# 最後の行に到達したら最初の行に戻る
	utils.move_to(pos_x, pos_y)


def init_chunk(y_range, level_range):
	pos_x = get_pos_x()
	# 縦1列整地
	for y in y_range:
		# 移動
		utils.move_to(pos_x, y)
		# 耕す
		utils.till_to_farm()
		plant(Entities.Cactus)
		# 特定の大きさになるまでリセマラ
		while not measure() in level_range:
			while not can_harvest():
				use_item(Items.Fertilizer)
			# サボテン植え直し
			harvest()
			plant(Entities.Cactus)

def chunk_line():
	pos_x = get_pos_x()
	# 初期化
	for i in range(len(ranges)):
		# 移動
		pos_y = ranges[i][0]
		utils.move_to(pos_x, pos_y)
		# ドローン
		def thread_y():
			for x in range(1):
				# 移動
				utils.move_to(pos_x + x, pos_y)
				# ドローン
				def thread_x():
					# 初期化
					init_chunk(ranges[i], levels[i])
					# ソート
					sort_line(max_chunk_size)
				spawn_drone(thread_x)
		spawn_drone(thread_y)

clear()
set_execution_speed(1)
chunk_line()
#init_chunk(ranges[0], levels[0])