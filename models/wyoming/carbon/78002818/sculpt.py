#!/usr/bin/env python3
"""Virginian Hotel, U.S. 30, Medicine Bow (78002818).
Evidence read/seen: NPS nomination Section 7 + Photos fetched to shared
Wyoming NPS cache 2026-12-30. 3-1/2 story rectangular Renaissance Revival hotel facing south, beige textured concrete blocks made on site, symmetrical fenestration, rectangular openings aligned vertically/horizontally, wide projecting cornices, dentils, smooth quoins/sills/lintels, two shallow hipped tile (metal) roofs - one over third story, one over stepped-back attic fourth level, one block chimney north lower roof, ground fixed plate glass with transoms, upper double-hung 1/1, central double-door entrance, fire escapes east/west. East 1-story Elkhorn Bar joined 1934 and north extensions are additions, not main block. Photos: south main facade looking north, main facade looking west; interiors not modelled.
Match: named candidate The Virginian Hotel 13.9m from NRHP point, 666.9 m2, 31.7x20.8 m rectangle rotated approx 15 deg; point-in candidate a7b7c820 east is the joined Elkhorn/annex side and is rejected for the main block; north/east additions are separate footprints, not modelled. footprintProblem: none.
Local frame u at 14.9 deg from east, v 90 deg CCW; origin =
footprint ring vertex-mean, never NRHP point. No arguments; writes
candidate.gltf (= rounds/stage-5.gltf, byte-identical copy); judged
rounds/stage-1..3.gltf retained untouched (build(1..3) unchanged).
Stage 5 (judge fix, pending re-judge): deep projecting cornices with
shadow gap + dentil rows all faces, fire escapes rebuilt with stairs/
rails both levels/brackets, side/rear ground openings, alternating
quoin blocks, smooth sills/lintels, lighter beige ashlar, tile-toned
hips, attic stepped back further / toned down.
No generic generator, no photo textures, no Mapillary.
HELD pending re-judge, publishable false."""
FOOTPRINTS=[{'gersId': '85cfe185-d616-4280-b07b-a21b24015db4', 'version': 1, 'outline': [[-106.2005612, 41.8960312], [-106.2009314, 41.8959564], [-106.2008724, 41.8957737], [-106.2004995, 41.8958485], [-106.2005612, 41.8960312]]}]
import sys
from pathlib import Path
REF="78002818"; NAME="Virginian Hotel"
GERS="85cfe185-d616-4280-b07b-a21b24015db4"
ANG=14.9; EAVE=11.0; TOTAL=15.0
WALL=[0.73, 0.65, 0.53, 1]; ROOF=[0.46, 0.33, 0.27, 1]; ACCENT=[0.2, 0.17, 0.14, 1]
TEXTURE="ashlar"
ANCHOR=(-106.2007161, 41.8959025)
WKB="010300000001000000050000002db6a4fed58c5ac00b197e26b1f2444054ef5f0fdc8c5ac02a5206b3aef24440d12ae917db8c5ac0f70e6db6a8f2444052d7dafbd48c5ac0d8d5e429abf244402db6a4fed58c5ac00b197e26b1f24440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
def build(stage=5):
    if stage>=5: return build5()
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(0, 0)

    # Stage 1: rectangular 3-story block, stepped-back attic, two shallow hips
    s.prism([(-16,-10.4),(16,-10.4),(16,10.0),(-16,10.0)],0,EAVE,mat="wall")
    s.roof_hip(-16,16,-10.4,10.0,EAVE,12.3,6.0,over=0.7)
    s.prism([(-12.5,-7.2),(12.5,-7.2),(12.5,7.2),(-12.5,7.2)],11.2,13.8,mat="wall")
    s.roof_hip(-12.5,12.5,-7.2,7.2,13.8,15.0,5.0,over=0.6)
    s.chimney(4.0,6.0,11.5,13.6,w=0.9,mat="wall")
    if stage<2: return s
    # Stage 2: south front bays, ground plate glass, central doors; sides/rear/attic
    for u in range(-14,15,4):
        if u!=0: s.win(((u+0.85,-10.4),(u-0.85,-10.4)),0.5,1.6,0.7,3.4,"rect")
        s.win(((u+0.55,-10.4),(u-0.55,-10.4)),0.5,1.05,4.6,7.0,"rect")
        s.win(((u+0.55,-10.4),(u-0.55,-10.4)),0.5,1.05,8.0,10.3,"rect")
    s.win(((1.0,-10.4),(-1.0,-10.4)),0.5,1.9,0.2,3.5,"door")
    s.steps(((1.6,-10.7),(-1.6,-10.7)),0.5,w=2.8,top=0.35,n=2)
    for v in (-7,-3.5,0,3.5,7):
        s.win(((-16,v+0.55),(-16,v-0.55)),0.5,1.05,4.6,7.0,"rect")
        s.win(((-16,v+0.55),(-16,v-0.55)),0.5,1.05,8.0,10.3,"rect")
        s.win(((16,v-0.55),(16,v+0.55)),0.5,1.05,4.6,7.0,"rect")
        s.win(((16,v-0.55),(16,v+0.55)),0.5,1.05,8.0,10.3,"rect")
    for u in range(-14,15,4):
        s.win(((u-0.55,10.0),(u+0.55,10.0)),0.5,1.05,4.6,7.0,"rect")
        s.win(((u-0.55,10.0),(u+0.55,10.0)),0.5,1.05,8.0,10.3,"rect")
    for u in range(-10,11,4):
        s.win(((u+0.5,-7.2),(u-0.5,-7.2)),0.5,0.95,11.9,13.4,"rect")
        s.win(((u-0.5,7.2),(u+0.5,7.2)),0.5,0.95,11.9,13.4,"rect")
    for u,sgn in ((-16.5,-1),(16.5,1)):
        for h in (4.4,7.8): s.box(u-0.7,u+0.7,-2.5,2.5,h,h+0.14,"accent")
        s.rail(((u+sgn*0.7,-2.5),(u+sgn*0.7,2.5)),7.8,8.8,n=9)
    if stage<3: return s
    # Stage 3: wide cornices, dentil/belt bands, quoins, sills
    s.band(-16,16,-10.4,10.0,10.55,11.05,mat="trim",off=0.42)
    s.band(-12.5,12.5,-7.2,7.2,13.35,13.85,mat="trim",off=0.38)
    s.band(-16,16,-10.4,10.0,3.85,4.15,mat="trim",off=0.14)
    s.band(-16,16,-10.4,10.0,7.35,7.6,mat="trim",off=0.12)
    for u in (-16,16):
        for v in (-10.4,10.0): s.box(u-0.45,u+0.45,v-0.45,v+0.45,0,EAVE,"trim")
    s.brackets(((15,-10.65),(-15,-10.65)),10.55,n=24)
    return s

