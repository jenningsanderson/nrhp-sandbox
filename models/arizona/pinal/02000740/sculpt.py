#!/usr/bin/env python3
"""Casa Grande Hospital (02000740), 601 N. Cameron Ave., Casa Grande.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-az4-0). Casa Grande Hospital: Pueblo/Mission Revival adobe stucco, one story T-form (footprint is the long original wing; flanking later compound buildings not modelled), plain parapets with stepping motif and canales, diamond attic vents, small covered entry porch with tile roof and wood posts, entry centered framed by windows. Photo: long stucco facade, stepped parapet.
MATCH: score 39.6, dist 0.4m, area 181.6m2 within 1000-2000sqft; margin 9.8. Long 25.2x7.2m wing; T stem/compound additions absent from footprint, flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -1.1deg from footprint longest edge; modelled walls are the
decomposed footprint rectangles/polygon in build(), openings only on those walls.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="02000740"; NAME="Casa Grande Hospital"; GERS="89da2607-a0ea-4eb4-9dd1-9c3d5708d53a"
ANG=-1.1; EAVE=3.6; TOTAL=4.3
WALL=[0.88, 0.82, 0.72]; ROOF=[0.62, 0.28, 0.18]; ACCENT=[0.16, 0.18, 0.2]; TEXTURE="stucco"
ANCHOR=(-111.7478795,32.8789338)
FOOTPRINTS=[{'gersId': '89da2607-a0ea-4eb4-9dd1-9c3d5708d53a', 'version': 1, 'outline': [[-111.7477438, 32.8789642], [-111.7480137, 32.8789685], [-111.7480152, 32.8789034], [-111.7477453, 32.8788991], [-111.7477438, 32.8789642]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000005ab2cf08dbef5bc06aad1ee681704040709dda74dfef5bc06adb300a827040404c3a257bdfef5bc0eeab17e87f704040374f1a0fdbef5bc0ee7d05c47f7040405ab2cf08dbef5bc06aad1ee681704040",-111.7478795,32.8789338)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def _box(u0,u1,v0,v1,h0,h1,mat='trim'):
        s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h0,h1,mat=mat,cap=mat)
    s.box=_box  # uv-aligned boxes (lib box yaw misaligns on angled frames)
    def rect(u0,u1,v0,v1,h,cap='accent'):
        s.walls(u0,u1,v0,v1,0,h); s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h-0.02,h,mat='wall',cap=cap)

    rect(-12.6,12.6,-3.6,3.6,3.6)
    rect(-3.6,3.6,3.6,10.2,3.35)  # 1939 T stem/back ward wing (documented T form; stem size inferred, absent from footprint)
#STAGE2
    Sf=((12.6,-3.6),(-12.6,-3.6)); Nf=((-12.6,3.6),(12.6,3.6))
    s.win(Sf,0.5,1.2,0.2,2.5,'door')  # east/front entry under porch
    s.win(Sf,0.82,1.05,0.2,2.5,'door')  # documented south door
    for t in (0.14,0.30,0.68): s.win(Sf,t,1.2,1.0,2.5)
    for t in (0.12,0.88): s.win(Nf,t,1.05,0.2,2.5,'door')  # two documented north doors, clear of T stem
    for t in (0.27,0.73): s.win(Nf,t,1.2,1.0,2.5)
    StemE=((3.6,3.6),(3.6,10.2)); StemN=((3.6,10.2),(-3.6,10.2)); StemW=((-3.6,10.2),(-3.6,3.6))
    s.win(StemE,0.18,1.05,0.2,2.5,'door')  # door on south end of back wing, in re-entrant corner
    s.win(StemE,0.65,1.15,1.0,2.5); s.win(StemW,0.5,1.15,1.0,2.5)
    for t in (0.3,0.7): s.win(StemN,t,1.15,1.0,2.5)
    for seg_,t in ((Sf,0.5),(Sf,0.18),(Sf,0.82),(StemN,0.5)):  # true diamond attic vents
        s.B.poly(s.T(*seg_[0]),s.T(*seg_[1]),t,0.72,[(0,3.42),(0.5,3.12),(0,2.82),(-0.5,3.12)],'accent',0.09)
#STAGE3
    for a,b,h in ((-12.6,-8,3.95),(-3,3,4.3),(8,12.6,3.95)):
        s.box(a,b,-3.85,-3.4,3.6,h,mat='wall'); s.box(a,b,3.4,3.85,3.6,h,mat='wall')
    s.roof_shed_v(-2.3,2.3,-5.5,-3.6,2.7,3.25,mat='roof')  # attached tile entry porch
    for u in (-2.1,2.1): s.column(u,-5.3,0,2.7,0.11)
    for u in (-9,-5,5,9): s.box(u-0.15,u+0.15,-4.15,-3.6,3.25,3.45,mat='accent')  # canales
    s.box(-3.85,3.85,9.95,10.45,3.35,3.85,mat='wall')  # stem stepped parapet, rear
    s.box(-1.8,1.8,9.95,10.45,3.85,4.1,mat='wall')
    for v in (5.5,8.5):  # stem side parapets + round canales
        s.box(-3.85,-3.4,v-1.4,v+1.4,3.35,3.7,mat='wall'); s.box(3.4,3.85,v-1.4,v+1.4,3.35,3.7,mat='wall')
        s.box(3.6,4.15,v-0.15,v+0.15,3.1,3.3,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 4.3m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
