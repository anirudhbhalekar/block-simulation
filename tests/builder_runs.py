import random
import sys
from pathlib import Path
from block.builder import Builder
from block.foundations import Block


TEST_BLOCK_DIMS = {
    "width": 2,
    "length": 4,
    "height": 1
}

TEST_NUM_BLOCKS = 15

if __name__ == "__main__":

    tw = TEST_BLOCK_DIMS["width"]
    tl = TEST_BLOCK_DIMS["length"]
    th = TEST_BLOCK_DIMS["height"]

    n = TEST_NUM_BLOCKS
    test_block = Block(width=tw, length=tl, height=th)
    list_blocks = [test_block] * n

    test_builder = Builder(blocks=list_blocks, ground_plane=False)

    test_builder.random_configuration(viz=True)