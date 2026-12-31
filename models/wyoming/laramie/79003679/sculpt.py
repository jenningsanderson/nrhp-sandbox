#!/usr/bin/env python3
"""Ferdinand Lafrentz House, 2015 Warren Ave., Cheyenne (79003679).
Evidence: NPS nomination Section 7 + Photos in shared Wyoming NPS cache
(fetched 2026-12-31; photos viewed).
Early-1880s gray-painted two-story cottage, 47x37 ft on 66x122 ft lot,
fronts west on Warren Ave: Queen Anne siding changes clapboard to square
to scalloped shingles, steep black composition-shingle gable roof,
quasi-mansard along part of east/north elevations (Second Empire), west
elevation two gable dormers + frame veranda (ornamental balustrade,
columns, brackets), seven elongated 75x27 in double-hung west windows
(three in large bay capped by standing-seam metal fascia), stained-glass
entrance vestibule; south dormer wall + four elongated + one small
window; east three elongated + small + triangular window, mansard three
shallow dormers, rear door beside newer face-brick chimney, original
corbelled chimney through ridge; north gable wall without windows.
Match: top candidate a2118e2b v3 (471.9 m2, dist 1.5 m) REJECTED as
wrong-building/too-big vs documented 47x37 ft (approx 162 m2); named
candidate 7f4e622d v2 'Ferdinand Lafrentz House' 175.7 m2, dist 21.6 m,
outline approx 12.1x15.0 m modelled. footprintProblem wrong-building
(top candidate; chosen named footprint fits). ANG=25: u NE, v NW; west
front at low u, south end at low v.
Anchor is the footprint ring vertex-mean, never NRHP point.
No generator, no photo textures, no Mapillary. Pending judge."""
FOOTPRINTS=[{'gersId': '7f4e622d-47f7-4393-b8f6-fcd484025660', 'version': 2, 'outline': [[-104.8153526, 41.1377456], [-104.8154331, 41.1378628], [-104.8155578, 41.1378163], [-104.8154827, 41.1376961], [-104.8153526, 41.1377456]]}]
REF="79003679"; NAME='Ferdinand Lafrentz House'
GERS="7f4e622d-47f7-4393-b8f6-fcd484025660"
WALL=[0.79, 0.8, 0.78, 1]  # stage-5 lightened to photos' light gray
ROOF=[0.16, 0.16, 0.18, 1]; ACCENT=[0.2, 0.24, 0.3, 1]
TEXTURE="clapboard"
ANCHOR=(-104.8154565, 41.1377802)
WKB="0103000000010000000500000059edabbc2e345ac07e95d7a5a1914440dc24500e30345ac0e1aafc7ca5914440dabf571932345ac088adeaf6a39144400bbd59de30345ac0b4249b06a091444059edabbc2e345ac07e95d7a5a1914440"
ANG=25
NOTE='Stage-5 fix: cross-gabled wing over west bay, quasi-mansard east/north with shallow dormers, light-gray siding zones, steeper detailed veranda, blank north gable; held pending re-judge.'

import sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
def sculptor(cx,cy):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(cx,cy); return s
def win(s,u,v,w,h0,h1,kind="rect",mat="accent",face="S"):
    if face in "SN": seg=((u-w/2,v),(u+w/2,v))
    else: seg=((u,v-w/2),(u,v+w/2))
    s.win(seg,0.5,w,h0,h1,kind,mat=mat)
def rect(s,r,h0,h1,mat="wall",cap=None):
    s.prism([(r[0],r[2]),(r[1],r[2]),(r[1],r[3]),(r[0],r[3])],h0,h1,mat=mat,cap=cap)

