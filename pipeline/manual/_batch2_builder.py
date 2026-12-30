"""footprint_builder with the older flat roof: a fan from the centre, which is wrong on L- and U-shaped footprints.
Kept so these models stay as reviewed; new scripts should use footprint_builder."""
from footprint_builder import *
from footprint_builder import B as _B

class B(_B):
    def flat_roof(self,h,mat="roof",overhang=0.25):
        pts=self._offset(overhang)
        c=[self.cx,h,-self.cy]
        for i in range(len(pts)):
            a,b=pts[i],pts[(i+1)%len(pts)]
            self.tri(mat,c,self.P(b,h),self.P(a,h))
        self.walls(h+0.35,h,mat,pts)  # parapet/fascia
