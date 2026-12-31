#!/usr/bin/env python3
"""Governor's Mansion, 300 E. 21st St., Cheyenne (69000192).
Evidence: NPS nomination Section 7 + Photos fetched to shared Wyoming
NPS cache 2026-12-31 (single exterior view: corner view of the long
side facade and the columned portico front). 1904 red-brick Georgian
Colonial mansion, three floors (five bedrooms second, three third),
full-height portico with four Corinthian columns, pediment, balcony
between the columns, dentilled cornice, quoins, hipped roof, tall
sash windows. Interior-only changes (1937/1955-58) not modelled.
Match: REASSIGNED. Supplied top candidate 7cb7541d (13.2 m from the
NRHP point, 410.9 m2) is a different building: the nomination/NRIS
point (41.13694,-104.81472) is ~200 m south of the mansion's actual
300 E. 21st St. site. Named candidate 1c375e43 'Historic Governor's
Mansion' v2 (441.2 m2, height 6.48 m ML estimate rejected as too low
for three floors, name-sim 0.80) sits at the documented address and
its 17.1x25.5 m rectangle matches the photo plan (short portico
front, long side). footprintProblem: wrong-building (supplied match).
Local frame u NE along the portico front, v NW (front v<0); origin =
footprint ring vertex-mean, never NRHP point.
Stages 1-3 only; candidate.gltf == rounds/stage-3.gltf. No generic
generator, no photo textures. Pending judge, publishable false."""
FOOTPRINTS=[{'gersId': '1c375e43-a273-427d-b359-c0b3308493ae', 'version': 2, 'outline': [[-104.8145995, 41.1387303], [-104.8147259, 41.13894], [-104.8149133, 41.1388778], [-104.8147845, 41.1386657], [-104.8145995, 41.1387303]]}]
import sys
from pathlib import Path
REF="69000192"; NAME="Governor's Mansion"
GERS="1c375e43-a273-427d-b359-c0b3308493ae"
ANG=25; EAVE=10.8; TOTAL=14.2
WALL=[0.55,0.27,0.20,1]; ROOF=[0.36,0.34,0.33,1]; ACCENT=[0.16,0.18,0.22,1]
TEXTURE="brick"
ANCHOR=(-104.8147558, 41.1388034)
WKB="01030000000100000005000000a1f5f06522345ac06dbb1aeac191444011ed197824345ac0990d32c9c8914440d4241d8a27345ac0fa916cbfc69144406a32e36d25345ac0d94933ccbf914440a1f5f06522345ac06dbb1aeac1914440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.6])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# Main block u -8.5..8.5, v -9.0 (SE front) .. 12.8 (NW rear);
# portico projects SE to the outline edge v=-12.9.
def build(stage=3):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.6)
    s.B.c=s.T(0,1.9)
    # Stage 1 massing: three-storey block, hipped roof, portico.
    s.prism([(-8.5,-9.0),(8.5,-9.0),(8.5,12.8),(-8.5,12.8)],0,EAVE,mat="wall")
    s.roof_hip(-8.5,8.5,-9.0,12.8,EAVE,14.2,6.2,over=0.45)
    s.box(-4.6,4.6,-13.1,-8.6,10.2,10.75,"trim")          # entablature
    s.roof_gable(-4.6,4.6,-13.1,-8.6,10.75,12.7,axis="v",over=0.25)
    s.box(-4.6,4.6,-13.0,-8.8,0,0.55,"trim")              # portico deck
    for u in (-3.7,-1.25,1.25,3.7):                       # 4 columns
        s.column(u,-12.35,0.55,10.2,r=0.34,mat="trim")
        s.box(u-0.45,u+0.45,-12.8,-11.9,9.55,10.2,"trim") # capitals
        s.box(u-0.45,u+0.45,-12.8,-11.9,0.55,1.15,"trim") # bases
    s.chimney(-4.5,6.0,12.6,15.0,w=1.1,mat="wall")
    s.chimney(4.5,-2.0,12.6,15.0,w=1.1,mat="wall")
    if stage<2: return s
    # Stage 2 openings/features. Front (SE, v=-9): central entry,
    # balcony door above, flanking sash windows each floor.
    s.win(((-1.1,-9.0),(1.1,-9.0)),0.5,1.9,0.55,3.6,"arch")
    s.win(((-0.85,-9.0),(0.85,-9.0)),0.5,1.5,4.1,7.0,"rect")
    s.win(((-0.8,-9.0),(0.8,-9.0)),0.5,1.4,7.8,10.1,"rect")
    s.box(-2.4,2.4,-10.6,-9.0,3.85,4.05,"trim")           # balcony slab
    s.rail(((-2.4,-10.55),(2.4,-10.55)),4.05,4.95,n=9)
    for u in (-6.3,6.3):
        for h0,h1 in ((0.9,3.5),(4.3,7.1),(7.9,10.1)):
            s.win(((u-0.6,-9.0),(u+0.6,-9.0)),0.5,1.15,h0,h1,"rect")
    # Long side facades (NE u=8.5, SW u=-8.5): regular sash rhythm.
    for v in (-5.5,-1.0,3.5,8.0,11.0):
        for h0,h1 in ((0.9,3.5),(4.3,7.1),(7.9,10.1)):
            s.win(((8.5,v+0.6),(8.5,v-0.6)),0.5,1.15,h0,h1,"rect")
            s.win(((-8.5,v-0.6),(-8.5,v+0.6)),0.5,1.15,h0,h1,"rect")
    # Rear (NW, v=12.8): service entry + windows (undocumented
    # elevation, regular rhythm inferred, labelled in README).
    s.win(((1.0,12.8),(-1.0,12.8)),0.5,1.7,0.4,3.3,"door")
    for u in (-6.0,-3.0,3.0,6.0):
        for h0,h1 in ((1.0,3.5),(4.3,7.1),(7.9,10.1)):
            s.win(((u+0.6,12.8),(u-0.6,12.8)),0.5,1.15,h0,h1,"rect")
    s.steps(((-1.8,-13.1),(1.8,-13.1)),0.5,w=3.4,top=0.55,n=3)
    # Pediment oculus.
    s.win(((-0.45,-13.15),(0.45,-13.15)),0.5,0.85,11.15,12.0,"disc")
    if stage<3: return s
    # Stage 3 materials/refinement: stone watertable, sill bands,
    # dentilled cornice, corner quoins, portico frieze.
    s.band(-8.5,8.5,-9.0,12.8,0,0.85,mat="trim",off=0.14)
    s.band(-8.5,8.5,-9.0,12.8,3.65,3.95,mat="trim",off=0.10)
    s.band(-8.5,8.5,-9.0,12.8,7.35,7.65,mat="trim",off=0.10)
    s.band(-8.5,8.5,-9.0,12.8,EAVE-0.55,EAVE,mat="trim",off=0.24)
    s.brackets(((8.5,-9.25),(-8.5,-9.25)),EAVE-0.5,n=12)
    s.brackets(((8.75,-9.0),(8.75,12.8)),EAVE-0.5,n=14)
    s.brackets(((-8.75,12.8),(-8.75,-9.0)),EAVE-0.5,n=14)
    for u in (-8.5,8.5):
        for v in (-9.0,12.8):
            for k in range(9):
                hh=0.9+k*1.1; wdt=0.62 if k%2 else 0.44
                ua,ub=(u-0.06,u+wdt) if u<0 else (u-wdt,u+0.06)
                va,vb=(v-0.06,v+wdt) if v<0 else (v-wdt,v+0.06)
                s.box(ua,ub,va,vb,hh,hh+0.58,"trim")
    s.box(-4.6,4.6,-13.25,-12.95,10.25,10.7,"wall")       # frieze panel
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Three floors from nomination/photo; eave 10.8 m, hip top 14.2 m estimated (Overture ML height 6.48 m rejected); reassigned to named footprint, NRHP point ~200 m off (see README).")
if __name__=="__main__":
    (HERE/"rounds").mkdir(exist_ok=True)
    import shutil
    for st in (1,2):
        print(write_model(SPEC,build(st).B.g,HERE/"rounds",f"stage-{st}",stage=st,
            extras={"held":True,"heldReason":"pending-judge"}))
    print(write_model(SPEC,build(3).B.g,HERE,"candidate",stage=3,
        extras={"held":True,"heldReason":"pending-judge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-3.gltf")
