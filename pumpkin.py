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

# 混作
def companion(type):
    center_x = get_pos_x() + pumpkin_size // 2
    center_y = get_pos_y() + pumpkin_size // 2
    while True:
        # かぼちゃの中心に移動
        utils.move_to(center_x, center_y)
        # 肥料
        if get_entity_type() == type:
            while not can_harvest():
                use_item(Items.Fertilizer)
        # 収穫
        harvest()
        # 草以外
        if type != Entities.Grass:
            # 耕す
            utils.till_to_farm()
            # 水やり
            utils.water_to_farm()
            # 植える
            plant(type)
        # 混作対象の座標を取得
        target_type, (target_x, target_y) = get_companion()
        # 移動
        utils.move_to(target_x, target_y)
        # 植える
        harvest()
        utils.till_to_farm()
        plant(target_type)

# 固定
def get_define():
    def companion_grass():
        return companion(Entities.Grass)
    def companion_carrot():
        return companion(Entities.Carrot)
    def companion_bush():
        return companion(Entities.Bush)
    def companion_tree():
        return companion(Entities.Tree)
    return [pumpkin, companion_grass, companion_carrot, companion_bush, companion_tree]

# プロビジョニング
def provision():
    # 定義
    define = get_define()
    # グリッド
    grid_size = pumpkin_size + 1
    grid = (size + 1) // grid_size
    # pumpkin_size, 1, pumpkin_size, 1, ... のマスでプロビジョニング
    for grid_y in range(grid):
        for grid_x in range(grid):
            # 固定定義、その後は0番を固定
            index = (grid_y * grid + grid_x)
            # index番目のプログラムを選択 (定義の数を超えたら0番)
            program = define[index < len(define) and index or 0]
    
            # 場所まで移動
            utils.move_to(grid_x * grid_size, grid_y * grid_size)
            # ドローン設置
            spawn_drone(program)

# 初期化
#set_execution_speed(1)
clear()
provision()
#pumpkin()
#companion(0, 0, Entities.Carrot)
