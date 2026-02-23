import utils

# 定数
size = get_world_size()
# 3等分して初期化
levels = [range(0, 4), range(4, 7), range(7, 11)]

# 隣のサボテンと比較。
# ソート済みと判定できるならTrueを返し、全マスがTrueなら収穫可能。
def check_and_sort(direction):
	# 現在地と隣のサボテンの高さを取得
	m_this = measure()
	m_that = measure(direction)
	if m_this == None or m_that == None:
		return True
	
	# 方角に応じて逆にするかどうか
	factor = (direction == South or direction == West) and -1 or 1
	
	# 隣のサボテンの方が低い場合は入れ替える
	if m_that * factor < m_this * factor:
		# 入れ替えできた=まだソートの余地があるのでFalseを返す
		if swap(direction):
			# Swapできない=サボテン以外なので無視
			return False

	return True

def sort_y(x):
	# サイズ回＋αソート掛ける
	for i in range(size * 1.3):
		# 1列ソート
		for y in range(size):
			# ソート
			if y > 0:
				check_and_sort(South)
			if y < size - 2:
				check_and_sort(North)
			# 隣もソート
			if x > 0:
				check_and_sort(West)
			if x < size - 2:
				check_and_sort(East)
			move(North)

def init():
	# 全ドローンを起動
	for x in range(size):
		# 各ドローンが担当するX座標の列を処理
		def init_drone():
			# 1列耕す
			for y in range(size):
				# 初期化
				utils.till_to_farm()
				plant(Entities.Cactus)
				move(North)
			# ソート
			sort_y(x)

		# ドローンで処理
		if spawn_drone(init_drone):
			move(East)
		else:
			# ドローンがスポーンできなかった場合は自分で処理
			init_drone()

#set_execution_speed(1)
while True:
	# 初期化
	clear()
	# 植える＆ソート
	init()
	# 収穫
	harvest()
	# flip
	do_a_flip()
