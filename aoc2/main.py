

def part1():
    invalids_sum = 0
    with open("input.txt", "r") as file:
        input = file.read()
        values = input.split(",")
        
        for ids in values:
            start, end = ids.split('-')
            for i in range(int(start), int(end) + 1):
                if len(str(i)) % 2 == 0:
                    s = str(i)
                    half = len(s) // 2
                    if s[:half] == s[half:]:
                        invalids_sum += i
    print(invalids_sum)

def part2():
    invalids_sum = 0
    with open("input.txt", "r") as file:
        input = file.read()
        values = input.split(",")
    for item in values:
        start, end = item.split("-")
        for num in range(int(start), int(end) + 1):
            string = str(num)
            for size in range(1, len(string) // 2 + 1):
                if len(string) % size != 0:
                    continue
                match = True
                for i in range(len(string)):
                    if string[i] != string[i % size]:
                        match = False
                if match:
                    invalids_sum += num
                    break
    print(invalids_sum)


if __name__ == "__main__":
    part1()
    part2()