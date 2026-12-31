#!/usr/bin/env python3
"""War Memorial Building (501 N. Main St., New Martinsville).
Evidence: 1929 War Memorial Building, 501 N Main St: two-story buff wire-brick Neoclassical, elevated first floor with grand steps to centre paired doors, limestone entry molding inscribed WAR MEMORIAL (lettering not modelled), paired windows with multi-light transoms each side, second-floor elongated centre window of three small sash with ribbon windows with star muntins each side, brick panels with limestone corner squares, corbelled/dentilled cornice, concrete lower level with paired doors each side of steps, slight T plan stepping back to ballroom with large Neoclassical fanlight windows, WWII plane-spotter shed on roof. Photo 1 viewed: buff brick front, centre entry/steps, ribbon windows, flat parapet, small roof shed.
MATCH: Top candidate score 55.6, Overture name exactly 'War Memorial Building', 600 m2 T-plan 29.7x23.0 m, dist 9.4 m, margin 32. Identity verified vs 501 N Main address/name; no merge.
Frame u at 171.1 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="97000787"; NAME='War Memorial Building'; GERS="9965f2ef-b644-4a98-ac25-dcbb43d15cce"
ANG=171.1; EAVE=8.8; TOTAL=10.85
WALL=[0.72, 0.6, 0.42, 1]; ROOF=[0.58, 0.56, 0.51, 1]; ACCENT=[0.14, 0.17, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-80.864512675, 39.645200599999995)
FOOTPRINTS=[
 {'gersId': '9965f2ef-b644-4a98-ac25-dcbb43d15cce', 'version': 2, 'outline': [[-80.8645414, 39.6451232], [-80.8643459, 39.6450997], [-80.864313, 39.6452615], [-80.8645065, 39.6452848], [-80.8645029, 39.6453026], [-80.8646517, 39.6453205], [-80.8646934, 39.6451151], [-80.8645466, 39.6450974], [-80.8645414, 39.6451232]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000006fc273a5543754c008f2a26593d24340a13b7771513754c0681481a092d243407d2079e7503754c017efc7ed97d243407c2b1213543754c08e4d3cb198d2434005b3f803543754c00b838d4699d24340927b1574563754c01c78b5dc99d243404a84fc22573754c0f053b02193d243408d3743bb543754c008de358d92d243406fc273a5543754c008f2a26593d24340",-80.864512675,39.645200599999995)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])  # <=2.2 m wall/opening panels: bay rhythm, no single-quad mis-sort
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect",mat="accent"):
        for t in ts: s.win(seg,t,w,h0,h1,kind,mat)
    def Pwin(seg,t,w,outline,mat="accent",off=0.10):
        s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,outline,mat,off)
    # Stage-5 fix (largest first): rigorously symmetrical front block with
    # the T step at the REAR ballroom, keeping footprint extents
    # (u -15.9..13.8, v -11.3..11.7); centre u=-1.05. Front block
    # v=-1.3..11.7 full width; ballroom stem u=-10.05..7.95, v=-11.3..-1.3.
    C=-1.05
    s.box(-15.9,13.8,-1.3,11.7,0,1.2,mat='trim')  # concrete lower level, front block (no protruding terrace)
    s.box(-10.05,7.95,-11.3,-1.3,0,1.2,mat='trim')  # concrete lower level, ballroom stem
    s.walls(-15.9,13.8,-1.3,11.7,1.2,8.8)  # symmetrical front block, front v+
    s.walls(-10.05,7.95,-11.3,-1.3,1.2,8.8)  # rear ballroom, T step at back
    s.box(-15.9,13.8,-1.3,11.7,8.8,8.95,mat='roof')  # thin light flat roof
    s.box(-10.05,7.95,-11.3,-1.3,8.8,8.95,mat='roof')
    s.walls(-15.9,13.8,-1.3,11.7,8.95,9.35,sides='NEW')  # front parapet (no wall across stem junction)
    s.walls(-10.05,7.95,-11.3,-1.3,8.95,9.35,sides='SEW')  # ballroom parapet
    # WWII plane-spotter shed: enlarged, set behind front parapet near centre
    s.walls(C-2.6,C+2.6,1.6,5.8,8.95,10.55,mat='trim')
    s.roof_gable(C-2.6,C+2.6,1.6,5.8,10.55,10.85,axis='u',over=0.18)  # low gable/shed roof
    W(((C-2.6,5.8),(C+2.6,5.8)),[0.28,0.72],1.2,9.6,10.3)  # shed sliding windows, front
    W(((C+2.6,5.8),(C+2.6,1.6)),[0.5],1.2,9.6,10.3)
    # Symmetrical front: centre paired doors, ONE paired transomed window
    # and ONE star-muntin ribbon each side, elongated centre window above.
    front=((-15.9,11.7),(13.8,11.7)); L=29.7
    def ft(u): return (u+15.9)/L
    W(front,[ft(C)],2.1,1.2,4.35,'door')  # centre paired doors, sidelights in trim surround
    s.box(C-1.7,C+1.7,11.68,11.95,4.45,5.05,mat='trim')  # limestone WAR MEMORIAL molding (lettering not modelled)
    for sgn in (-1,1):
        u=C+sgn*8.1
        W(front,[ft(u)],2.5,2.0,5.15)  # paired window with multi-light transom (mullions+rail)
        W(front,[ft(u)],4.6,6.55,7.75)  # ribbon window
        seg=((u-2.3,11.72),(u+2.3,11.72))  # star muntins: crossed diagonals over ribbon
        Pwin(seg,0.5,4.6,[(-0.5,6.55),(-0.44,6.55),(0.5,7.75),(0.44,7.75)],mat='trim',off=0.11)
        Pwin(seg,0.5,4.6,[(-0.5,7.75),(-0.44,7.75),(0.5,6.55),(0.44,6.55)],mat='trim',off=0.11)
        for du in (-1.15,0,1.15):  # ribbon vertical divisions
            Pwin(((u+du-0.05,11.72),(u+du+0.05,11.72)),0.5,0.1,[(-0.5,6.55),(0.5,6.55),(0.5,7.75),(-0.5,7.75)],mat='trim',off=0.11)
        # Large brick panel enclosing both floors, limestone corner squares
        pu0,pu1=u-3.6,u+3.6
        Pwin(((pu0,11.7),(pu1,11.7)),0.5,7.2,[(-0.5,1.65),(0.5,1.65),(0.5,8.15),(-0.5,8.15)],mat='trim',off=0.045)
        Pwin(((pu0+0.22,11.7),(pu1-0.22,11.7)),0.5,6.76,[(-0.5,1.87),(0.5,1.87),(0.5,7.93),(-0.5,7.93)],mat='wall',off=0.06)
        for qu in (pu0,pu1):
            for qh in (1.65,8.15): s.box(qu-0.26,qu+0.26,11.68,11.92,qh-0.26,qh+0.26,mat='trim')  # limestone corner squares
    # Elongated centre second-floor window: three small sash + transoms
    for du in (-0.95,0,0.95): W(front,[ft(C+du)],0.8,6.15,7.85)
    s.box(C-1.65,C+1.65,11.68,11.9,7.95,8.18,mat='trim')  # centre transom band
    # Grand steps landing on the concrete lower level, paired lower doors
    # flanking them in the same facade plane
    s.box(C-2.6,C+2.6,11.7,13.1,0,1.2,mat='trim')  # entrance terrace on lower level
    s.steps(((-15.9,13.1),(13.8,13.1)),ft(C),w=4.4,top=1.2,n=6)
    for sgn in (-1,1): W(front,[ft(C+sgn*5.6)],1.9,0.08,1.12,'door')  # paired lower-level doors
    # Side elevations: four front bays with transoms, then ballroom
    # fanlight windows on the stem sides (two large + outlined third bay)
    for seg in [((-15.9,11.7),(-15.9,-1.3)),((13.8,-1.3),(13.8,11.7))]:
        W(seg,[0.16,0.38,0.60,0.82],1.25,2.0,5.0); W(seg,[0.16,0.38,0.60,0.82],1.25,6.0,8.2)
    for seg in [((-10.05,-1.3),(-10.05,-11.3)),((7.95,-11.3),(7.95,-1.3))]:
        W(seg,[0.24,0.52],1.9,2.1,6.3,'arch')  # large ballroom fanlight windows
        W(seg,[0.80],1.25,2.6,5.4)  # third bay, single double-hung with transom
        W(seg,[0.24,0.52,0.80],1.1,0.3,1.05)  # lower-level multi-light windows
    W(((7.95,-11.3),(-10.05,-11.3)),[0.22,0.5,0.78],1.9,2.1,6.3,'arch')  # ballroom rear fanlights
    W(((7.95,-11.3),(-10.05,-11.3)),[0.5],1.6,0.05,1.15,'door')  # rear entrance
    # materials/refinement
    s.band(-15.9,13.8,-1.3,11.7,8.35,8.8,mat='trim',off=0.10)  # corbelled/dentilled cornice, front block
    s.band(-10.05,7.95,-11.3,-1.3,8.35,8.8,mat='trim',off=0.10)
    s.band(-15.9,13.8,-1.3,11.7,1.2,1.5,mat='trim',off=0.08)  # watertable
    s.band(-10.05,7.95,-11.3,-1.3,1.2,1.5,mat='trim',off=0.08)
    s.brackets(((-15.9,11.7),(13.8,11.7)),8.4,n=14)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.8 m / total 10.85 m (roof shed) from elevated first floor + two stories in Section 7/photo; Overture height 5.49 m is a low ML estimate, not used.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
