import numpy as np 
import matplotlib.pyplot as plt
from dataclasses import dataclass
from collections.abc import Iterator, Sequence
import random
import tqdm 

TEST_BLOCK_DIMS = {
    "width": 2,
    "length": 4,
    "height": 1
}

TEST_NUM_BLOCKS = 4


class Stud: 
    x: int
    y: int
    z: int
    
@dataclass(frozen=False)
class Block: 
    width: int
    length: int
    height: int = 1

    def __post_init__(self):
        if min(self.width, self.length, self.height) <= 0:
            raise ValueError("Block dimensions must be positive")


    def rot90(self): 
        self.length, self.width = self.width, self.length

    

@dataclass(frozen=True)
class Placement: 
    block: Block
    x: int
    y: int
    z: int 

    def overlaps(self, other: "Placement") -> bool: 
        a, b = self.block, other.block
        
        return (
            self.x < other.x + b.width and other.x < self.x + a.width
            and self.y < other.y + b.length and other.y < self.y + a.length
            and self.z < other.z + b.height and other.z < self.z + a.height
        )

    def connects(self, other: "Placement") -> bool:
        a, b = self.block, other.block

        overlaps_x = (
            self.x < other.x + b.width
            and other.x < self.x + a.width
        )
        overlaps_y = (
            self.y < other.y + b.length
            and other.y < self.y + a.length
        )
        touches_vertically = (
            self.z + a.height == other.z
            or other.z + b.height == self.z
        )

        return overlaps_x and overlaps_y and touches_vertically


