size = 10

# 1ひまわりを植える関数
def plant_sunflower(for_harvest=False):
	# 収穫
	harvest()

	# 耕されてなければ耕す
	if not get_ground_type() == Grounds.Soil:
		till()

	# ひまわりを植える
	plant(Entities.Sunflower)

	# 肥料をまく
	if for_harvest:
		while not can_harvest():
			use_item(Items.Fertilizer)

		# 感染解除
		use_item(Items.Weird_Substance)

# ひまわり一連の処理
def sunflower():
    # size-1個は全部はなびら最小のひまわりを植える
    for i in range(size - 1):
        # ひまわりを測定し、7じゃなかったらやり直す
        while measure() != 7:
            # ひまわりを植える
            plant_sunflower()

        # 移動
        move(East)

    while True:
        # 最後のひまわりを植える
        plant_sunflower(True)

# メイン
if __name__ == "__main__":
    set_world_size(size)
    #set_execution_speed(0.5)
    clear()

    change_hat(Hats.Sunflower_Hat)

    sunflower()
