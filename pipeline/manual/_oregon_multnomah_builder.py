"""footprint_builder on UTM zone 10N metres from the footprint's centroid."""
from pyproj import Transformer
from shapely.geometry import Polygon
from footprint_builder import *
from footprint_builder import B as _B, dedupe
from lobe_shapes import *
import footprints

class B(_B):
    def footprint_pts(self):
        t=Transformer.from_crs("EPSG:4326","EPSG:32610",always_xy=True)
        g=Polygon([t.transform(*p) for p in footprints.get()["outline"]]); c=g.centroid
        return dedupe([[x-c.x,y-c.y] for x,y in list(g.exterior.coords)[:-1]])
