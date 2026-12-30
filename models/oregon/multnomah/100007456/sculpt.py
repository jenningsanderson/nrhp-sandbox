# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys,math; from pathlib import Path
sys.path.insert(0,str((_REPO / 'pipeline/manual')))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'342eefd0-a196-4d84-be88-8a7e8c8be291','version':1,
  'outline':[[-122.6780446,45.5253981],[-122.6780405,45.5252587],[-122.6776859,45.5252638],[-122.67769,45.5254032],[-122.6780446,45.5253981]]},
]
footprints.use(FOOTPRINTS, name='Golden West Hotel')
from _oregon_helpers import finish,panels,band,T
REF="100007456"; AZ=45
# NPS Text/Photos URLs return placeholder PNG; nomination read from City of Portland
# PDF cached conflation/oregon/cache/100007456-PortlandNomination.pdf, photos viewed.
# Text: 5-story French Renaissance, floors1-4 brick (painted white in photos),
# corbel string courses, corbelled cornice, 5th mansard standing-seam metal
# (teal in photos) sloping in S/E, pedimented gabled dormers, S facade 7 bays
# pilasters narrow/wide, segmental-arch windows 2-4, storefronts+awnings,
# inset SE corner entrance, GOLDEN WEST blade sign. E facade similar, fire escape.
# Footprint 27.7x15.4 rect: e1 S, e2 E. Height 18.2.
b=B(REF,wall=(0.90,0.88,0.84),roof=(0.20,0.45,0.45),trim=(0.95,0.93,0.88),accent=(0.25,0.25,0.27))
b.walls(13.8,mat="wall")
for h in (4.2,7.4,10.6): band(b,h,h+0.28,"trim",0.10)
band(b,13.55,14.05,"trim",0.24)        # corbelled cornice
t=T(b,b.cx,b.cy,0)
# mansard: sloped S/E/N/W strips to inset flat roof
for (cu,cv,su,sv) in [(0,-7.35,27.7,0.1)]:
 pass
# sloped mansard walls as quads footprint->inset rect
inset=[t.pt(-12.2,-5.6),t.pt(12.2,-5.6),t.pt(12.2,5.6),t.pt(-12.2,5.6)]
outer=b.pts
# outer order e0 W top->bottom etc; build mansard from rect corners matching inset
oc=[t.pt(-13.85,-7.7),t.pt(13.85,-7.7),t.pt(13.85,7.7),t.pt(-13.85,7.7)]
for i in range(4):
 a,c=oc[i],oc[(i+1)%4]; a2,c2=inset[i],inset[(i+1)%4]
 b.quad("roof",b.P(a,14.0),b.P(c,14.0),b.P(c2,17.4),b.P(a2,17.4))
t.walls(0,0,24.4,11.2,17.9,17.4,mat="roof"); t.slab(0,0,24.6,11.4,18.0,mat="roof")
t.box(0,0,18.0,18.35,5,2.5,mat="roof")  # iter3 indep: low roof-colour skylight, was white block dominating mansard
for f in range(3):
 panels(b,1,11,5.0+f*3.2,6.9+f*3.2,w=1.0,arch=True)   # S 7 bays narrow/wide pairs
 panels(b,2,6,5.0+f*3.2,6.9+f*3.2,w=1.0,arch=True)    # E
 panels(b,3,9,5.0+f*3.2,6.9+f*3.2,w=1.0,arch=True)    # N recessed
panels(b,1,5,0.3,3.6,w=3.2); panels(b,2,3,0.3,3.6,w=2.6)  # storefronts
for x in (-10,-6,-2,2,6,10):           # S dormers in mansard
 t.box(x,-6.55,14.6,16.3,1.15,0.9,mat="trim"); t.box(x,-7.05,14.9,16.0,0.8,0.15,mat="glass")
 t.pyramid(x,-6.55,1.5,1.2,16.3,16.9,mat="roof")
for y in (-4,0,4):                     # E dormers
 t.box(12.9,y,14.6,16.3,0.9,1.15,mat="trim"); t.box(13.4,y,14.9,16.0,0.15,0.8,mat="glass")
 t.pyramid(12.9,y,1.2,1.5,16.3,16.9,mat="roof")
t.box(13.9,-7.7,6.0,9.5,0.16,1.05,mat="accent")  # iter3 indep: blade sign shrunk, was black slab obscuring SE corner
# iter3 indep: awnings across S+E storefronts (was same slab x3); fire escapes S+E (photos 1-3)
for x in (-9,-4.5,0,4.5,9): t.slab(x,-8.45,4.0,1.15,3.95,mat="accent")
for y in (-4.5,0,4.5): t.slab(14.45,y,1.15,3.6,3.95,mat="accent")
for h in (4.45,7.65,10.85):
 t.slab(-3,-8.6,4.6,0.95,h,mat="accent"); t.box(-3,-9.05,h,h+0.85,4.6,0.08,mat="accent")
 t.slab(14.6,0,0.95,4.6,h,mat="accent"); t.box(15.05,0,h,h+0.85,0.08,4.6,mat="accent")
finish(b=b,ref=REF,az=AZ,eave=14.0,total=18.7,
 evidence=["Portland nomination (NPS PDFs are placeholders): 5-story, brick floors1-4, corbel courses/cornice, metal mansard 5th w/ pedimented dormers, 7-bay S, segmental-arch windows, storefronts, inset SE entry, blade sign",
           "Photos viewed: white-painted brick, teal mansard+dormers, fire escape E, storefront base"],
 gaps=["Fire escape simplified to awning/sign elements; skylight as low box"],
 mismatch=None)
