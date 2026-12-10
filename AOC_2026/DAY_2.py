def solve_first(data):
    return calc_distance(list(data.strip()))
    

def solve_second(data):
    steps = list(data.strip())

    order = ['r', 'v', 'b', 'g', 'y', 'o']

    steps.sort(key=lambda x: order.index(x))

    return calc_distance(steps)

def calc_distance(data):
    order = ['r', 'o', 'y', 'g', 'b', 'v']
    current = 'r'

    distance = 0

    for step in data:
        from_index = order.index(current)
        to_index = order.index(step)

        current = step

        step_distance = (to_index - from_index - 1) % len(order) + 1

        distance += step_distance

    return distance