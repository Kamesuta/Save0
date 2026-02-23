clear()
change_hat(Hats.Dinosaur_Hat)

# デバッグ用カウンター
step_count = 0

# スネークの尻尾の座標を管理する配列
tail = []
# 尻尾の最大長（りんごを食べると増える）
tail_length = 1

# 安全に移動できるかチェック
def is_safe(x, y):
	return (x, y) not in tail

# 次の移動方向を決定（貪欲法 + 尻尾回避 + 安全性評価）
def get_next_move(target_x, target_y):
	x = get_pos_x()
	y = get_pos_y()

	# 目標までの距離
	dist_to_goal = abs(x - target_x) + abs(y - target_y)

	quick_print("Step:", step_count, "Pos:", x, y, "Target:", target_x, target_y, "Dist:", dist_to_goal, "TailLen:", tail_length)

	# 4方向の候補を評価
	candidates = []
	directions = [
		(North, 0, 1),
		(South, 0, -1),
		(East, 1, 0),
		(West, -1, 0)
	]

	for direction, dx, dy in directions:
		new_x = x + dx
		new_y = y + dy

		# 移動できない、または尻尾がある場合はスキップ
		if not can_move(direction):
			continue
		if not is_safe(new_x, new_y):
			continue

		# 目標までの距離
		new_dist = abs(new_x - target_x) + abs(new_y - target_y)

		# その先の安全性を評価（次のステップでどれだけ移動できるか）
		next_safe_moves = 0
		next_dirs = [(0, 1), (0, -1), (1, 0), (-1, 0)]
		for next_dx, next_dy in next_dirs:
			check_x = new_x + next_dx
			check_y = new_y + next_dy
			# 尻尾は移動するので、現在の尻尾の先頭は次に安全になる
			future_tail = []
			for i in range(len(tail)):
				if i > 0:
					future_tail.append(tail[i])
			future_tail.append((x, y))
			if (check_x, check_y) not in future_tail:
				next_safe_moves += 1

		# 評価値: 距離 - 安全性ボーナス
		score = new_dist - (next_safe_moves * 0.5)

		candidates.append((score, new_dist, next_safe_moves, direction))

	if len(candidates) == 0:
		quick_print("  No safe moves!")
		return None

	# 最良の候補を選択（最小スコアを探す）
	best_score = 9999
	best_dist = 9999
	best_safety = 0
	best_move = None

	for score, dist, safety, direction in candidates:
		if score < best_score:
			best_score = score
			best_dist = dist
			best_safety = safety
			best_move = direction

	quick_print("  Best move:", best_move, "Dist:", best_dist, "Safety:", best_safety, "Score:", best_score)

	return best_move

next_x, next_y = measure()

while True:
	# 次の移動方向を取得
	direction = get_next_move(next_x, next_y)

	if direction != None:
		# 尻尾に現在位置を追加
		tail.append((get_pos_x(), get_pos_y()))

		# 移動
		move(direction)
		step_count += 1

		# 尻尾の長さを管理
		if len(tail) > tail_length:
			tail.pop(0)

		# 目標に到達したか確認
		if get_pos_x() == next_x and get_pos_y() == next_y:
			quick_print("=== Apple eaten! New tail length:", tail_length + 1, "===")
			# りんごを食べたら次の目的地を測る
			next_x, next_y = measure()
			tail_length += 1
	else:
		quick_print("!!! STUCK - Resetting !!!")
		# 移動できない場合はリセット
		change_hat(Hats.Dinosaur_Hat)
		tail = []
		tail_length = 1
		step_count = 0
		next_x, next_y = measure()

