"""footprint_builder that keeps footprint points down to 0.2 m apart."""
from footprint_builder import *
from footprint_builder import B as _B, footprint_pts
from lobe_shapes import *

class B(_B):
    def footprint_pts(self): return footprint_pts(0.2)
