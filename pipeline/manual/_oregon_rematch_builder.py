"""Footprint-rooted builder for the Oregon held rematch of 2026-12-28 (Clackamas, Jackson, Lane, Marion, Yamhill).
Each script holds its own FOOTPRINTS: Overture GERS ID, version and lon/lat outline.
Each building script is bespoke: form/material/roof/openings from nomination text and photos.
B.set_poly(i) switches between the footprints of a multi-building listing.
Plan x=east, y=north metres, first footprint's vertex-mean origin; glTF [x,height,-y]."""
import math
from _oregon_tranche1_helpers import band,panels,rect,setpts,prism,cone,shed,gable_prism,hip_prism,dormer
from _oregon_review_helpers import porch_cols,bay,turret,arch_front,belvedere,monitor,chimney_at,gablet,band2,cap

from footprint_builder import *
from footprint_builder import B as _B

def footprint_polys(rings):
    lon0=sum(p[0] for p in rings[0])/len(rings[0]); lat0=sum(p[1] for p in rings[0])/len(rings[0]); polys=[]
    for ring in rings:
        out=[]
        for lon,lat in ring[:-1]:
            p=[(lon-lon0)*111320*math.cos(math.radians(lat0)),(lat-lat0)*110540]
            if not out or math.hypot(p[0]-out[-1][0],p[1]-out[-1][1])>0.35: out.append(p)
        polys.append(out)
    return polys
def dims(pts):
    xs=[p[0] for p in pts]; ys=[p[1] for p in pts]
    return max(xs)-min(xs),max(ys)-min(ys)

class B(_B):
    def __init__(self, ref, name, footprints_, **colors):
        footprints.use(footprints_, name=name); self.polys=footprint_polys([f["outline"] for f in footprints_])
        super().__init__(ref, **colors)
    def footprint_pts(self): return self.polys[0]
    def set_poly(self,i):
        self.pts=self.polys[i]; self.cx=sum(p[0] for p in self.pts)/len(self.pts); self.cy=sum(p[1] for p in self.pts)/len(self.pts)
    def set_pts(self,pts):
        self.pts=pts; self.cx=sum(p[0] for p in pts)/len(pts); self.cy=sum(p[1] for p in pts)/len(pts)
    def lobe(self,xmin=-1e9,xmax=1e9,ymin=-1e9,ymax=1e9):
        """Clip active footprint to a local-metre box: delineated historic lobe."""
        from shapely.geometry import Polygon,box
        from shapely.ops import unary_union
        inter=Polygon(self.pts).intersection(box(xmin,ymin,xmax,ymax))
        if inter.is_empty: raise ValueError('empty lobe')
        if inter.geom_type=='MultiPolygon': inter=max(inter.geoms,key=lambda g:g.area)
        pts=[[x,y] for x,y in inter.exterior.coords[:-1]]
        self.set_pts(pts); return pts

def volume(b,eave,roof='gable',total=None,mat='wall'):
    b.walls(eave,mat=mat)
    if roof=='flat': b.flat_roof(eave)
    elif roof=='hip': b.gable_roof(eave,total or eave+2.5,hip=True)
    elif roof=='gable': b.gable_roof(eave,total or eave+2.5,hip=False)
    elif roof=='mansard':
        b.gable_roof(eave,(total or eave+3),hip=True)
        band(b,eave-0.1,eave+0.5,'roof',0.35)
def storefront(b,edge,count,h=3.4,w=2.2):
    panels(b,edge,count,0.25,h,w=w,doors={count//2})
    band(b,h,h+0.45,'trim',0.12)

def spire(b,x,y,h0,h,r=1.2,mat='wall'):
    prism(b,x,y,r,h0,h,mat=mat,n=8); cone(b,x,y,r*1.25,h,h+3.2,mat='roof',n=8)

def finish(b, county):
    """Write the glTF where the county index expects it."""
    out = ROOT/f"models/oregon/{county}/models-by-gers/{b.gers}.gltf"
    print(b.ref, b.write(out), "->", out)
