        
from foundations import Block, Placement, Stud
from constructer import Construction
from collections.abc import Iterator
import random

class Builder: 
    def __init__(self, blocks: list[Block] = []):
        self.blocks = blocks
        self.construction = Construction()

        self.z_max = sum(block.height for block in self.blocks)
        self.free_studs: list[Stud] = [Stud(0,0,0)] # First block is always placed at origin

    def place_block(self, block: Block, position: tuple[int, int, int]):
        pass
    def all_configurations(self):
        pass


"""
Notes for later: 

We have to form a DS where we can 'inquire' a coordinate (x,y,z) and it will give us 
info about whether that stud is free (and on an active block) and what are the dimensions of the block that can 
be placed on that stud (ahead, to the right, and above). 
"""