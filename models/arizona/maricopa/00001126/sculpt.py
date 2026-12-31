#!/usr/bin/env python3
"""Cave Creek Service Station (00001126), 6141 Cave Creek Rd., Cave Creek.
Evidence read/viewed: Streamline Moderne prefabricated steel service station, white with red trim, glass office, service bay, storage/restrooms, elongated canopy 12x32.5ft on two square pinstripe columns. Photos 1-2 viewed.
MATCH: score90 point-in-footprint, area257m2 includes canopy; confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east at 0deg, v north; modelled dimensions explicit in build().
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="00001126"; NAME="Cave Creek Service Station"; GERS="c4be6229-509b-4a36-8ab8-b923be410d42"
ANG=0; EAVE=3.6; TOTAL=4.0
WALL=[0.92, 0.91, 0.88, 1]; ROOF=[0.62, 0.16, 0.12, 1]; ACCENT=[0.08, 0.11, 0.15, 1]; TEXTURE="stucco"
ANCHOR=(-111.94816514,33.83204038)
FOOTPRINTS=[{'gersId': 'c4be6229-509b-4a36-8ab8-b923be410d42', 'version': 2, 'outline': [[-111.9480963, 33.8321039], [-111.948235, 33.832122], [-111.9482684, 33.8319451], [-111.9481297, 33.831927], [-111.9480963, 33.8321039]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000005a7d1a9cadfc5bc0e1af6e6182ea40400b7bdae1affc5bc01c2444f982ea40402375f16db0fc5bc0a248522d7dea404071773128aefc5bc067d47c957cea40405a7d1a9cadfc5bc0e1af6e6182ea4040",-111.94816514,33.83204038)
T,_th=uv_transform(ANG)
def pw(s,u0,u1,v0,v1,h0,h1,mat='wall'):
    # panelized walls (~1.7m panels) on the modelled block, not footprint bbox
    for a,b in (((u0,v1),(u1,v1)),((u1,v0),(u0,v0)),((u1,v0),(u1,v1)),((u0,v1),(u0,v0))):
        n=max(1,round(math.hypot(b[0]-a[0],b[1]-a[1])/1.7))
        for i in range(n):
            s.seg((a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n),(a[0]+(b[0]-a[0])*(i+1)/n,a[1]+(b[1]-a[1])*(i+1)/n),h0,h1,mat)
def cap(s,u0,u1,v0,v1,h,mat='trim'):
    n=max(1,round((u1-u0)/1.7))
    for i in range(n): s.box(u0+(u1-u0)*i/n,u0+(u1-u0)*(i+1)/n,v0,v1,h-0.12,h,mat)
def parapet(s,u0,u1,v0,v1,h,ph=0.45):
    pw(s,u0,u1,v0,v1,h,h+ph); cap(s,u0+0.25,u1-0.25,v0+0.25,v1-0.25,h+0.08)
    s.band(u0,u1,v0,v1,h+ph-0.12,h+ph,mat='trim',off=0.05)
def wa(s,u,v,axis,w,h0,h1,kind='rect'):
    # opening centred at (u,v) on a modelled wall; segment along the wall
    seg=((u-6,v),(u+6,v)) if axis=='x' else ((u,v-6),(u,v+6))
    s.win(seg,0.5,w,h0,h1,kind)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.7)
    s.B.c=T(-1,-4)  # modelled-block centre: opening outward offsets
    # Stage 1: footprint lock + massing
    pw(s,-7,5,-11,-2,0,3.6); cap(s,-7.3,5.3,-11.3,-1.7,3.85,mat='trim')
    s.box(-4,4,-2,7,3.35,3.65,mat='trim')
    for u in (-3.5,3.5): s.box(u-0.28,u+0.28,6.2,6.8,0,3.35,mat='wall')
    # Stage 2: openings/features
    for u in (-5.5,-3.5,-1.5): wa(s,u,-2,'x',1.7,0.5,3.0)
    wa(s,1.5,-2,'x',1.2,0.2,2.8,'door'); wa(s,3.8,-2,'x',1.4,0.8,2.6)
    for v in (-9,-6,-3): wa(s,-7,v,'y',1.8,0.4,2.9,'door')
    for v in (-9,-5): wa(s,5,v,'y',1.2,1.0,2.6)
    # Stage 3: materials/refinement
    s.band(-7,5,-11,-2,3.25,3.55,mat='roof',off=0.07)
    s.box(-4,4,6.85,7.05,3.05,3.65,mat='roof'); s.box(-4.05,-3.85,-2,7,3.05,3.65,mat='roof'); s.box(3.85,4.05,-2,7,3.05,3.65,mat='roof')
    for u in (-3.5,3.5): s.band(u-0.3,u+0.3,6.18,6.82,0.4,3.2,mat='roof',off=0.03)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 4.0m from nomination form, documented dimensions and photo proportion; Overture height not used as eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
