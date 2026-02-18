# フィールドいっぱいの迷路を生成
def create_maze():
	plant(Entities.Bush)
	substance = get_world_size() * 2**(num_unlocked(Unlocks.Mazes) - 1)
	use_item(Items.Weird_Substance, substance)

# 右手の法則で迷路を探索
right_of   = {North: East, East: South, South: West, West: North}
left_of    = {North: West, West: South, South: East, East: North}
opposite   = {North: South, South: North, East: West, West: East}

def explore():
	facing = North
	while get_entity_type() != Entities.Treasure:
		# 右を優先、次に前、次に左、最後に後
		for d in [right_of[facing], facing, left_of[facing], opposite[facing]]:
			if can_move(d):
				move(d)
				facing = d
				break

while True:
	create_maze()
	explore()
	harvest()
