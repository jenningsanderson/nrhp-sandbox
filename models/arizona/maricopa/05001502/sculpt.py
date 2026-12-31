#!/usr/bin/env python3
"""First Methodist Episcopal Church of Glendale Sanctuary (05001502), 7102 N. 58th Dr., Glendale.
Evidence read/viewed: 1928-29 Gothic Revival sanctuary approx 46x86ft, front gable east, projected Gothic entry, rose window, castellated bell tower approx 50ft at NE, seven-bay sides with buttresses/lancets, brick clinker accents cast stone. Photo 1 viewed.
MATCH: point-in south footprint is administration wing; north footprint named exactly, 405m2/11.4m and 27x17m fits sanctuary dimensions north of admin; identity_held reassignment. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east at 0deg, v north; modelled dimensions explicit in build().
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="05001502"; NAME="First Methodist Episcopal Church of Glendale Sanctuary"; GERS="0a3c2ead-b006-4a71-8f62-050d1a4ec1f0"
ANG=0; EAVE=7.0; TOTAL=15.0
WALL=[0.5, 0.28, 0.22, 1]; ROOF=[0.42, 0.42, 0.44, 1]; ACCENT=[0.08, 0.11, 0.15, 1]; TEXTURE="brick"
ANCHOR=(-112.18523872,33.54022546)
FOOTPRINTS=[{'gersId': '0a3c2ead-b006-4a71-8f62-050d1a4ec1f0', 'version': 1, 'outline': [[-112.185111, 33.5403209], [-112.185403, 33.5403188], [-112.1854021, 33.5401689], [-112.1853386, 33.540169], [-112.1853389, 33.5401955], [-112.1851674, 33.5401967], [-112.1851671, 33.5401691], [-112.1851094, 33.5401693], [-112.185111, 33.5403209]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000050c8cedbd80b5cc0326c393c29c5404023658ba4dd0b5cc0fdb49b2a29c540400607c5a0dd0b5cc07ce8274124c54040ee6b6e96dc0b5cc011a8fe4124c540404e8bb097dc0b5cc023f94a2025c5404043d25dc8d90b5cc01df45b2a25c54040e4b21bc7d90b5cc0a667d54224c54040a9cb18d5d80b5cc0d0e6824424c5404050c8cedbd80b5cc0326c393c29c54040",-112.18523872,33.54022546)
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
    s.B.c=T(-1,0)  # modelled-block centre: opening outward offsets
    # Stage 1: footprint lock + massing
    pw(s,-13,11,-7,7,0,7.0); s.roof_gable(-13,11,-7,7,7.0,11.0,axis='u',over=0.4)
    pw(s,8,11.5,4,7.5,0,13.2); s.roof_gable(8,11.5,4,7.5,13.2,15.0,axis='u',over=0.25)
    pw(s,11,12.6,-2.2,2.2,0,5.2); s.roof_gable(11,12.6,-2.2,2.2,5.2,6.8,axis='u',over=0.25)
    # Stage 2: openings/features
    wa(s,12.6,0,'y',1.9,0.2,4.4,'gothic')
    wa(s,11,0,'y',2.2,7.6,9.8,'disc')
    for v in (-5,5): wa(s,11,v,'y',1.0,1.6,5.2,'gothic')
    for u in range(-10,9,3):
     wa(s,u,-7,'x',1.1,1.8,5.6,'gothic'); wa(s,u,7,'x',1.1,1.8,5.6,'gothic')
    wa(s,-13,0,'y',1.4,2.0,5.8,'gothic')
    wa(s,11.5,5.7,'y',1.2,10.4,12.8,'gothic')
    # Stage 3: materials/refinement
    for u in range(-11,10,3):
     s.box(u-0.3,u+0.3,-7.45,-6.95,0,6.6,mat='wall'); s.box(u-0.3,u+0.3,6.95,7.45,0,6.6,mat='wall')
    s.box(9.65,9.85,5.6,5.9,14.6,15.9,mat='trim'); s.box(9.4,10.1,5.68,5.82,15.25,15.45,mat='trim')
    s.band(-13,11,-7,7,6.65,7.0,mat='trim',off=0.06)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 15.0m from nomination form, documented dimensions and photo proportion; Overture height not used as eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
