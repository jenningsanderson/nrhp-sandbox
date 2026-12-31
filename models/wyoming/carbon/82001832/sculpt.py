#!/usr/bin/env python3
"""Medicine Bow Union Pacific Depot, 405 Lincoln Hwy., Medicine Bow (82001832).
Evidence read/seen: NPS nomination Section 7 + Photos fetched to shared Wyoming NPS cache 2026-12-30 (west and north faces looking southeast, west face looking northeast with MEDICINE BOW sign, platform and freight door). Single-story white clapboard rectangular depot (1912), hip roof with red baked-clay shingles, flared eaves on large stylized brackets, 1/1 wood windows evenly spaced, chimneys from eastern hip and ridge centre, platform on west narrow end, bay window on south long side for watching trains, concrete foundation; west half baggage/office/waiting, east half station-master quarters.
Match: top candidate 468348a5 v2 named "Medicine Bow Museum" (point-in-footprint, 324.3 m2, height 4.46 m, score 104.7, name-sim 0.59), rectangle 29.9x10.8 m in local frame incl. eave overhang; walls inset accordingly. footprintProblem: none. Local frame u ENE along long axis (6.5 deg), v NNW (north side v>0, tracks/bay south v<0); origin = footprint ring vertex-mean, never NRHP point. No arguments; writes rounds/stage-1..3.gltf and candidate.gltf (= stage 3, byte-identical copy). No generic generator, no photo textures, no Mapillary. Pending-judge, publishable false."""
FOOTPRINTS=[{'gersId': '468348a5-10a5-451c-b376-054da1aebf7d', 'version': 2, 'outline': [[-106.2002468, 41.8952808], [-106.2006055, 41.8952504], [-106.2005907, 41.8951535], [-106.200232, 41.8951839], [-106.2002468, 41.8952808]]}]
import sys
from pathlib import Path
REF="82001832"; NAME="Medicine Bow Union Pacific Depot"
GERS="468348a5-10a5-451c-b376-054da1aebf7d"
ANG=6.5; EAVE=3.7; TOTAL=7.0
WALL=[0.93, 0.91, 0.85, 1]; ROOF=[0.55, 0.28, 0.2, 1]; ACCENT=[0.18, 0.22, 0.2, 1]
TEXTURE="clapboard"
ANCHOR=(-106.2004187, 41.8952172)
WKB="010300000001000000050000003c48f4d7d08c5ac04d5eae8f98f24440747973b8d68c5ac08fddaa9097f244406f18607ad68c5ac031b3cf6394f2444036e7e099d08c5ac0ef33d36295f244403c48f4d7d08c5ac04d5eae8f98f24440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

def build(stage=3):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    # Stage 1 massing: long clapboard block inset from footprint for the
    # flared bracketed eaves, hip roof, south bay, west platform.
    s.prism([(-14.2,-4.65),(14.2,-4.65),(14.2,4.65),(-14.2,4.65)],0,EAVE,mat="wall")
    s.roof_hip(-14.2,14.2,-4.65,4.65,3.42,4.15,0.75,over=1.3)
    s.roof_hip(-14.2,14.2,-4.65,4.65,EAVE,6.3,4.6,over=0.95)
    s.prism([(0.2,-4.65),(3.8,-4.65),(3.3,-5.75),(0.7,-5.75)],0,3.3,mat="wall")
    s.roof_hip(0.2,3.8,-5.75,-4.65,3.3,4.15,1.1,over=0.35)
    s.box(-16.7,-14.2,-4.8,4.8,0,0.85,"trim")
    if stage<2: return s
    # Stage 2 openings/features: evenly spaced 1/1 windows, doors,
    # west freight door, bay windows, eave brackets, chimneys.
    def S(u,v,w,h0,h1,k="rect"): s.win(((u+w/2,v),(u-w/2,v)),0.5,w,h0,h1,k)
    def N(u,v,w,h0,h1,k="rect"): s.win(((u-w/2,v),(u+w/2,v)),0.5,w,h0,h1,k)
    def E(u,v,w,h0,h1,k="rect"): s.win(((u,v-w/2),(u,v+w/2)),0.5,w,h0,h1,k)
    def W(u,v,w,h0,h1,k="rect"): s.win(((u,v+w/2),(u,v-w/2)),0.5,w,h0,h1,k)
    for u in (-11.5,-8.5,-4.0,-1.0,5.5,8.5,12.0): N(u,4.65,0.95,1.1,3.0)
    for u in (-6.2,2.0,10.2): N(u,4.65,1.05,0.35,2.75,"door")
    for u in (-12.0,-9.0,-6.0,-3.0,6.5,9.5,12.5): S(u,-4.65,0.95,1.1,3.0)
    S(2.0,-5.75,2.2,1.05,2.95)
    s.win(((0.7,-5.75),(0.2,-4.65)),0.5,0.8,1.05,2.95,"rect")
    s.win(((3.8,-4.65),(3.3,-5.75)),0.5,0.8,1.05,2.95,"rect")
    W(-14.2,0,2.6,0.85,3.05,"door")
    W(-14.2,3.4,0.9,1.1,3.0)
    E(14.2,-1.8,1.05,0.35,2.75,"door")
    E(14.2,1.8,0.95,1.1,3.0)
    s.brackets(((-13.5,5.25),(13.5,5.25)),3.55,n=13)
    s.brackets(((13.5,-5.25),(-13.5,-5.25)),3.55,n=13)
    s.brackets(((-15.15,4.0),(-15.15,-4.0)),3.55,n=5)
    s.chimney(11.5,0,5.0,7.0,w=0.75,mat="wall")
    s.chimney(0,0,6.0,7.0,w=0.75,mat="wall")
    if stage<3: return s
    # Stage 3 materials/refinement: concrete foundation band, eave band,
    # corner boards, MEDICINE BOW sign boards (lettering abstracted).
    s.band(-14.2,14.2,-4.65,4.65,0,0.55,mat="trim",off=0.1)
    s.band(-14.2,14.2,-4.65,4.65,3.32,EAVE,mat="trim",off=0.12)
    for u,v in ((-14.2,-4.65),(-14.2,4.65),(14.2,-4.65),(14.2,4.65)):
        s.box(u-0.16,u+0.16,v-0.16,v+0.16,0,EAVE,"trim")
    s.box(-13.6,-8.4,5.5,5.72,3.95,4.62,"trim")
    s.box(-15.65,-15.43,-3.0,3.0,3.95,4.62,"trim")
    s.box(8.4,13.6,-5.72,-5.5,3.95,4.62,"trim")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Single-story depot; eave 3.7 m, hip ridge 6.3 m, chimneys 7.0 m estimated from photos/footprint height 4.46 m.")
if __name__=="__main__":
    (HERE/"rounds").mkdir(exist_ok=True)
    import shutil
    for st in (1,2):
        print(write_model(SPEC,build(st).B.g,HERE/"rounds",f"stage-{st}",stage=st,
            extras={"held":True,"heldReason":"pending-judge"}))
    print(write_model(SPEC,build(3).B.g,HERE,"candidate",stage=3,
        extras={"held":True,"heldReason":"pending-judge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-3.gltf")
