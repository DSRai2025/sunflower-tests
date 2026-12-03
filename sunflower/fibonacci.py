import sys
import typing

"""
def fibonacci(rank):
    rank = int(rank)
    if not rank in range(6):
        raise ValueError("fibonacci only works for positive values up to 5")

    values = [0, 1, 1, 2, 3, 5]
    return values[rank]

"""
def fibonacci(rank):
    if not isinstance(rank, int):
        raise ValueError(f'{rank} is not integer, only integers please')

    if rank == 0:
        return 0
    elif rank == 1:
        return 1
    else:
        ans_stack = [0, 1]
        for i in range(2, rank):
            res = ans_stack[0]+ans_stack[1]
            #Update the stack
            ans_stack[0] = ans_stack[1]#.pop(0)
            ans_stack[1] = res

        return ans_stack[0]+ans_stack[1]

        

