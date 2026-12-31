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

@dataclass
class Position: 
    x: int
    y: int
    z: int

@dataclass
class StudProperties:
    occupied_above: bool = False
    occupied_below: bool = False

@dataclass
class Stud: 
    explored: bool = False
    properties: StudProperties = StudProperties()

class SpatialHashMap:
    def __init__(self):
        self.studs: dict[Position, Stud] = {}

    def explore(self, pos: Position, **properties):

        if pos not in self.studs:
            self.studs[pos] = Stud(explored=True, properties=StudProperties(**properties))

        else: 
            self.studs[pos].explored = True
            for key, value in properties.items():
                setattr(self.studs[pos].properties, key, value)

    def is_explored(self, pos: Position) -> bool:
        return pos in self.studs and self.studs[pos].explored

    def get_properties(self, pos: Position, key: str, default=None):
        if pos in self.studs:
            return getattr(self.studs[pos].properties, key, default)
        else:
            return default

    def __contains__(self, pos: Position) -> bool:
        return self.is_explored(pos)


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

    

@dataclass(frozen=False)
class Placement: 
    block: Block
    position: Position

    def __post_init__(self): 
        self.x = self.position.x
        self.y = self.position.y
        self.z = self.position.z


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


