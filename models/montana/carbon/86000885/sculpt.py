#!/usr/bin/env python3
"""MANUAL bespoke: Baker and Lovering Store (86000885), Main St, Joliet.
Read physical description + Photos pp.1,3 (captions 2,4; p.1 1940 streetscape
looking NE, p.3 1985 front).
Evidence: common-bond one-story brick, sandstone corner stones, rubble
stone foundation ~9in at rear tapering to front; lower facade centered
oblique recessed entrance with two doors + fixed windows in angled walls,
vertical paneling cladding, row of three rectangular fixed windows flanking
central entrance; upper level three recessed panels accentuated by four
symmetrical pilasters corbelled at base terminating below panels; parapet
stepped pediment capped with dressed stone, which also caps cornice; solid
common-bond brick south side; rear segmental-arched doorway + two large
rectangular windows filled/replaced smaller; lower facade altered 1982.
Photo p.3: wide false-front, central stepped pediment, stone-capped
cornice, corbels under cornice at pilasters, dark paneled lower facade,
recessed center entry, sign panels above flanking windows (no text modeled).
FOOTPRINT FLAG (MAJOR): Overture rectangle 11.3x7.0m. Building covers two
lots (1910 addition) and photo width/height + car scale give ~14.4m front;
modeled evidence front 14.4 wide x 8.5 deep, oriented to footprint axes
(front long SSE side, axis 27deg), centred on footprint centroid, extending
beyond footprint ends/sides. Height parapet 5.3/pediment 6.4 photo
proportion; manifest area-default 5.0 low for false front, flagged.
Local: u along front ENE (27deg), v depth NNW (117deg); front v=-4.0."""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import math, sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual'))); sys.path.insert(0, str((_REPO / 'pipeline')))
import build_nrhp_models as bm
import footprints
FOOTPRINTS=[
 {'gersId':'b4001dca-e04e-455d-9024-fdace2f53f4b','version':1,
  'outline':[[-108.970263,45.484876],[-108.970221,45.48482],[-108.970092,45.484867],[-108.970134,45.484923],[-108.970263,45.484876]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import footprint, plain_texture, P
from manual_common import Builder
ROOT = _REPO
REF, GERS = "86000885", "b4001dca-e04e-455d-9024-fdace2f53f4b"
EAVE, TOP = 5.3, 6.4
A = math.radians(27); EU = (math.cos(A), math.sin(A)); EV = (-math.sin(A), math.cos(A))
def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
YAW = math.atan2(-EU[1], EU[0])
U0,U1,V0,V1 = -7.2,7.2,-4.0,4.5

def build():
    pts, _ = footprint(GERS); B = Builder(pts); g = B.g
    def seg(u0,v0,u1,v1): return T(u0,v0), T(u1,v1)
    def box(u0,u1,v0,v1,h0,h1,mat="wall"):
        c=T((u0+u1)/2,(v0+v1)/2)
        g.box(mat,[c[0],(h0+h1)/2,-c[1]],[abs(u1-u0),h1-h0,abs(v1-v0)],yaw=YAW)
    ref = T(0,0.25)
    # main mass: rubble foundation, brick walls, flat roof behind parapet
    for a,b in [seg(U0,V0,U1,V0),seg(U1,V0,U1,V1),seg(U1,V1,U0,V1),seg(U0,V1,U0,V0)]:
        B.wall(a,b,0.42,"trim",0,0.04,ref)
        B.wall(a,b,EAVE,"wall",0.42,0,ref)
        B.strip(a,b,EAVE-0.16,EAVE+0.04,"trim",0.14,ref)   # dressed-stone cornice cap
    B.roof_slab([T(U0+0.2,V0+0.2),T(U1-0.2,V0+0.2),T(U1-0.2,V1-0.2),T(U0+0.2,V1-0.2)],EAVE-0.28)
    # sandstone corner stones (quoins) at front corners
    for u in (U0,U1):
        for i in range(6):
            box(u-0.20,u+0.20,V0-0.04,V0+0.24,0.5+i*0.78,0.88+i*0.78,"trim")
    # ---- FRONT upper: 4 pilasters, 3 recessed panels, corbelled bases
    f = seg(U0,V0,U1,V0)
    def tf(u): return (u-U0)/(U1-U0)
    pil_u = [-6.55,-2.2,2.2,6.55]
    for u in pil_u:
        B.pilaster(f[0],f[1],tf(u),0.78,3.05,EAVE-0.16,"wall",0.17,ref)
        # corbelled base: stepped blocks below panel level
        for k,(w,h0,h1) in enumerate([(1.05,2.62,2.82),(0.92,2.82,3.02),(0.82,3.02,3.22)]):
            B.rect(f[0],f[1],tf(u),w,h0,h1,"wall",0.16-k*0.02,ref)
        # corbel under cornice (photo)
        B.rect(f[0],f[1],tf(u),0.55,4.72,5.14,"wall",0.20,ref)
        B.rect(f[0],f[1],tf(u),0.38,4.48,4.72,"wall",0.16,ref)
    for u in (-4.38,0.0,4.38):                            # recessed panels
        B.rect(f[0],f[1],tf(u),3.30,3.46,4.94,"trim",0.045,ref)
        B.rect(f[0],f[1],tf(u),3.14,3.54,4.86,"wall",0.065,ref)
    B.strip(f[0],f[1],3.22,3.42,"trim",0.10,ref)          # panel sill band
    # central stepped pediment, stone capped
    for (w,h0,h1) in [(4.4,EAVE,5.80),(3.1,5.80,6.14),(1.8,6.14,TOP)]:
        box(-w/2,w/2,V0-0.18,V0+0.42,h0,h1,"wall")
        box(-w/2-0.1,w/2+0.1,V0-0.26,V0+0.5,h1-0.1,h1+0.02,"trim")
    B.rect(f[0],f[1],0.5,0.95,5.86,6.30,"wall",0.30,ref)  # pediment panel
    # parapet returns stepping down sides
    for sgn in (-1,1):
        a,b = seg(sgn*7.2,V0,sgn*7.2,V0+2.6)
        B.strip(a,b,EAVE,EAVE+0.34,"wall",0.04,ref)
        B.strip(a,b,EAVE+0.28,EAVE+0.42,"trim",0.10,ref)
    # ---- FRONT lower: vertical paneling, flanking windows, oblique recess entry
    B.strip(f[0],f[1],0.15,3.22,"accent",0.06,ref)        # dark vertical paneling
    for i in range(48):                                    # panel ribs (below window line)
        u=U0+0.2+i*0.295
        if abs(u)<1.75: continue
        B.rect(f[0],f[1],tf(u),0.05,0.15,0.98,"wall",0.085,ref)
    for sgn in (-1,1):
        # sign panel above windows (blank, no lettering)
        B.rect(f[0],f[1],tf(sgn*4.45),4.1,2.56,3.02,"trim",0.13,ref)
        for k in range(3):                                 # three fixed windows each flank
            u = sgn*(2.75+k*1.55)
            B.rect(f[0],f[1],tf(u),1.44,0.96,2.42,"trim",0.068,ref)
            B.window(f[0],f[1],tf(u),1.28,1.02,2.36,mat="trim",ref=ref,mullions=1)
        B.rect(f[0],f[1],tf(sgn*4.45),4.5,0.72,0.98,"wall",0.09,ref)  # panelled bulkhead band
    # oblique recessed entrance: angled walls with fixed windows, double doors inset
    for sgn in (-1,1):
        a,b = seg(sgn*1.72,V0,sgn*0.95,V0+1.25)
        B.wall(a,b,3.22,"accent",0.1,0.0,T(0,-8))
        B.window(a,b,0.5,0.72,1.05,2.5,ref=T(0,-8))
    back = seg(-0.95,V0+1.25,0.95,V0+1.25)
    B.wall(back[0],back[1],3.22,"accent",0.1,0.0,T(0,-8))
    B.door(back[0],back[1],0.5,w=1.55,h0=0.18,h1=2.62,ref=T(0,-8),transom_h=0.4)
    box(-1.75,1.75,V0-0.05,V0+1.3,3.14,3.34,"trim")       # recess head beam
    box(-1.6,1.6,V0-0.45,V0+0.1,0,0.16,"trim")            # entry step
    # ---- SIDES: solid brick south/west end; east end plain w/ small window
    a,b = seg(U0,V1,U0,V0)
    B.strip(a,b,0.42,0.62,"trim",0.08,ref)
    a,b = seg(U1,V0,U1,V1)
    B.window(a,b,0.55,0.95,1.6,3.1,ref=ref)
    B.strip(a,b,0.42,0.62,"trim",0.08,ref)
    # ---- REAR: segmental arched doorway + 2 large windows w/ smaller inserts
    r = seg(U1,V1,U0,V1)
    def tr(u): return (U1-u)/(U1-U0)
    B.arch(r[0],r[1],tr(-3.6),1.15,0.25,3.0,mat="accent",ref=ref)
    for u in (0.6,4.4):
        B.rect(r[0],r[1],tr(u),1.9,1.05,3.35,"trim",0.05,ref)     # filled large opening
        B.window(r[0],r[1],tr(u),0.95,1.55,2.95,ref=ref)          # smaller replacement
    # chimney
    box(4.6,5.25,3.3,3.95,4.9,5.95,"wall"); box(4.5,5.35,3.2,4.05,5.84,5.98,"trim")
    return B

def main():
    B=build(); bm.facade_texture=plain_texture("brick"); bm.OUT=ROOT/"public/models/montana"
    model={"slug":REF,"name":"Baker and Lovering Store","nrhpRef":REF,"buildingId":GERS,
      "photoTitle":"","photoCredit":"NRHP nomination Photos PDF","photoPage":"","photoPdfPage":3,
      "wallColor":[0.56,0.39,0.31,1],"roofColor":[0.34,0.32,0.30,1],"accentColor":[0.34,0.27,0.22,1],
      "eaveHeightM":EAVE,"totalHeightM":TOP,
      "heightNote":"Manual bespoke description+Photos pp.1,3 viewed. 1-story brick false front, 4 corbelled pilasters/3 recessed panels, stepped stone-capped pediment, dark vertical-panel lower facade, oblique recessed double-door entry, 3 windows each flank. Parapet5.3/pediment6.4 photo proportion (manifest5.0 low). FOOTPRINT MAJOR: Overture 11.3x7.0 vs evidence two-lot front 14.4x8.5 oriented to footprint axes. No generator/photo textures/sign text."}
    print(bm.write_gltf(model,B.g,b""))
if __name__=="__main__": main()