def build5():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    # Main block as judged; attic stepped back further and lowered (toned down)
    s.prism([(-16,-10.4),(16,-10.4),(16,10.0),(-16,10.0)],0,EAVE,mat="wall")
    s.roof_hip(-16,16,-10.4,10.0,EAVE,12.25,6.0,over=0.75)
    s.prism([(-11.2,-6.1),(11.2,-6.1),(11.2,6.1),(-11.2,6.1)],11.15,13.35,mat="wall")
    s.roof_hip(-11.2,11.2,-6.1,6.1,13.35,14.45,4.6,over=0.65)
    s.box(-6.6,6.6,-0.16,0.16,14.4,14.56,"roof")  # tile ridge cap
    s.chimney(4.0,5.2,11.4,13.4,w=0.9,mat="wall")
    def sill_lintel_s(u,h0,h1,w=1.05):
        s.box(u-w/2-0.18,u+w/2+0.18,-10.62,-10.38,h0-0.2,h0-0.04,"trim")
        s.box(u-w/2-0.18,u+w/2+0.18,-10.62,-10.38,h1+0.04,h1+0.24,"trim")
    # South front: plate glass + transom ticks, upper 1/1, central double door
    for u in range(-14,15,4):
        if u!=0:
            s.win(((u+0.85,-10.4),(u-0.85,-10.4)),0.5,1.6,0.7,3.4,"rect")
            s.box(u-0.85,u+0.85,-10.58,-10.4,3.42,3.72,"accent")  # transom
            sill_lintel_s(u,0.7,3.72,w=1.6)
        for h0,h1 in ((4.6,7.0),(8.0,10.3)):
            s.win(((u+0.55,-10.4),(u-0.55,-10.4)),0.5,1.05,h0,h1,"rect")
            sill_lintel_s(u,h0,h1)
    s.win(((1.0,-10.4),(-1.0,-10.4)),0.5,1.9,0.2,3.5,"door")
    s.steps(((1.6,-10.7),(-1.6,-10.7)),0.5,w=2.8,top=0.35,n=2)
    # Sides + rear, INCLUDING ground floor (judge fix)
    for v in (-7,-3.5,0,3.5,7):
        for h0,h1 in ((0.85,3.25),(4.6,7.0),(8.0,10.3)):
            s.win(((-16,v+0.55),(-16,v-0.55)),0.5,1.05,h0,h1,"rect")
            s.win(((16,v-0.55),(16,v+0.55)),0.5,1.05,h0,h1,"rect")
            s.box(-16.22,-15.98,v-0.72,v+0.72,h0-0.2,h0-0.04,"trim")
            s.box(15.98,16.22,v-0.72,v+0.72,h0-0.2,h0-0.04,"trim")
    for u in range(-14,15,4):
        for h0,h1 in ((0.85,3.25),(4.6,7.0),(8.0,10.3)):
            if not (u==2 and h0<1):
                s.win(((u-0.55,10.0),(u+0.55,10.0)),0.5,1.05,h0,h1,"rect")
    s.win(((1.55,10.0),(2.45,10.0)),0.5,0.9,0.2,3.1,"door")  # rear service door
    for u in range(-9,10,3):  # smaller attic windows
        s.win(((u+0.45,-6.1),(u-0.45,-6.1)),0.5,0.85,11.75,13.05,"rect")
        s.win(((u-0.45,6.1),(u+0.45,6.1)),0.5,0.85,11.75,13.05,"rect")
    # Fire escapes E/W: platforms, rails BOTH levels, stair flight, brackets
    for sgn in (-1,1):
        x0,x1=(16,17.45) if sgn>0 else (-17.45,-16)
        xo=17.35*sgn
        for h in (4.35,7.75):
            s.box(x0,x1,-2.7,2.7,h,h+0.16,"accent")
            s.rail(((xo,-2.7),(xo,2.7)),h+0.16,h+1.1,n=10)
            s.rail(((x0,-2.7),(x1,-2.7)),h+0.16,h+1.1,n=3)
            s.rail(((x0,2.7),(x1,2.7)),h+0.16,h+1.1,n=3)
            for v in (-2.2,0,2.2):  # stepped support brackets under platform
                for k in range(3):
                    bx=x0+sgn*k*0.42 if sgn>0 else x1+sgn*k*0.42
                    s.box(min(bx,bx+sgn*0.42),max(bx,bx+sgn*0.42),v-0.09,v+0.09,
                          h-0.85+k*0.28,h-0.62+k*0.28,"accent")
        for i in range(11):  # stair lower->upper, descending southward
            v=2.35-i*0.44; h=7.75-i*0.31
            s.box(x0+0.12,x1-0.12,v-0.24,v+0.24,h-0.1,h,"accent")
            s.box(xo-0.05,xo+0.05,v-0.05,v+0.05,h,h+0.95,"accent")  # stair rail posts
        for i in range(8):  # drop stair upper platform toward ground (south)
            v=-2.9-i*0.44; h=4.35-i*0.5
            if h>0.45: s.box(x0+0.12,x1-0.12,v-0.24,v+0.24,h-0.1,h,"accent")
    # Deep projecting cornices + shadow gap + dentils on ALL faces
    s.band(-16,16,-10.4,10.0,10.28,10.48,mat="accent",off=0.52)  # shadow gap
    s.band(-16,16,-10.4,10.0,10.48,10.98,mat="trim",off=0.88)
    s.band(-11.2,11.2,-6.1,6.1,13.02,13.18,mat="accent",off=0.45)
    s.band(-11.2,11.2,-6.1,6.1,13.18,13.6,mat="trim",off=0.78)
    s.brackets(((15.4,-11.28),(-15.4,-11.28)),10.48,n=42)
    s.brackets(((-15.4,10.88),(15.4,10.88)),10.48,n=42)
    s.brackets(((16.88,-9.8),(16.88,9.4)),10.48,n=26)
    s.brackets(((-16.88,9.4),(-16.88,-9.8)),10.48,n=26)
    s.brackets(((10.8,-6.62),(-10.8,-6.62)),13.18,n=30)
    s.brackets(((-10.8,6.62),(10.8,6.62)),13.18,n=30)
    # Belt bands + alternating quoin blocks (not full-height strips)
    s.band(-16,16,-10.4,10.0,3.85,4.15,mat="trim",off=0.16)
    s.band(-16,16,-10.4,10.0,7.35,7.6,mat="trim",off=0.14)
    for u in (-16,16):
        for v in (-10.4,10.0):
            for i in range(12):
                h=i*0.92
                if i%2==0: s.box(u-0.52,u+0.52,v-0.52,v+0.52,h,h+0.78,"trim")
                else: s.box(u-0.38,u+0.38,v-0.38,v+0.38,h,h+0.78,"wall")
    # Tile eave profile: stepped roof-mat band under both hips
    s.band(-16,16,-10.4,10.0,11.02,11.2,mat="roof",off=0.78)
    s.band(-11.2,11.2,-6.1,6.1,13.62,13.78,mat="roof",off=0.68)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 11.0 m, total 15.0 m estimated from nomination/photos (see README).")
SPEC5=ModelSpec(REF,NAME,GERS,[0.87,0.79,0.65,1],[0.56,0.37,0.27,1],ACCENT,TEXTURE,11.0,14.6,
 "Stage 5: eave 11.0 m, total 14.6 m, attic toned down per judge (see README).")
if __name__=="__main__":
    (HERE/"rounds").mkdir(exist_ok=True)
    import shutil
    print(write_model(SPEC5,build(5).B.g,HERE,"candidate",stage=5,
        extras={"held":True,"heldReason":"stage-5-fix-pending-rejudge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
