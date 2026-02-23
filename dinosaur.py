clear()
change_hat(Hats.Dinosaur_Hat)

# スネークの尻尾の座標を管理する配列
tail = []
# 尻尾の最大長（りんごを食べると増える）
tail_length = 1

# ヒューリスティック関数（マンハッタン距離）
def heuristic(x1, y1, x2, y2):
	return abs(x1 - x2) + abs(y1 - y2)

# A*アルゴリズムによる経路探索
def astar(start_x, start_y, goal_x, goal_y):
	# 優先度付きキュー（手動実装）
	# 各要素: (f_score, g_score, x, y, path)
	open_set = [(heuristic(start_x, start_y, goal_x, goal_y), 0, start_x, start_y, [])]
	closed_set = {}

	while open_set:
		# f_scoreが最小の要素を取得
		min_idx = 0
		for i in range(1, len(open_set)):
			if open_set[i][0] < open_set[min_idx][0]:
				min_idx = i

		f_score, g_score, x, y, path = open_set.pop(min_idx)

		# ゴールに到達
		if x == goal_x and y == goal_y:
			return path

		# すでに訪問済み
		pos_key = (x, y)
		if pos_key in closed_set:
			continue
		closed_set[pos_key] = True

		# 4方向を探索
		directions = [
			(North, 0, 1),
			(South, 0, -1),
			(East, 1, 0),
			(West, -1, 0)
		]

		for direction, dx, dy in directions:
			new_x = x + dx
			new_y = y + dy
			new_pos = (new_x, new_y)

			# 尻尾との衝突チェック
			if new_pos in tail:
				continue

			# 移動可能かチェック（現在位置から実際に移動できるか）
			# ※この時点では仮想的な探索なので、実際の移動は後で行う

			# すでに訪問済み
			if new_pos in closed_set:
				continue

			# 新しいパスのコスト計算
			new_g_score = g_score + 1
			new_h_score = heuristic(new_x, new_y, goal_x, goal_y)
			new_f_score = new_g_score + new_h_score
			new_path = path + [direction]

			# open_setに追加
			open_set.append((new_f_score, new_g_score, new_x, new_y, new_path))

	# 経路が見つからない場合
	return None

next_x, next_y = measure()

while True:
	# 現在位置を取得
	current_x = get_pos_x()
	current_y = get_pos_y()

	# A*で経路を探索
	path = astar(current_x, current_y, next_x, next_y)

	if path:
		# 経路に沿って移動
		for direction in path:
			# 尻尾に現在位置を追加
			tail.append((get_pos_x(), get_pos_y()))

			# 移動
			move(direction)

			# 尻尾の長さを管理（tail_lengthを超えた分を削除）
			if len(tail) > tail_length:
				tail.pop(0)

		# りんごを食べたら次の目的地を測る
		next_x, next_y = measure()

		# りんごを食べたら尻尾が1マス伸びる
		tail_length += 1
	else:
		# 経路が見つからない場合はリセット
		change_hat(Hats.Dinosaur_Hat)
		tail.clear()
		tail_length = 1
		next_x, next_y = measure()

