import time
import math

def part1(data):
    string, index, length = data
    n = 1
    while len(string) < (index+length+1):
        string = string + string[n-1:n-1+n][::-1]
        n += 1
    #calculate distance from end of string
    diff = index - len(string) - 1
    return string[diff:diff+length]

def part2(data):
    string, index, length = data
    index += 100000000000000
    #minimum number of iterations required to be long enough for the index + length
    num = math.ceil(-.5 + (1 + 8*(index+length))**(1/2)/2)
    n = 1
    while len(string) < (num+1)*2:
        string = string + string[n-1:n-1+n][::-1]
        n += 1
    # at this point, we have a string long enough to perform the final operation to get it long enough
    # for the password
    #Now, perform the final operation
    end = string[num-1:num-1+num][::-1]
    #this is how long the string would be if we'd actually done it
    theoretical_length = int(num*(num+1)/2)

    #now calculate the new index relative to the final piece
    #this should tell us how far from the end of the string our password starts?
    #So I apparently need to subtract the length of the original seed. Not sure why...
    #I figured it out by trial and error, lol
    diff = index - theoretical_length - 1 - len(data[0])

    return end[diff:diff+length]

with open("input.txt") as file:
    data = file.read().split("\n")

data[0] = data[0].split(": ")[1]
data[1] = int(data[1].split(": ")[1])
data[2] = int(data[2].split(": ")[1])

start = time.perf_counter()
res1 = part1(data)
print(f"Part 1: {res1} -- {time.perf_counter()-start:.4f} s")
start = time.perf_counter()
res2 = part2(data)
print(f"Part 2: {res2} -- {time.perf_counter()-start:.4f} s")