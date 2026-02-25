import utils

# 定数
size = get_world_size()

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

# 1回ソート
def sort_once(range_x, range_y, direction, swap_range_x, swap_range_y):
	sorted = True
	# 全列ソート
	for x in range_x:
		# 1列ソート
		for y in range_y:
			# ソート
			if y - 1 in swap_range_y:
				sorted = check_and_sort(South) and sorted
			if y + 1 in swap_range_y:
				sorted = check_and_sort(North) and sorted
			# 隣もソート
			if x - 1 in swap_range_x:
				sorted = check_and_sort(West) and sorted
			if x + 1 in swap_range_x:
				sorted = check_and_sort(East) and sorted
			move(direction)
	return sorted

# 縦ソート
def sort_y(x):
	# ソート済み状態になるまでソート
	while not sort_once(range(x, x + 1), range(size), North, range(x, x + 1), range(size)):
		pass

# 一番右までソート
def sort_x_to_right(y):
	sort_once(range(y, size), range(y, y + 1), East, range(size), range(y, y + 1))

# 横ソート
def sort_x(y):
	# ソート済み状態になるまでソート
	while not sort_once(range(size), range(y, y + 1), East, range(size), range(y, y + 1)):
		pass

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
			# 縦ソート
			sort_y(x)
			# 移動
			utils.move_to(x, x)
			# 一番右までソート
			sort_x_to_right(x)
			# 横ソート
			sort_x(x)

		# ドローンで処理
		if spawn_drone(init_drone):
			move(East)
		else:
			# ドローンがスポーンできなかった場合は自分で処理
			init_drone()
			# 全ドローン待機
			while num_drones() > 1:
				pass

# メイン
if __name__ == "__main__":
	# 植える＆ソート
	init()
	# 収穫
	harvest()
	# flip
	while True:
		do_a_flip()
