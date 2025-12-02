import os

def cycle(current_index, cipher_instruction):
    direction = cipher_instruction[:1]
    steps = int(cipher_instruction[1:])
    stop_point = current_index
    if direction == "L":
        stop_point = stop_point - steps
        if stop_point < 0:
            stop_point = stop_point + 100
    elif direction == "R":
        stop_point = stop_point + steps
        if stop_point >= 100:
            stop_point = stop_point - 100
    
    if os.environ.get('ADVENT_DEBUG'):
        print("{0}>{1} {2} {3}steps".format(current_index,stop_point,cipher_instruction, steps))
    
    return stop_point

if __name__ == "__main__":
    current_index = 50
    zero_hits = 0
    s = ""
    while True:
        try:
            s = input()
        except EOFError:
            break

        if s == None:
            break
        current_index = cycle(current_index, s)
        if current_index == 0:
            zero_hits = zero_hits + 1
    print(zero_hits)