EAVE=5.6; TOTAL=9.0
MAIN=(-5.9,6.2,-7.5,7.5)
def build(stage=3):
    s=sculptor(0,0)
    # Stage 1 massing: steep-gabled cottage (ridge along v), west bay
    # at south end, west veranda at north, dormers, chimneys.
    rect(s,MAIN,0,EAVE)
    if stage>=5:
        # Cross-gabled composition: side-gable range (north) intersected
        # by gable-front wing over the west bay (south), footprint kept.
        s.roof_gable(-5.9,6.2,-2.3,7.5,EAVE,TOTAL,axis="v")
        s.roof_gable(-5.9,3.6,-7.5,-2.3,EAVE,8.75,axis="u")
        # Quasi-mansard steep slopes east + north as roof form.
        s.roof_shed_u(2.4,6.35,-7.5,7.5,8.05,5.45,over=0.15)
        s.roof_shed_v(-5.9,6.2,4.9,7.65,8.05,5.45,over=0.15)
    else:
        s.roof_gable(*MAIN,EAVE,TOTAL,axis="v")
    s.prism([(-5.9,-7.5),(-7.3,-6.4),(-7.3,-3.4),(-5.9,-2.3)],0,3.7,cap="roof")
    s.box(-7.7,-5.9,-1.2,7.0,0,0.45,"trim")           # veranda deck
    if stage>=5:
        s.roof_shed_u(-7.75,-5.7,-1.2,7.0,2.95,4.15)  # steeper veranda roof
    else:
        s.roof_shed_u(-7.7,-5.7,-1.2,7.0,3.15,3.85)
    s.dormer(-4.9,1.8,"W",5.5,w=1.3,h=1.9,depth=1.7)
    s.dormer(-4.9,5.0,"W",5.5,w=1.3,h=1.9,depth=1.7)
    s.chimney(0.1,0.5,8.2,9.9,w=0.75)                 # ridge chimney
    s.chimney(6.0,3.2,3.4,7.4,w=0.8)                  # east face-brick
    if stage<2: return s
    # Stage 2 openings: seven elongated west windows (3 in bay),
    # south/east/north windows per nomination, veranda columns/rail.
    for v in (-6.0,-4.9,-3.8):
        win(s,-7.3,v,0.68,1.0,3.15,face="W")          # bay windows
    for v in (0.2,2.2,4.2,6.2):
        win(s,-5.9,v,0.68,1.0,3.15,face="W")          # veranda wall
    win(s,-5.9,-1.6,1.05,0.45,2.95,"door",face="W")   # vestibule entrance
    for u in (-4.2,-1.6,1.2,4.0):
        win(s,u,-7.5,0.68,1.0,3.15,face="S")
    win(s,5.2,-7.5,0.7,1.6,2.7,face="S"); win(s,0.1,-7.5,0.9,6.2,7.9,face="S")
    for v in (-5.5,-2.5,0.8):
        win(s,6.2,v,0.68,1.0,3.15,face="E")
    win(s,6.2,2.2,0.7,1.6,2.7,face="E")
    win(s,6.2,-6.6,0.8,3.9,4.9,"gothic",face="E")     # triangular window
    win(s,6.2,4.6,1.0,0.4,2.7,"door",face="E")        # rear door
    if stage<5:
        win(s,3.4,7.5,0.68,1.0,3.15,face="N")         # removed stage 5: blank north
    for v in (-0.9,1.2,3.3,5.4,6.8):
        s.column(-7.5,v,0.45,3.15,r=0.09)
    s.rail(((-7.55,-1.0),(-7.55,6.9)),0.45,1.3,n=14)
    if stage<3: return s
    # Stage 3 materials: shingle frieze bands, scalloped south gable,
    # bay metal fascia, mansard dormers east, veranda brackets.
    s.band(*MAIN,3.55,3.85,mat="trim",off=0.08)
    s.band(*MAIN,EAVE-0.45,EAVE,mat="accent",off=0.07)  # square-shingle band
    s.box(-2.4,2.6,-7.68,-7.42,5.6,7.9,"accent")       # scalloped gable
    win(s,0.1,-7.72,0.95,6.15,7.95,"rect",face="S")
    s.box(-7.5,-5.7,-7.6,-2.2,3.7,3.95,"accent")       # bay fascia
    if stage<5:
        for v in (-4.5,-1.0,2.5):
            s.dormer(4.9,v,"E",5.0,w=0.95,h=1.25,depth=1.3)
    s.brackets(((-7.6,-1.0),(-7.6,6.9)),3.15,n=11)
    s.brackets(((-6.05,-7.4),(-6.05,7.4)),EAVE,n=12)
    if stage<5: return s
    # Stage 5: shallow dormers in the mansard slope, siding zones
    # (clapboard lines low, square-shingle band, scalloped gables),
    # veranda balustrade/columns/brackets, stained vestibule, bay fascia.
    for v in (-4.5,-1.0,2.5):
        s.dormer(6.25,v,"E",5.6,w=0.9,h=1.05,depth=1.15)
    for h in (0.9,1.5,2.1,2.7,3.3):
        s.band(*MAIN,h,h+0.07,mat="trim",off=0.045)    # clapboard shadow lines
    s.band(*MAIN,3.85,5.15,mat="wall",off=0.05)        # square-shingle zone (pale)
    for h in (4.15,4.55,4.95):
        s.band(*MAIN,h,h+0.06,mat="accent",off=0.065)
    # scalloped cross gable: gable triangle + window below
    win(s,-6.12,-4.9,0.85,6.0,7.5,"rect",face="W")
    s.box(-7.55,-5.65,-7.65,-2.15,3.68,3.98,"roof")    # dark metal bay fascia
    s.brackets(((-7.45,-7.3),(-7.45,-2.5)),3.68,n=8)
    for v in (-0.9,0.65,2.2,3.75,5.3,6.8):
        s.column(-7.55,v,0.45,2.95,r=0.12)
        s.cyl(-7.55,v,0.18,2.35,2.62,mat="trim",seg=8)
    s.rail(((-7.6,-1.05),(-7.6,6.9)),0.45,1.32,n=20)   # ornamental balustrade
    s.box(-7.72,-7.5,-1.2,7.0,2.68,2.98,"trim")        # veranda frieze
    s.brackets(((-7.62,-1.0),(-7.62,6.9)),2.68,n=16)
    win(s,-5.98,-1.6,0.8,1.15,2.75,"arch",mat="trim",face="W")  # stained vestibule
    win(s,-6.02,-1.6,0.55,1.3,2.6,"arch",face="W")
    win(s,6.28,-6.6,1.0,3.8,5.05,"gothic",mat="trim",face="E")  # triangular surround
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,NOTE)
if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    # Final script builds the stage-5 candidate only; rounds/stage-1..3
    # on disk are the judged rounds and are not rewritten.
    print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,extras={"held":True,"heldReason":"pending-rejudge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
