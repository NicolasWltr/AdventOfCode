def solve_first(data):
    return sort_by_count_and_return_top_three(data, reverse=True)

def solve_second(data):
    return sort_by_count_and_return_top_three(data, reverse=False)



def sort_by_count_and_return_top_three(data, reverse=True):
    data = data.strip().split('\n')
    
    commons = {}
    for e in data:
        if e in commons:
            commons[e] += 1
        else:
            commons[e] = 1

    count = [(k, v) for k, v in commons.items()]

    count.sort(key=lambda x: x[1], reverse=reverse)
    
    return int(count[0][0]) * int(count[1][0]) * int(count[2][0])

