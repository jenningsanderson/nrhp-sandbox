#!/usr/bin/env python3
"""Prince George's Chapel (E of Dagsboro on DE 26, Dagsboro).
Evidence: NPS Text (1970 form) description + Photos PDF pp.1,3 viewed (1959 facade from southwest, interior). Erected 1757, small shingled house-like chapel, shingles added 1929 as protection, original section intact, transept and chancel added c.1763 creating cruciform church but disappeared by nomination, vaulted heart-pine ceiling/gallery/box pews inside, pointed windows with colored panes in chancel (19th-c.), isolated rural setting back from DE 26, small graveyard. Photo 1: steep gable roof, west gable facade with door and window above, south side two tall white-trimmed windows flanking a door. POST-NOMINATION: transept/chancel rebuilt 1969-74 and cedar shingles replaced with beaded clapboard cypress (Town of Dagsboro history; SAH Archipedia notes weatherboards today) — current cruciform footprint therefore modelled, weathered clapboard palette, labelled inference.
MATCH: chosen top candidate by exact name 'Prince George's Chapel' (name-sim 1.00), dist 7.0 m, religious subtype; NRHP locator point sits SW of footprint and is not used. Footprint 259.2 m2 cruciform: nave block west, wider transept block east; chancel merged into transept block in outline. Anchor unverified.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="71000235"; NAME="Prince George's Chapel"; GERS="c31b5b1b-a554-4709-a3b1-fa59bb1992e9"
ANG=0; EAVE=3.8; TOTAL=7.3
WALL=[0.52, 0.46, 0.38, 1]; ROOF=[0.3, 0.27, 0.24, 1]; ACCENT=[0.88, 0.86, 0.8, 1]; TEXTURE="clapboard"
ANCHOR=(-75.23887715384616, 38.54855843846154)
FOOTPRINTS=[
 {'gersId': 'c31b5b1b-a554-4709-a3b1-fa59bb1992e9', 'version': 2, 'outline': [[-75.2388212, 38.5486239], [-75.2389043, 38.5486225], [-75.2389036, 38.5485965], [-75.2390575, 38.5485926], [-75.239055, 38.5485022], [-75.2388963, 38.5485055], [-75.2388963, 38.548482], [-75.2388089, 38.5484858], [-75.238812, 38.5485123], [-75.2388003, 38.5485123], [-75.2388064, 38.5485999], [-75.23882, 38.5486003], [-75.2388212, 38.5486239]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000dbe5b6d848cf52c0e926d64e39464340ecd742354acf52c0c5ac174339464340633953324acf52c09c19fd68384643404417d4b74ccf52c0efe94548384643407fbc57ad4ccf52c05c64f15135464340aae8b4134acf52c08b16a06d35464340aae8b4134acf52c0eb387ea83446434099df1fa548cf52c003a95ec8344643401c7920b248cf52c014faaaa63546434099b10d8148cf52c014faaaa635464340d584a39a48cf52c0608b8285384643405e68aed348cf52c0b389dd8838464340dbe5b6d848cf52c0e926d64e39464340",-75.23887715384616,38.54855843846154)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # --- stage 1: massing ---
    s.box(-15.8,-1.5,-6.2,4.1,0,0.3,mat='trim'); s.box(-2.5,6.6,-8.4,7.4,0,0.3,mat='trim')  # brick foundation plinths, cruciform
    s.walls(-15.6,-1.7,-6.0,3.9,0,3.8)  # 1757 nave
    s.roof_gable(-15.6,-1.7,-6.0,3.9,3.8,7.3,axis='u',over=0.35)  # steep nave roof, ridge E-W
    s.walls(-2.3,6.4,-8.2,7.2,0,3.8)  # rebuilt transept/chancel block (1969-74)
    s.roof_gable(-2.3,6.4,-8.2,7.2,3.8,7.0,axis='v',over=0.35)  # transept roof, ridge N-S
    # --- stage 2: openings/features ---
    S=((-15.6,-6.0),(-1.7,-6.0)); N=((-1.7,3.9),(-15.6,3.9)); Wd=((-15.6,3.9),(-15.6,-6.0))
    W(S,[0.28,0.78],1.1,1.1,3.3); W(S,[0.53],1.0,0.1,2.5,'door')  # south tall windows + door (Photo 1)
    W(Wd,[0.58],1.0,0.1,2.5,'door'); W(Wd,[0.58],0.9,4.3,5.7)  # west gable door + window above
    W(N,[0.22,0.72],1.1,1.1,3.3); W(N,[0.47],1.0,0.1,2.5,'door')  # north side, inferred mirror of south
    W(((-2.3,-8.2),(6.4,-8.2)),[0.5],1.2,1.1,3.4); W(((6.4,7.2),(-2.3,7.2)),[0.5],1.2,1.1,3.4)  # transept end windows, inferred
    W(((6.4,-8.2),(6.4,7.2)),[0.5],1.1,1.2,3.5,'gothic')  # east chancel pointed window
    # --- stage 3: materials/refinement ---
    s.band(-15.6,-1.7,-6.0,3.9,3.55,3.85,mat='trim',off=0.09); s.band(-2.3,6.4,-8.2,7.2,3.55,3.85,mat='trim',off=0.09)
    for u,v in ((-15.6,-6.0),(-15.6,3.9),(-2.3,-8.2),(6.4,-8.2),(6.4,7.2),(-2.3,7.2)):
        s.box(u-0.13,u+0.13,v-0.13,v+0.13,0.3,3.8,mat='trim')  # corner boards
    s.steps(S,0.53,w=1.6,top=0.3,n=2); s.steps(Wd,0.58,w=1.6,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.8/ridge 7.3 m from 1959 facade photo proportion (steep roof, gallery interior); Overture height 5.14 m noted, below photo ridge proportion.",photo_credit="NRHP nomination Text + Photos PDFs (1959 facade/interior); transept rebuild per Delaware/SAH secondary sources cited in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
