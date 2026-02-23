# フィールドいっぱいの迷路を生成
def create_maze():
	plant(Entities.Bush)
	substance = get_world_size() * 2**(num_unlocked(Unlocks.Mazes) - 1)
	use_item(Items.Weird_Substance, substance)

# 迷路の中を再帰関数で探索していく（訪問済み座標を記録してループを防ぐ）
opposite = {North: South, South: North, East: West, West: East}

def fork_explore(visited, came_from, is_fork=True):
	# ドローン用のローカル関数（クロージャでvisitedとcame_fromを取り込む）
	def explore_branch():
		return explore(visited, came_from)

	# forkする
	if is_fork:
		drone = spawn_drone(explore_branch)
		if drone != None:
			return False

	# ドローンがスポーンできなかった場合は自分で探索
	return explore_branch()

# 迷路を探索する関数（再帰的に呼び出される）
# visited: 分岐点で訪問済みの座標の集合
# came_from: 直前に移動してきた方向
# return Trueのときは関数を再帰的に抜ける
def explore(visited, came_from=None):
	# ゴールか確認
	if get_entity_type() == Entities.Treasure:
		# 収穫
		harvest()

		# 全ドローンの終了を待つ
		while num_drones() > 1:
			#do_a_flip()
			pass

		# 位置リセット
		clear()

		# 探索再開
		def wait_and_explore():
			# 迷路が生成されるのを待つ
			while get_entity_type() != Entities.Hedge:
				pass
			return fork_explore(set(), None, False)

		# 4方向から探索
		spawn_drone(wait_and_explore)
		move(South)
		spawn_drone(wait_and_explore)
		move(West)
		spawn_drone(wait_and_explore)
		move(North)

		# 迷路を生成
		create_maze()

		# 探索再開
		fork_explore(set(), None, False)
		return True

	# 現在位置の情報
	pos = get_pos_x(), get_pos_y()

	# 移動可能な方向をリストアップ
	possible_dirs = []
	for d in [North, East, South, West]:
		if d != came_from and can_move(d):
			possible_dirs.append(d)

	# 分岐点（移動可能な方向が2つ以上）の場合のみvisitedに追加
	if len(possible_dirs) >= 2:
		if pos in visited:
			return False
		else:
			visited.add(pos)

	# 各方向を探索
	for i in range(len(possible_dirs)):
		# 迷路でなければ終了
		if get_entity_type() != Entities.Hedge:
			return True

		# 移動
		d = possible_dirs[i]
		move(d)

		# 最後の方向以外で、ドローンのスポーンを試みる
		is_last = i == len(possible_dirs) - 1
		if fork_explore(visited, opposite[d], not is_last):
			return True

		# 迷路でなければ終了
		if get_entity_type() != Entities.Hedge:
			return True

		# 最後の方向でない場合のみ元の位置に戻る
		if not is_last:
			move(opposite[d])

	return False

# クリア
clear()

# 迷路の生成
create_maze()

# 迷路の探索
fork_explore(set(), None, False)
