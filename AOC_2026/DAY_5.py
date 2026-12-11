def solve_first(data):
    return solve(data, 3, None)


def solve_second(data):
    return solve(data, None, 9999)


def solve(data, presses, limit):
    buttons = list(parse(data))

    values = {0}
    current = {0}
    depth = 0

    while current and (presses is None or depth < presses):
        following = set()

        for value in current:
            for button in buttons:
                result = press(value, button, limit)

                if result not in values:
                    values.add(result)
                    following.add(result)

        current = following
        depth += 1

    return sum(values)


def parse(data):
    data = data.strip().split('[')

    for i in data:
        if i.strip():
            i = i.replace(']', '').strip()
            yield i


def press(value, button, limit):
    if '*' in button:
        result = value * int(button.replace('*', ''))
    elif '/' in button:
        result = value // int(button.replace('/', ''))
    elif '->' in button:
        f, t = button.split('->')
        result = int(str(value).replace(f, t))
    elif button == 'oct':
        result = int(oct(value)[2:])
    elif button == 'bksp':
        result = value // 10
    elif value == 0:
        result = int(button)
    else:
        result = int(str(value) + button)

    if limit is not None and result > limit:
        return value

    return result
