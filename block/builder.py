        
from foundations import Block, SpatialHashMap
from foundations import Placement, Stud, Position
from construction import Construction
from collections.abc import Iterator
import random


TEST_BLOCK_DIMS = {
    "width": 2,
    "length": 4,
    "height": 1
}

TEST_NUM_BLOCKS = 4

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

        self.map.explore(Position(0,0,0), occupied = False)

        # for sampling in O(1)
        self._available_list: list[Position] = []
        self._pos_to_idx: dict[Position, int] = {}

        self.MAX_ITER = 20

        self.set_availability(pos=Position(0,0,0), is_available=True)

    def set_availability(self, pos: Position, is_available: bool) -> None:
        was_available = self.map.availability.get(pos, False)
        self.map.availability[pos] = is_available

        if is_available and not was_available:
            # Add to the end of the list: O(1)
            self._pos_to_idx[pos] = len(self._available_list)
            self._available_list.append(pos)

        elif not is_available and was_available:
            # Swap with the last element and pop: O(1)
            idx_to_remove = self._pos_to_idx.pop(pos)
            last_pos = self._available_list.pop()
            
            if idx_to_remove < len(self._available_list):
                self._available_list[idx_to_remove] = last_pos
                self._pos_to_idx[last_pos] = idx_to_remove

    def sample_position(self) -> Position:

        if not self._available_list:
            raise ValueError("No available positions to sample.")
        return random.choice(self._available_list)

    def sample_many_positions(self, k: int) -> list[Position]:

        return random.sample(self._available_list, k)

    def get_all_available_positions(self) -> list[Position]:

        return list(self._available_list)
    
    """ def pre_place_step(self, placement: Placement) -> bool: 
        # given a placement, we will update the free position stud properties

        block_height = placement.block.height
        block_length = placement.block.length
        block_width = placement.block.width

        valid = False
        for x in range(block_width):
            for y in range(block_length):
                for z in range(block_height):
                    exp_pos = Position(x + placement.position.x, 
                                    y + placement.position.y, 
                                    z + placement.position.z)
                    
                    self.map.explore(exp_pos)
                    exp_stud = self.map.studs[exp_pos]

                    OA = exp_stud.occupied_above
                    OB = exp_stud.occupied_below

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


        return valid  """
                
    def post_place_step(self, placement: Placement): 

        # the block has been placed, we now have to update all the studs at that 
        # z-level to have OA true
        # all the studs above that z-level to have OB true

        block_height = placement.block.height
        block_length = placement.block.length
        block_width = placement.block.width

        for x in range(block_width):
            for y in range(block_length):
                for z in range(block_height):
                    this_pos = Position(x + placement.position.x, 
                                    y + placement.position.y, 
                                    z + placement.position.z)

                    abov_pos = Position(x + placement.position.x, 
                                    y + placement.position.y, 
                                    z + placement.position.z + 1)
                    
                    belo_pos = Position(x + placement.position.x, 
                                    y + placement.position.y, 
                                    z + placement.position.z - 1)

                    self.map.explore(this_pos)
                    self.map.explore(abov_pos)
                    self.map.explore(belo_pos)
                    

                    above_stud = self.map.studs[abov_pos]
                    this_stud = self.map.studs[this_pos]
                    belo_stud = self.map.studs[belo_pos]


                    this_stud.occupied = True

                    # Now for availabilities: 
                    # An occupied stud is not available, but if the stud is not occupied and either above and below are, then it is available

                    self.set_availability(this_pos, False)

                    if (not above_stud.occupied):
                        self.set_availability(abov_pos, True)
                    if (not belo_stud.occupied and belo_pos.z >= 0):
                        self.set_availability(belo_pos, True)


            

    def place_step(self, block: Block, position: Position, base: bool = False):
        if base: 
            # This is the first block so position is irrelevant now
            placement = Placement(block, Position(0,0,0))
        else:
            placement = Placement(block, position)


        #valid = self.pre_place_step(placement)
        #if not valid:
        #    raise ValueError("Invalid placement!")
        
        self.construction.add(placement)
        self.post_place_step(placement)

        
    def random_configuration(self): 

        for i, block in enumerate(self.blocks): 
            print(f"Placing block no. {i}")
            
            counter = 0
            sample_valid = False

            rand_flip = random.randint(0,1)
            if rand_flip == 1: 
                block = Block(block.length, block.width, block.height)

            block_width, block_length = block.width, block.length
            
            while not sample_valid and (counter < self.MAX_ITER):
                counter += 1
                candidate_pos = self.sample_position()

                # now we choose a random stud on the candidate block
                rand_x, rand_y = random.randint(0, block_width - 1), random.randint(0, block_length-1)
                rand_pos = Position(candidate_pos.x - rand_x, candidate_pos.y - rand_y, candidate_pos.z)

                
                try: 
                    self.place_step(block, rand_pos)
                    sample_valid = True
                except Exception as ex: 
                    continue

            if not sample_valid: 
                raise ValueError(f"Failed to place block in {self.MAX_ITER} iterations")

        print("Completed!")
        self.construction.complete()
        self.construction.viz_construction()

    def all_configurations(self):
        pass


if __name__ == "__main__":

    tw = TEST_BLOCK_DIMS["width"]
    tl = TEST_BLOCK_DIMS["length"]
    th = TEST_BLOCK_DIMS["height"]

    n = TEST_NUM_BLOCKS
    test_block = Block(width=tw, length=tl, height=th)
    list_blocks = [test_block] * n

    test_builder = Builder(blocks=list_blocks)

    test_builder.random_configuration()