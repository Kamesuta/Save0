import utils

size = get_world_size()
pumpkin_size = 6

# かぼちゃ植える
def pumpkin():
    while True:
        # 1周目: 耕す and 植える
        def do_pumpkin_first():
            # 耕す
            utils.till_to_farm()

            # かぼちゃを植える
            plant(Entities.Pumpkin)
        utils.move_loop(pumpkin_size, pumpkin_size, do_pumpkin_first)

        # 2周目: 枯れなくなるまで肥料をまく
        def do_pumpkin_second():
            # 水やり
            utils.water_to_farm()

            # 植えれる場合 = 枯れている → 肥料をまいてリセマラ
            while not can_harvest():
                plant(Entities.Pumpkin)
                use_item(Items.Fertilizer)
        utils.move_loop(pumpkin_size, pumpkin_size, do_pumpkin_second)

        # 3周目: 収穫
        harvest()

# プロビジョニング
def provision():
    grid_size = pumpkin_size + 1
    grid = (size + 1) // grid_size
    # pumpkin_size, 1, pumpkin_size, 1, ... のマスでプロビジョニング
    for grid_y in range(grid):
        for grid_x in range(grid):
            # 場所まで移動
            utils.move_to(grid_x * grid_size, grid_y * grid_size)
            # ドローン設置
            spawn_drone(pumpkin)

# 初期化
#set_execution_speed(1)
clear()
provision()
#pumpkin()
