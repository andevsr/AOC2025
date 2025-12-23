
def part1():
    state = 50
    count = 0
    with open("input.txt", "r") as file:
        lines = file.readlines()
        for line in lines:
            if line.startswith("L"):
                distance = int(line[1:])
                state = (state - distance) % 100
            elif line.startswith("R"):
                distance = int(line[1:])
                state = (state + distance) % 100
            if state == 0:
                count += 1
    print(count)

def part2():
    
    def dial(state, direction, distance):
        x = 0
        clicks = 0
        if direction == 'L':
            y = state - distance
            clicks = ((state-1) // 100) - ((y-1) // 100)
            x = y % 100
        if direction == 'R':
            y = state + distance
            clicks = (y // 100) - (state // 100)
            x = y % 100
        return x, clicks
    
    state = 50
    count = 0
    with open("input.txt", "r") as file:
        lines = file.readlines()
        for line in lines:
            direction = line[0]
            distance = int(line[1:])
            point, clicks = dial(state, direction, distance)
            count += clicks
            state = point
    print(count)
    


if __name__ == "__main__":
    part1()
    part2()
    
