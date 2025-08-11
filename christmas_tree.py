def christmas_tree(leaf, bulb, height):
    for i in range(height):
        # 前面的空白，讓聖誕樹置中
        spaces = " " * (height - i - 1)
        leaf_bulb = leaf + bulb
        tree = spaces + leaf_bulb * i + leaf
        print(tree)


christmas_tree("*", "0", 5)
