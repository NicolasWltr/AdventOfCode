def solve_first(data):
    data = [list(x) for x in data.strip().split('\n')]

    return solve_data(data)


def solve_second(data):
    data = [[x for row in data.strip().split('\n') for x in list(row)]]

    return solve_data(data)

def solve_data(data):
    sum = 0
    
    for row in data:    
        for length in range(1, len(row)+1):
            check = row[:length]
            if check_repeats(row, check):
                sum+=length
                break

    return sum    

def check_repeats(data, check):
    for i in range(len(check)):
        if i >= len(data):
            return True
        if check[i] != data[i]:
            if check[i] == '?':
                check[i] = data[i]
            elif data[i] != '?':
                return False

    return check_repeats(data[len(check):], check)