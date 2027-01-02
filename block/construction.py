from collections.abc import Sequence
from dataclasses import dataclass
from .foundations import Block, Placement, Coordinate
import pyvista as pv
import random
import numpy as np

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

    def calculate_com(self):
        if not self.is_complete:
            raise ValueError("Construction is not complete yet")

        total_mass = sum(p.block.width * p.block.length * p.block.height for p in self.placements)
        if total_mass == 0:
            raise ValueError("Total mass is zero, cannot compute center of mass")

        com_x = sum((p.position.x + p.block.width / 2) * (p.block.width * p.block.length * p.block.height) for p in self.placements) / total_mass
        com_y = sum((p.position.y + p.block.length / 2) * (p.block.width * p.block.length * p.block.height) for p in self.placements) / total_mass
        com_z = sum((p.position.z + p.block.height / 2) * (p.block.width * p.block.length * p.block.height) for p in self.placements) / total_mass

        self.com = Coordinate(com_x, com_y, com_z)

    def calculate_foundation_polygon(self) -> tuple[Coordinate, ...]:
        # Calculate convex hull of foundation blocks
        
        if not self.placements:
            raise ValueError("Cannot calculate a foundation polygon for an empty construction")

        foundation_z = min(p.position.z for p in self.placements)
        foundation_placements = [
            p for p in self.placements if p.position.z == foundation_z
        ]

        corners = sorted({
            corner
            for p in foundation_placements
            for corner in (
                (p.position.x, p.position.y),
                (p.position.x + p.block.width, p.position.y),
                (p.position.x + p.block.width, p.position.y + p.block.length),
                (p.position.x, p.position.y + p.block.length),
            )
        })

        def cross(origin, first, second):
            return (
                (first[0] - origin[0]) * (second[1] - origin[1])
                - (first[1] - origin[1]) * (second[0] - origin[0])
            )

        lower = []
        for corner in corners:
            while len(lower) >= 2 and cross(lower[-2], lower[-1], corner) <= 0:
                lower.pop()
            lower.append(corner)

        upper = []
        for corner in reversed(corners):
            while len(upper) >= 2 and cross(upper[-2], upper[-1], corner) <= 0:
                upper.pop()
            upper.append(corner)

        hull = lower[:-1] + upper[:-1]
        self.foundation_polygon = tuple(
            Coordinate(x, y, foundation_z) for x, y in hull
        )
        return self.foundation_polygon

    def stable_calculation(self): 

        if (not self.is_complete):
            raise ValueError("Construction is not complete yet")


        self.calculate_com()
        foundation = self.calculate_foundation_polygon()

        if self.com.z < foundation[0].z:
            raise ValueError("Center of mass is below the foundation plane, which is physically impossible")

        self.is_stable = all(
            (b.x - a.x) * (self.com.y - a.y)
            - (b.y - a.y) * (self.com.x - a.x) >= -1e-9
            for a, b in zip(foundation, foundation[1:] + foundation[:1])
        )

    def viz_construction(self, block_opacity=0.6, stud_radius=0.3, stud_height=0.15):
    
        if self.is_complete: 
            self.stable_calculation()
            plotter = pv.Plotter()

            for p in self.placements: 
                bounds = (
                    p.position.x, p.position.x + p.block.width,
                    p.position.y, p.position.y + p.block.length,
                    p.position.z, p.position.z + p.block.height
                )

                box = pv.Box(bounds=bounds)
                rand_color = [random.random() for _ in range(3)]
                plotter.add_mesh(box, color=rand_color, opacity=block_opacity, show_edges=True)

                #stud_radius = 0.3
                #stud_height = 0.15
                for x in range(p.block.width):
                    for y in range(p.block.length):
                        stud = pv.Cylinder(
                            center=(
                                p.position.x + x + 0.5,
                                p.position.y + y + 0.5,
                                bounds[5] + stud_height / 2,
                            ),
                            direction=(0, 0, 1),
                            radius=stud_radius,
                            height=stud_height,
                            resolution=24,
                        )
                        plotter.add_mesh(stud, color=rand_color, opacity=block_opacity)

            # Red point for center of mass
            plotter.add_mesh(pv.Sphere(radius=0.2, center=(self.com.x, self.com.y, self.com.z)), color='red', opacity=1)

            # Show the support polygon slightly below the ground plane to avoid z-fighting.
            support_color = "green" if self.is_stable else "red"
            polygon_points = np.array([
                (point.x, point.y, point.z - 0.0)
                for point in self.foundation_polygon
            ])
            polygon_faces = np.array(
                [len(polygon_points), *range(len(polygon_points))],
                dtype=np.int64,
            )
            plotter.add_mesh(
                pv.PolyData(polygon_points, faces=polygon_faces),
                color=support_color,
                opacity=1,
                show_edges=True,
                edge_color=support_color,
                line_width=4,
            )
            plotter.add_mesh(
                pv.Sphere(
                    radius=0.2,
                    center=(
                        self.com.x,
                        self.com.y,
                        self.foundation_polygon[0].z - 0.0,
                    ),
                ),
                color=support_color,
            )
            
            pv.Plotter.show_grid(plotter)
            plotter.show()

        else: 
            print("Construction is not complete yet. Cannot visualize.")


        