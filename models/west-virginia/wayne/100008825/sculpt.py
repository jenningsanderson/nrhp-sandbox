#!/usr/bin/env python3
"""Dunlow Norfolk & Western Railway Depot (63 Old Railroad Rd., Dunlow).
Evidence: 1891/92 one-story frame combination depot, board-and-batten siding, documented 49 ft long x 24 ft wide, originally sandstone piers (foundation replaced brick/concrete block), plain gable standing-seam metal roof with wide eaves, exposed scalloped rafter tails, single cross gable on west (road) side with decorative/sawn gable framing and bayed office window beneath, DUNLOW painted on each end gable (lettering not modelled), 6/6 double-hung wood sash with architrave trim, gable-end paneled door with two-light transom, interior ridge chimney with corbelled cap; two waiting rooms north end, office/ticket centre, freight room southern half with large doors east/west/south; platforms removed/cut back. NPS Text/Photos PDFs are 1965-byte not-digitized placeholders; description from WV SHPO inventory form + nomination summary via search results, labelled secondary.
MATCH: Top candidate score 90.0, point-in-footprint, 164.6 m2, margin 75 over next; isolated N-S rectangle at 63 Old Railroad Rd. Accepted with flag: footprint 16.6x9.9 m exceeds documented 14.9x7.3 m building (likely platform/ML overreach), STAGE-5 FIX: walls re-rooted to documented 49x24 ft (14.94x7.32 m) centred in footprint; surplus footprint flagged platform/ML overreach (footprintProblem too-big), not wall line.
Frame u at 90 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Gaps/inference labelled in README."""
import math, sys
from pathlib import Path
REF="100008825"; NAME='Dunlow Norfolk & Western Railway Depot'; GERS="3937820c-c44c-46b2-9596-8e8744c64113"
ANG=90; EAVE=3.6; TOTAL=5.4
WALL=[0.82, 0.78, 0.68, 1]; ROOF=[0.3, 0.32, 0.33, 1]; ACCENT=[0.18, 0.22, 0.24, 1]; TEXTURE="board-and-batten"  # plain base texture; battens are geometry (stage-5)
ANCHOR=(-82.43155546, 38.022835580000006)
FOOTPRINTS=[
 {'gersId': '3937820c-c44c-46b2-9596-8e8744c64113', 'version': 4, 'outline': [[-82.4315094, 38.0228951], [-82.431622, 38.0228963], [-82.4316246, 38.0227463], [-82.4315119, 38.0227451], [-82.4315094, 38.0228951]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000a93a9ad99d9b54c08cde043aee024340fc8ee1b19f9b54c086d91544ee0243408b49c9bc9f9b54c0714dcb59e90243406e9516e49d9b54c07752ba4fe9024340a93a9ad99d9b54c08cde043aee024340",-82.43155546,38.022835580000006)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,1.1])  # finer panels: painter-sort vs proud opening slabs  # <=2.2 m wall/opening panels: bay rhythm, no single-quad mis-sort
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    # STAGE-5 re-root: documented 49x24 ft = 14.94x7.32 m, centred on footprint
    # centre (u=-1.65, v=1.05); footprint 16.7x9.9 m surplus = platform/ML overreach.
    U0,U1,V0,V1=-9.12,5.82,-2.61,4.71
    # massing: linear combination depot (u north, v west to Old Railroad Rd)
    s.walls(U0,U1,V0,V1,0.35,3.6)
    s.band(U0,U1,V0,V1,0,0.4,mat='trim',off=0.06)  # brick/concrete-block foundation
    s.roof_gable(U0,U1,V0,V1,3.6,5.4,axis='u',over=0.55)  # plain gable metal roof, wide eaves, lower pitch on true span
    s.walls(-3.3,0.0,4.2,5.75,0.35,3.6)  # west bayed office projection
    s.roof_gable(-3.3,0.0,4.0,5.75,3.6,4.85,axis='v',over=0.4)  # west cross gable
    # openings as proud slabs (frame/accent/mullions), not centroid-fan polys:
    # kills the X-triangulation read on door/window panels (stage-5 fix)
    def open_v(uc,vf,d,w,h0,h1,door=False):
        # border-strip frame (no full slab behind accent) + accent in vertical
        # panels: keeps painter-sort centroids from covering half the opening
        def bx(u0,u1,dep,hh0,hh1,mat):
            s.box(u0,u1,min(vf,vf+d*dep),max(vf,vf+d*dep),hh0,hh1,mat=mat)
        bx(uc-w/2-0.09,uc-w/2,0.16,h0-0.06,h1+0.06,'trim'); bx(uc+w/2,uc+w/2+0.09,0.16,h0-0.06,h1+0.06,'trim')
        bx(uc-w/2-0.09,uc+w/2+0.09,0.16,h1,h1+0.09,'trim'); bx(uc-w/2-0.09,uc+w/2+0.09,0.16,h0-0.09,h0,'trim')
        n=2 if door else 3
        for i in range(n): bx(uc-w/2+w*i/n,uc-w/2+w*(i+1)/n,0.22,h0,h1,'accent')
        if door:
            bx(uc-0.04,uc+0.04,0.34,h0,h1,'trim')
            for hh in (h0+0.45,(h0+h1)/2,h1-0.45): bx(uc-w/2,uc+w/2,0.32,hh-0.05,hh+0.05,'trim')
        else:  # 6/6 sash: centre muntin + meeting rail
            bx(uc-0.035,uc+0.035,0.34,h0,h1,'trim')
            bx(uc-w/2,uc+w/2,0.34,(h0+h1)/2-0.035,(h0+h1)/2+0.035,'trim')
    def open_u(vc,uf,d,w,h0,h1,door=False):
        def bx(v0,v1,dep,hh0,hh1,mat):
            s.box(min(uf,uf+d*dep),max(uf,uf+d*dep),v0,v1,hh0,hh1,mat=mat)
        bx(vc-w/2-0.09,vc-w/2,0.16,h0-0.06,h1+0.06,'trim'); bx(vc+w/2,vc+w/2+0.09,0.16,h0-0.06,h1+0.06,'trim')
        bx(vc-w/2-0.09,vc+w/2+0.09,0.16,h1,h1+0.09,'trim'); bx(vc-w/2-0.09,vc+w/2+0.09,0.16,h0-0.09,h0,'trim')
        n=2 if door else 3
        for i in range(n): bx(vc-w/2+w*i/n,vc-w/2+w*(i+1)/n,0.22,h0,h1,'accent')
        if door:
            bx(vc-0.04,vc+0.04,0.34,h0,h1,'trim')
            for hh in (h0+0.45,(h0+h1)/2,h1-0.45): bx(vc-w/2,vc+w/2,0.32,hh-0.05,hh+0.05,'trim')
        else:
            bx(vc-0.035,vc+0.035,0.34,h0,h1,'trim')
            bx(vc-w/2,vc+w/2,0.34,(h0+h1)/2-0.035,(h0+h1)/2+0.035,'trim')
    # west (road) side: freight door south half, bayed office centre, waiting-room sash north
    open_v(-6.9,V1,1,2.0,0.35,3.1,door=True)
    for uc in (-4.7,1.7,4.3): open_v(uc,V1,1,1.0,1.1,2.9)
    for uc in (-2.75,-1.65,-0.55): open_v(uc,5.75,1,0.8,1.1,2.9)  # bayed office window
    # east side: freight door opposite, sash rhythm
    open_v(-6.9,V0,-1,2.0,0.35,3.1,door=True)
    for uc in (-4.2,-1.4,1.4,4.2): open_v(uc,V0,-1,1.0,1.1,2.9)
    open_u(1.05,U0,-1,2.0,0.35,3.2,door=True)  # south freight door
    open_u(-0.4,U1,1,1.1,0.35,2.75,door=True)  # north gable-end door (two-light transom in slab rails)
    open_u(2.6,U1,1,1.0,1.1,2.9)
    # invented end-gable vent windows removed (stage-5; no evidence) - DUNLOW lettering stays unmodelled
    # materials/refinement
    s.chimney(2.2,1.05,4.6,5.95,w=0.75)  # interior ridge chimney, corbelled cap
    s.band(U0,U1,V0,V1,3.35,3.6,mat='trim',off=0.08)  # eaves trim
    s.brackets(((U0,V1+0.35),(U1,V1+0.35)),3.6,n=16)  # exposed scalloped rafter tails approx.
    s.brackets(((U0,V0-0.35),(U1,V0-0.35)),3.6,n=16)
    s.brackets(((-3.3,6.0),(0.0,6.0)),3.6,n=5)
    # board-and-batten relief at 0.45 m spacing, all walls (behind proud opening slabs)
    u=U0+0.22
    while u<U1:
        s.box(u-0.045,u+0.045,V1,V1+0.09,0.35,3.6,mat='trim')
        s.box(u-0.045,u+0.045,V0-0.09,V0,0.35,3.6,mat='trim')
        u+=0.45
    v=V0+0.22
    while v<V1:
        s.box(U1,U1+0.09,v-0.045,v+0.045,0.35,3.6,mat='trim')
        s.box(U0-0.09,U0,v-0.045,v+0.045,0.35,3.6,mat='trim')
        v+=0.45
    for uc in (-3.05,-2.6,-2.15,-1.15,-0.7,-0.25):  # battens on bay front, clear of sash
        s.box(uc-0.045,uc+0.045,5.75,5.84,0.35,3.6,mat='trim')
    # standing seams on metal roof: raised strips eave->ridge every 0.45 m
    vm=(V0+V1)/2; u=U0-0.35
    while u<U1+0.4:
        s.B.roof_quad('trim',(s.T(u-0.025,V1+0.55),3.63),(s.T(u+0.025,V1+0.55),3.63),(s.T(u+0.025,vm),5.43),(s.T(u-0.025,vm),5.43))
        s.B.roof_quad('trim',(s.T(u+0.025,V0-0.55),3.63),(s.T(u-0.025,V0-0.55),3.63),(s.T(u-0.025,vm),5.43),(s.T(u+0.025,vm),5.43))
        u+=0.45
    v=4.25
    while v<6.0:  # cross-gable seams
        s.B.roof_quad('trim',(s.T(-3.7,v-0.025),3.63),(s.T(-3.7,v+0.025),3.63),(s.T(-1.65,v+0.025),4.88),(s.T(-1.65,v-0.025),4.88))
        s.B.roof_quad('trim',(s.T(0.4,v+0.025),3.63),(s.T(0.4,v-0.025),3.63),(s.T(-1.65,v-0.025),4.88),(s.T(-1.65,v+0.025),4.88))
        v+=0.45
    # sawn cross-gable framing: king post + diagonal struts on the gable face (v=5.75)
    seg=((-3.3,5.75),(0.0,5.75)); a,b=s.T(*seg[0]),s.T(*seg[1])
    for outline in [[(-0.045,3.6),(0.045,3.6),(0.045,4.8),(-0.045,4.8)],
                    [(-0.04,4.78),(0.05,4.78),(-0.62,3.6),(-0.71,3.6)],
                    [(0.04,4.78),(-0.05,4.78),(0.62,3.6),(0.71,3.6)],
                    [(-0.71,3.62),(0.71,3.62),(0.71,3.74),(-0.71,3.74)]]:
        s.B.poly(a,b,0.5,2.2,outline,'trim',0.10)  # width 2.2 = panel limit; outline u scaled 3.3/2.2
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.6 m / total 5.4 m (ridge on documented 14.94x7.32 m plan; chimney 5.95) from one-story depot form; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
