#!/usr/bin/env python3
"""Mountaineer Hotel (31 E. 2nd Ave., Williamson).
Evidence: 1925 five-story Classical Revival square hotel, steel frame/concrete floors and flat concrete roof, yellow glazed brick, two-part commercial block: street level wide storefront bay openings and mezzanine each with stringcourse/dentil-effect angled brick, main and side entries with large marquee, mezzanine 1/1 sash with false stilted-arch/keystone/diamond brickwork and false windows, top three floors 1/1 sash with brick sills/lintels, corbelled roof cornice with diamond-pattern row, roof stepped down for possible sixth story. Photo 1 viewed: corner view, both street facades near-equal length, 9-bay upper rhythm, arched mezzanine, storefront ground floor, marquee at main entrance.
MATCH: FLAGGED PARTIAL: chosen footprint 470.1 m2 (30.7x15.3 m), score 39.3, dist 0.7 m, is only about half the documented square hotel plan (adjacent Overture tiles continue the block SW); model is footprint-rooted slab with correct SE/NE street facades, NW face is the partition cut, not the true rear. Anchor unverified; footprint split/merge correction needed.
Frame u at 28.5 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Status held pending independent judge."""
import math, sys
from pathlib import Path
REF="97000265"; NAME='Mountaineer Hotel'; GERS="b0bdaf20-e25e-4ca7-aeef-2e155dff885b"
ANG=28.5; EAVE=16.4; TOTAL=16.7
WALL=[0.78, 0.65, 0.4, 1]; ROOF=[0.62, 0.60, 0.55, 1]; ACCENT=[0.15, 0.19, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-82.27810672, 37.67360412000001)
FOOTPRINTS=[
 {'gersId': 'b0bdaf20-e25e-4ca7-aeef-2e155dff885b', 'version': 2, 'outline': [[-82.2778984, 37.6736], [-82.277982, 37.673721], [-82.2781617, 37.6736432], [-82.2782876, 37.6735887], [-82.2782039, 37.6734677], [-82.2778984, 37.6736]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000600000016e75e16c99154c0f54a598638d642401bb80375ca9154c070d05e7d3cd64240fc1fbb66cd9154c01e96bcf039d642407838cb76cf9154c043ba8e2738d64240a807bb17ce9154c0c834893034d6424016e75e16c99154c0f54a598638d64240",-82.27810672,37.67360412000001)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])  # <=2.2 m panels: bay rhythm, no single-quad mis-sort
def _W(s):
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    return W

def massing(s):
    s.box(-15.0,16.1,-9.36,6.31,0,0.45,mat='trim')  # plinth
    s.walls(-14.8,15.9,-9.16,6.11,0.45,16.4)  # five-story yellow-brick block (partial footprint, see README)
    s.box(-14.35,15.45,-8.71,5.66,16.05,16.32,mat='roof')  # light concrete roof stepped down inside cornice
    s.box(-13.6,14.7,-7.96,4.91,16.32,16.5,mat='roof')  # stepped-down upper slab
    s.box(7.9,14.1,-11.6,-9.05,3.55,4.12,mat='accent')  # large main-entrance marquee, East Second Ave
    s.box(7.9,14.1,-11.68,-11.52,3.62,4.05,mat='trim')  # marquee fascia (name lettering not modelled)
    for u in (8.4,10.2,12.0,13.7): s.column(u,-11.35,0,3.55,r=0.09,mat='accent')
    s.box(15.85,17.6,-2.6,2.0,3.55,4.08,mat='accent')  # side-entry marquee, Court St
    s.box(17.52,17.68,-2.6,2.0,3.62,4.0,mat='trim')
    for v in (-2.2,1.6): s.column(17.35,v,0,3.55,r=0.09,mat='accent')


def openings(s):
    W=_W(s)
    SE=((-14.8,-9.16),(15.9,-9.16)); NE=((15.9,-9.16),(15.9,6.11))
    # NW/SW faces are the partial-footprint partition cut: left blank, not a
    # documented rear elevation (stage-5 honesty fix).
    bays9=[(i+0.5)/9 for i in range(9)]; bays5=[(i+0.5)/5 for i in range(5)]
    W(SE,bays9,2.6,0.35,3.55)  # wide storefront bay openings
    W(SE,[0.84],2.5,0.2,3.6,'door')  # main entrance under marquee
    W(SE,bays9,1.2,4.85,7.0,'arch')  # mezzanine sash, false stilted arches
    for i in range(1,9): s.win(SE,i/9,0.9,4.85,7.0,'arch',mat='wall')  # false mezzanine windows (brick-filled)
    for h0 in (7.9,10.9,13.9): W(SE,bays9,1.1,h0,h0+2.0)  # top three floors 1/1 sash
    W(NE,bays5,2.3,0.35,3.55); W(NE,[0.5],2.2,0.2,3.6,'door')
    W(NE,bays5,1.2,4.85,7.0,'arch')
    for i in range(1,5): s.win(NE,i/5,0.9,4.85,7.0,'arch',mat='wall')  # false windows, NE
    for h0 in (7.9,10.9,13.9): W(NE,bays5,1.1,h0,h0+2.0)


def materials(s):
    s.band(-14.8,15.9,-9.16,6.11,4.05,4.4,mat='trim',off=0.16)  # street-level stringcourse
    s.band(-14.8,15.9,-9.16,6.11,7.22,7.57,mat='trim',off=0.16)  # mezzanine stringcourse
    s.band(-14.8,15.9,-9.16,6.11,15.92,16.45,mat='trim',off=0.2)  # corbelled roof cornice
    for h in (3.78,6.95):  # dentil-effect angled-brick rows, SE + NE street facades
        u=-14.4
        while u<15.7: s.box(u,u+0.26,-9.34,-9.14,h,h+0.27,mat='trim'); u+=0.55
        v=-8.8
        while v<5.9: s.box(15.88,16.08,v,v+0.26,h,h+0.27,mat='trim'); v+=0.55
    for i in range(9):  # keystone + diamond above SE mezzanine arches; diamond row below cornice
        u=-13.1+i*3.41
        s.box(u-0.14,u+0.14,-9.36,-9.14,7.02,7.34,mat='trim')
        s.box(u-0.3,u+0.3,-9.36,-9.14,15.32,15.82,mat='trim')
    for i in range(5):
        v=-7.63+i*3.05
        s.box(15.88,16.1,v-0.14,v+0.14,7.02,7.34,mat='trim')
        s.box(15.88,16.1,v-0.3,v+0.3,15.32,15.82,mat='trim')
    for h0 in (7.9,10.9,13.9):  # brick sills/lintels, upper floors SE + NE
        for i in range(9):
            u=-13.1+i*3.41; s.box(u-0.68,u+0.68,-9.32,-9.14,h0-0.16,h0,mat='trim'); s.box(u-0.68,u+0.68,-9.32,-9.14,h0+2.0,h0+2.16,mat='trim')
        for i in range(5):
            v=-7.63+i*3.05; s.box(15.88,16.06,v-0.68,v+0.68,h0-0.16,h0,mat='trim'); s.box(15.88,16.06,v-0.68,v+0.68,h0+2.0,h0+2.16,mat='trim')
    s.brackets(((-14.8,-9.16),(15.9,-9.16)),15.92,n=22)
    s.brackets(((15.9,-9.16),(15.9,6.11)),15.92,n=11)
    s.steps(((-14.8,-9.16),(15.9,-9.16)),0.84,w=3.0,top=0.35,n=2)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    massing(s); openings(s); materials(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 16.4 m / total 16.7 m from five stories (tall ground+mezzanine, three upper) + cornice, photo proportion; Overture height 7.01 m is not the building height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
