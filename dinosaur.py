clear()
change_hat(Hats.Dinosaur_Hat)

# 目標方向に1歩進む。塞がれていたらside方向に逃げる。
# 全方向NG（詰み）ならFalseを返す
def move_toward(dir, side1, side2):
	if can_move(dir):
		move(dir)
	elif can_move(side1):
		move(side1)
	elif can_move(side2):
		move(side2)
	else:
		return False
	return True

next_x, next_y = measure()

while True:
	# YもXも一致するまで繰り返す（迂回でずれた場合に備えて交互に修正）
	stuck = False
	while get_pos_y() != next_y or get_pos_x() != next_x:
		# Yを1歩修正
		if get_pos_y() > next_y:
			stuck = not move_toward(South, East, West)
		elif get_pos_y() < next_y:
			stuck = not move_toward(North, East, West)

		# Xを1歩修正
		elif get_pos_x() < next_x:
			stuck = not move_toward(East, North, South)
		elif get_pos_x() > next_x:
			stuck = not move_toward(West, North, South)

		# 詰んだら帽子を被り直して外側ループへ戻る
		if stuck:
			change_hat(Hats.Dinosaur_Hat)
			stuck = False
			break

	if not stuck:
		# りんごを食べたら次の目的地を測る
		next_x, next_y = measure()

