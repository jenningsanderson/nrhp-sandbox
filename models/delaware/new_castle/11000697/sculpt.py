#!/usr/bin/env python3
"""Water Witch Steam Fire Engine Company No. 5 (1814 Gilpin Ave., Wilmington).
Evidence: NPS Text Sec.7 + Photos 1-4 viewed (photos embedded in Text PDF; Photos PDF placeholder). 'two-and-one-half story, red brick structure with a slate-covered mansard roof'; 'roughly rectangular, measuring 48 by 71 feet'; two engine bays + pedestrian door, tripartite second-floor window, pediment dormer with numeral 5, bell-tower base (tower removed), one-story right-side addition ca.1901-09 with gabled wall dormer/brass finial and tripartite window, hose tower 'capped with a pyramidal slate roof', southeast wall blank.
MATCH: Top candidate chosen: exact-ish Overture name 'Water Witch Steam Fire Engine Copany', score 62.2, dist 0.8 m, area 404.1 m2. Footprint merged with non-contributing rear Credit Union block (u<-2.4) which is NOT modelled; station occupies u-2.4..20.4 (22.8 m ~ 71 ft) x v-10.1..5.1 (15.2 m ~ 48 ft).
Frame u at 40.8 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="11000697"; NAME="Water Witch Steam Fire Engine Company No. 5"; GERS="6e9581fc-92a6-4aa9-950c-89524c01ad10"
ANG=40.8; EAVE=7.6; TOTAL=11.0
WALL=[0.52, 0.25, 0.2, 1]; ROOF=[0.3, 0.32, 0.36, 1]; ACCENT=[0.14, 0.16, 0.19, 1]; TEXTURE="brick"
ANCHOR=(-75.56331668, 39.75987401)
FOOTPRINTS=[
 {'gersId': '6e9581fc-92a6-4aa9-950c-89524c01ad10', 'version': 2, 'outline': [[-75.5634333, 39.7598553], [-75.5634365, 39.7598532], [-75.5633781, 39.7598033], [-75.5633882, 39.7597975], [-75.5633573, 39.7597646], [-75.563299, 39.7598023], [-75.5633305, 39.7598336], [-75.5633158, 39.7598439], [-75.5632608, 39.7597903], [-75.5630583, 39.7599254], [-75.5631776, 39.7600244], [-75.5632648, 39.7599656], [-75.563246, 39.7599491], [-75.5632755, 39.7599316], [-75.563295, 39.7599497], [-75.5633547, 39.7599068], [-75.5633189, 39.7598728], [-75.5633359, 39.7598604], [-75.5633741, 39.7598951], [-75.5634333, 39.7598553]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000140000008d3e8b4a0fe452c09c983ff042e14340da37f7570fe452c067e1a1de42e1434016b204630ee452c04a720a3c41e14340f37c618d0ee452c0910a630b41e14340a0ddc60b0ee452c04ad466f73fe14340a6b73f170de452c079f6a63341e14340b8955e9b0de452c07333373a42e143407c94b65d0de452c055489e9042e143409ac706770ce452c0b528fdce40e14340720fae2509e452c02a334a3c45e14340bf750f1a0be452c0bd14c37a48e143403bbfcd870ce452c0e20a838d46e143409566f3380ce452c0f48f190346e14340d6c8aeb40ce452c036994c7045e1434005c078060de452c0710d220846e143401123df000ee452c0070143a044e14340ff2db76a0de452c05a8f0c8343e143406aca04b20de452c043c3071b43e1434076ba3d520ee452c001721d3e44e143408d3e8b4a0fe452c09c983ff042e14340",-75.56331668,39.75987401)
T,_th=uv_transform(ANG)
def _t(a,b,x): return (x-a)/(b-a)
def winE(s,u,v0,v1,v,w,h0,h1,k="rect"): s.win(((u,v1),(u,v0)),_t(v1,v0,v),w,h0,h1,k)
def winW(s,u,v0,v1,v,w,h0,h1,k="rect"): s.win(((u,v0),(u,v1)),_t(v0,v1,v),w,h0,h1,k)
def winN(s,v,u0,u1,u,w,h0,h1,k="rect"): s.win(((u0,v),(u1,v)),_t(u0,u1,u),w,h0,h1,k)
def winS(s,v,u0,u1,u,w,h0,h1,k="rect"): s.win(((u1,v),(u0,v)),_t(u1,u0,u),w,h0,h1,k)

def mansard(s,u0,u1,v0,v1,eave,break_h,top):
    # Steep slate mansard skirt (inset 0.9 over its rise, Photos 1-2) breaking
    # to a shallow upper slope and flat top -- not a plain hip.
    for (a0,a1,b0,b1,h0,h1) in ((u0-0.25,u1+0.25,v0-0.25,v1+0.25,eave,break_h),
                                (u0+0.9,u1-0.9,v0+0.9,v1-0.9,break_h,top)):
        i=1.15 if h0==eave else 1.7
        s.B.roof_quad("roof",(s.T(a0,b0),h0),(s.T(a1,b0),h0),(s.T(a1-i,b0+i),h1),(s.T(a0+i,b0+i),h1))
        s.B.roof_quad("roof",(s.T(a1,b1),h0),(s.T(a0,b1),h0),(s.T(a0+i,b1-i),h1),(s.T(a1-i,b1-i),h1))
        s.B.roof_quad("roof",(s.T(a1,b0),h0),(s.T(a1,b1),h0),(s.T(a1-i,b1-i),h1),(s.T(a1-i,b0+i),h1))
        s.B.roof_quad("roof",(s.T(a0,b1),h0),(s.T(a0,b0),h0),(s.T(a0+i,b0+i),h1),(s.T(a0+i,b1-i),h1))
    s.box(u0+2.6,u1-2.6,v0+2.6,v1-2.6,top-0.06,top,mat='roof')  # flat mansard top
    s.band(u0+0.9,u1-0.9,v0+0.9,v1-0.9,break_h-0.16,break_h+0.02,mat='trim',off=0.06)
def massing(s):
    s.walls(11.0,20.4,-10.1,-0.2,0,7.6); mansard(s,11.0,20.4,-10.1,-0.2,7.6,9.9,10.6)
    s.walls(-2.4,11.0,-10.1,-0.2,0,6.4); s.roof_hip(-2.4,11.0,-10.1,-0.2,6.4,7.5,inset=3.2,over=0.25)
    s.walls(1.0,20.4,-0.2,5.0,0,4.0); s.box(1.0,20.4,-0.2,5.0,4.0,4.28,mat='roof')
    s.walls(6.8,9.8,2.6,5.1,0,8.6); s.pyramid(8.3,3.85,1.7,1.45,8.6,10.6)
    s.box(18.6,20.4,-6.4,-3.6,7.6,9.3,mat='wall')  # surviving bell-tower base
def openings(s):
    winE(s,20.4,-10.1,5.0,-9.2,1.1,0,3.4,"door")
    winE(s,20.4,-10.1,5.0,-7.0,3.3,0,3.9,"door"); winE(s,20.4,-10.1,5.0,-3.4,3.3,0,3.9,"door")
    winE(s,20.4,-10.1,5.0,2.4,2.8,1.3,3.2)
    for v in (-8.6,-6.4,-4.2,-2.0): winE(s,20.4,-10.1,-0.2,v,1.05,4.9,7.1)  # four tall 2nd-floor windows, Photo 1
    winE(s,20.4,-6.4,-3.6,-5.0,1.2,7.9,9.0)
    for u in (3.5,7.0,13.0,16.5): winN(s,5.0,1.0,20.4,u,1.0,1.4,3.1)
    for u in (0.5,4.5,8.5): winN(s,-0.2,-2.4,11.0,u,1.0,4.6,6.0)
    winW(s,-2.4,-10.1,-0.2,-7.5,1.1,0,2.6,"door"); winW(s,-2.4,-10.1,-0.2,-3.5,1.6,4.4,6.0)
    for h0,h1 in ((2.2,3.6),(4.6,6.0),(6.9,8.2)): winN(s,5.1,6.8,9.8,8.3,0.65,h0,h1)
def refine(s):
    s.band(11.0,20.4,-10.1,-0.2,4.05,4.35,mat='trim',off=0.12); s.band(1.0,20.4,-0.2,5.0,3.85,4.12,mat='trim',off=0.10)
    s.band(11.0,20.4,-10.1,-0.2,7.25,7.6,mat='trim',off=0.14)
    s.dormer(20.35,2.4,"E",4.1,w=3.0,h=1.7,depth=1.1)  # addition gable wall dormer
    s.cone(19.6,2.4,0.16,6.2,6.9,mat='trim',seg=8)  # brass ball finial (approx)
    s.dormer(20.35,-5.1,"E",7.6,w=2.2,h=1.5,depth=1.0)  # pediment dormer, numeral not modelled
    s.cone(8.3,3.85,0.18,10.5,11.0,mat='trim',seg=8)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Front eave 7.6/mansard top 10.6 m, hose tower 11.0 m from Photos 1-2 proportions; Overture height 4.79 m not used.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
