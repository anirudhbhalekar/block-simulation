        
from block.foundations import Block, SpatialHashMap
from block.foundations import Placement, Stud, Position, StudProperties
from block.construction import Construction
from collections.abc import Iterator
import random


"""
Builder class will be responsible for making the construction. 
The Construction class really is just a Blocks class, but 
the names would be too similar

The idea as of now is to have an *ordered list* of blocks. 
The order makes this more tractable. Iterating down the order, 
we have a tree for each choice: do we rotate or do we not. 

For each placed block, we liberate some available 
"""

class Builder: 
    def __init__(self, blocks: list[Block] = []):
        self.blocks = blocks
        self.construction = Construction()
        self.map = SpatialHashMap()

        self.map.explore(Position(0,0,0), occupied_above = False, occupied_below = True)


    def pre_place_step(self, placement: Placement) -> bool: 
        # given a placement, we will update the free position stud properties

        block_width, block_length = placement.block.width, placement.block.length

        valid = False
        for x in range(block_width):
            for y in range(block_length):
                exp_pos = Position(x + placement.position.x, 
                                   y + placement.position.y, 
                                   0 + placement.position.z)
                exp_stud = self.map.studs[exp_pos]

                OA = exp_stud.properties.occupied_above
                OB = exp_stud.properties.occupied_below

                if exp_stud.explored:
                    # not all studs can be floating, at least one connection needs to existing
                    # no stud can have OA and OB be true 
                    if OA and OB: 
                        valid = False
                        return False
                    if (not OA) and (not OB): 
                        continue
                    if (OA != OB): 
                        valid = True


        return valid 
                
    def post_place_step(self): 
        pass

    def place_step(self, block: Block, position: Position, base: bool = False):
        if base: 
            # This is the first block so position is irrelevant now
            placement = Placement(block, Position(0,0,0))
        else:
            placement = Placement(block, position)


        self.construction.add(placement)

    def all_configurations(self):
        pass


"""

"""