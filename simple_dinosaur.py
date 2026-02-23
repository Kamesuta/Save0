set_world_size(12)
change_hat(Hats.Dinosaur_Hat)
# set_execution_speed(0.5)
# clear()

def move_or_reset(direction):
    if not move(direction):
        # print("やり直し")
        change_hat(Hats.Dinosaur_Hat)
        move(direction)

size = get_world_size()
if size % 2 != 0:
    print("ワールドサイズは偶数でなければなりません")
else:
    while True:
        # 右
        move_or_reset(East)

        # 上右下右上右
        for x in range(size - 2):
            direction = [North, South][x % 2]
            for y in range(size - 2):
                move_or_reset(direction)
            move_or_reset(East)

        # 上
        for y in range(size - 1):
            move_or_reset(North)

        # 左
        for x in range(size - 1):
            move_or_reset(West)
        
        # 下
        for y in range(size - 1):
            move_or_reset(South)

