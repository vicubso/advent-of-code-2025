# ---
# jupyter:
#   jupytext:
#     cell_metadata_filter: -all
#     custom_cell_magics: kql
#     text_representation:
#       extension: .py
#       format_name: percent
#       format_version: '1.3'
#       jupytext_version: 1.11.2
#   kernelspec:
#     display_name: aoc2025
#     language: python
#     name: python3
# ---

# %% [markdown]
# # AoC 2025, day 1

# %%
import aocd # Advent of Code Data

# %%
puzzle = aocd.models.Puzzle(year=2025, day=1) # Get puzzle
input_data = puzzle.input_data # Get input data

# %%
# Open puzzle in browser, only if file is being run as notebook
from IPython import get_ipython
if get_ipython() is not None:
    puzzle.view()
else:
    print("Not opening puzzle, since file is not being run as notebook")


# %% [markdown]
# ## Part 1

# %%
def part_1(data):
    current_position = 50
    number_of_zeros = 0
    for line in data.split('\n'):
        instruction = ((line[0]=='R') - (line[0]=='L')) * int(line[1:])
        current_position = (current_position + instruction) % 100 
        number_of_zeros += (current_position == 0)
    return number_of_zeros


# %%
print("Solving part 1...")
solution_1 = part_1(input_data)
print("Part 1 solution:", solution_1)

# %%
# Submit answer
print("Sumbitting answer to part 1...")
aocd.submit(answer=solution_1, day=puzzle.day, year=puzzle.year, part='a')

# %% [markdown]
# ## Part 2


# %%
def part_2(data):
    position = 50
    zero_crossings = 0

    for line in data.strip().split('\n'):
        sign = 1 * ((line[0]=='R') - (line[0]=='L')) 
        instruction = int(line[1:])
        laps, rem = divmod(instruction, 100)
        zero_crossings += laps
        # steps needed to reach 0 next (not counting "starting on 0" as a hit)
        if sign == 1:
            dist = 100 if position == 0 else 100 - position
        else:
            dist = 100 if position == 0 else position
        if rem >= dist:
            zero_crossings += 1
        position = (position + sign * instruction) % 100
    return zero_crossings



# %%
print("Solving part 2...")
solution_2 = part_2(input_data)
print("Part 2 solution:", solution_2)

# %%
# Submit answer
print("Sumbitting answer to part 2...")
aocd.submit(answer=solution_2, day=puzzle.day, year=puzzle.year, part='b')
