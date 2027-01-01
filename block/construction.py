from collections.abc import Sequence
from dataclasses import dataclass
from foundations import Block, Placement
import matplotlib.pyplot as plt


class Construction:
    def __init__(self, placements: Sequence[Placement] = ()):
        self.placements = tuple(placements)
        self.blocks = tuple(p.block for p in placements)
        self.is_complete = False
        self.is_stable = False


    def can_add(self, p: Placement) -> bool:
        b = p.block
        if len(self.placements) == 0:
            return True
        
        is_overlapping = any(p.overlaps(q) for q in self.placements)
        is_connecting = any(p.connects(q) for q in self.placements)

        return not is_overlapping and is_connecting

    def add(self, p: Placement):
        if not self.can_add(p):
            raise ValueError("Cannot add placement: overlaps or out of bounds or does not connect to existing blocks")
        
        self.placements += (p,)
        self.blocks += (p.block,)
        

    def complete(self):
        self.is_complete = True

    def viz_construction(self):

        if self.is_complete: 
            print("Construction is complete.")
            fig = plt.figure(figsize=(10, 7))
            ax = fig.add_subplot(111, projection='3d')

            for p in self.placements:
                b = p.block
                ax.bar3d(p.x, p.y, p.z, b.width, b.length, b.height, alpha=1)


            ax.set_xlabel('X')
            ax.set_ylabel('Y')
            ax.set_zlabel('Z')
            ax.set_aspect('equal')
            plt.title('Construction Visualization')
            plt.show()
        else: 
            print("Construction is not complete yet. Cannot visualize.")


    def stable_calculation(self): 

        if (not self.is_complete):
            raise ValueError("Construction is not complete yet")

        