# フィールドいっぱいの迷路を生成
def create_maze():
	plant(Entities.Bush)
	substance = get_world_size() * 2**(num_unlocked(Unlocks.Mazes) - 1)
	use_item(Items.Weird_Substance, substance)

# 迷路の中を再帰関数で探索していく（訪問済み座標を記録してループを防ぐ）
opposite = {North: South, South: North, East: West, West: East}

def explore(visited, came_from=None):
	# ゴールか確認
	if get_entity_type() == Entities.Treasure:
		return True

	for d in [North, East, South, West]:
		if d == came_from:
			continue
		if can_move(d):
			move(d)
			pos = get_pos_x(), get_pos_y()
			if pos not in visited:
				visited.add(pos)
				if explore(visited, opposite[d]):
					return True
			move(opposite[d])

	return False

while True:
	# クリア
	#clear()

	# 迷路の生成
	create_maze()

	# 迷路の探索（開始地点を訪問済みにしてから探索）
	visited = {(get_pos_x(), get_pos_y())}
	explore(visited)

	# ゴールに着いたら収穫
	harvest()
