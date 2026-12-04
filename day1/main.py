import asyncio, os, re
from logit.logger import logger
from collections import Counter
from functools import reduce

async def read_file(filename:str):
    filepath = os.path.join(os.getcwd(), filename)
    with open(filepath, "r") as f:
        content = f.read()
        return content

async def part1():

    # _input = await read_file("day1/test-input.txt")
    # matches = re.findall(pattern=r"\d{2}", string=_input)
    
    # puzzle-input pattern
    _input = await read_file("day1/puzzle-input.txt")
    matches = re.findall(pattern=r"\d{3}", string=_input)
    
    # logger.info(matches)
    count = Counter(matches)
    # logger.info(count)

    reverse_items = sorted(count.values(), reverse=True)[:3]
    items = [
        int(k)
        for k, v in count.items()
        if v in reverse_items
    ]
    # logger.info(f"{items=}")

    _answer = reduce(
        lambda acc, i: acc*i,
        items,
        1 
    )
    logger.info(f"PART 1: {_answer}")
    return 

async def part2():
    # _input = await read_file("day1/test-input.txt")
    # matches = re.findall(pattern=r"\d{2}", string=_input)
    
    # puzzle-input pattern
    _input = await read_file("day1/puzzle-input.txt")
    matches = re.findall(pattern=r"\d{3}", string=_input)
    
    # logger.info(matches)
    count = Counter(matches)
    # logger.info(count)

    reverse_items = sorted(count.values())[:3]
    items = [
        int(k)
        for k, v in count.items()
        if v in reverse_items
    ]
    # logger.info(f"{items=}")

    _answer = reduce(
        lambda acc, i: acc*i,
        items,
        1 
    )
    logger.info(f"PART 2: {_answer}")
    
    return 

async def main():
    await part1()
    await part2()



if __name__ == '__main__':
    asyncio.run(main())