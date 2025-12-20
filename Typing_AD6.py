def change_lists(l1: list, l2: list) -> list:
        combined = set(l1 + l2)
        return [x ** 3 for x in combined]


print(change_lists([1, 2, 3], [2, 3, 6]))