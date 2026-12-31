#!/usr/bin/env python3
"""Smith, Simeon, House (83003220), West Haven, Rutland County, VT.
Evidence: Simeon Smith House: Federal clapboard I-house 2.5 stories, 42x22 ft, 5-bay south front, slate shallow gable roof, elaborate entrance surround, 2/2 sash louvered shutters, 18x26 ft 1.5-story wing at NW, shed lean-to across north rear.
Match: Chosen 585c5d32 score 38.0, dist 2.0m, area 203m2; evidence ['dist 2.0m']. Rejected neighbours: 05e73784 (0, 150m), 0f5b002b (0, 135m).
Footprint problem: wing/lean-to merged in footprint outline
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 171 deg
(long axis of footprint), front facade on S side. Explicit dimensions
from evidence; rounds stage-1 massing, stage-2 identity/openings, stage-3 candidate judged HELD; stage-5 fix round applied (pending independent re-judge, no self-score).Stage-5 fix (judge HELD, pending re-judge): Invented front porch removed; elaborate Federal entrance surround built at the centre of the five-bay south front (pilasters, entablature, fanlight arch over the door); main I-house fenestration confined to the central documented block with partition strips, a lower 1.5-story wing roof at one end and a shed lean-to roof strip across the rear, so wing/lean-to read separately from the 42x22 ft main house; regular narrower 2/2 sash.
"""
import math, sys
from pathlib import Path
REF="83003220"; NAME='Smith, Simeon, House'; GERS="585c5d32-1e6d-472c-aeff-8cc44fea0b5e"
ANG=171; EAVE=6.2; TOTAL=9.4; FRONT="S"
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.32, 0.34, 0.38, 1]; ACCENT=[0.25, 0.25, 0.27, 1]; TEXTURE="clapboard"
ANCHOR=(-73.2995114, 43.6364183)
FOOTPRINTS=[{'gersId': '585c5d32-1e6d-472c-aeff-8cc44fea0b5e', 'version': 1, 'outline': [[-73.2993694, 43.6363598], [-73.2993504, 43.6364518], [-73.2996284, 43.6364828], [-73.2996404, 43.6364238], [-73.2995364, 43.6364128], [-73.2995434, 43.6363788], [-73.2993694, 43.6363598]]}]
U0,U1,V0,V1=(-12.31, 10.43, -5.69, 4.72)  # footprint bounds in frame (m)
BANDS=[(1.0, 2.8), (3.9, 5.7)]; BAYS_FRONT=5; BAYS_SIDE=2; KIND="rect"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000007000000159b45de285352c09bbee83c74d14540d982948e285352c07c3da94077d14540fbbc981c2d5352c0b73bb54478d14540dda3ed4e2d5352c0b2b2c75576d145408a7db89a2b5352c0be6081f975d14540e4ae14b82b5352c012ef4adc74d14540159b45de285352c09bbee83c74d14540",-73.2995114,43.6364183)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    u0,u1,v0,v1=U0+0.12,U1-0.12,V0+0.12,V1-0.12
    uc,vc=(u0+u1)/2,(v0+v1)/2
    # massing (footprint-rooted)
    s.walls(u0,u1,v0,v1,0,EAVE)
    s.roof_gable(u0,u1,v0,v1,EAVE,TOTAL,axis='u')


    # no front porch (invented porch removed stage-5; entrance surround below)
    # openings / identity features
    segs={'N':((uc-6.4,v1),(uc+6.4,v1)),'S':((uc+6.4,v0),(uc-6.4,v0)),'E':((uc+6.4,v0),(uc+6.4,v1)),'W':((uc-6.4,v1),(uc-6.4,v0))}  # main I-house only
    back={'N':'S','S':'N','E':'W','W':'E'}[FRONT]
    side_bays=BAYS_SIDE  # stage-5: documented front/side bay counts (were swapped on E/W fronts)
    front_bays=BAYS_FRONT
    for bi,(h0,h1) in enumerate(BANDS):
        for i in range(front_bays):
            t=(i+0.5)/front_bays
            if bi==0 and front_bays%2==1 and i==front_bays//2:  # single centre door
                s.win(segs[FRONT],t,1.5,0.15,min(h1,2.9),'door')
            else:
                s.win(segs[FRONT],t,0.9,h0,h1,KIND)
        for i in range(front_bays):
            s.win(segs[back],(i+0.5)/front_bays,0.85,h0,h1,KIND)
        for sd in ('E','W') if FRONT in 'NS' else ('N','S'):
            for i in range(side_bays):
                s.win(segs[sd],(i+0.5)/side_bays,0.85,h0,h1,KIND)
    for h0,h1 in BANDS:  # louvered shutters, front rhythm
        for i in range(front_bays):
            t=(i+0.5)/front_bays; a,b=segs[FRONT]; Lseg=math.hypot(b[0]-a[0],b[1]-a[1])
            for dt in (-0.85/Lseg,0.85/Lseg): s.win(segs[FRONT],t+dt,0.42,h0,h1,'rect',mat='accent')
    # materials / refinement
    s.band(u0,u1,v0,v1,0,0.65,mat='accent',off=0.07)  # foundation/water table
    s.band(u0,u1,v0,v1,EAVE-0.38,EAVE,mat='trim',off=0.1)  # cornice/entablature
    s.chimney(u0+(u1-u0)*0.18,v0+(v1-v0)*0.5,TOTAL-1.6,TOTAL+0.55,w=0.85,mat='accent')
    s.chimney(u0+(u1-u0)*0.82,v0+(v1-v0)*0.5,TOTAL-1.6,TOTAL+0.55,w=0.85,mat='accent')
    s.steps(segs[FRONT],0.5,w=2.6,top=0.75,n=4)

    # stage-5 fix: elaborate entrance surround, wing/lean-to partition
    s.win(segs['S'],0.5,1.25,0.12,2.75,'door')
    s.win(segs['S'],0.5,1.25,2.8,3.55,'arch')  # fanlight
    for du in (-0.95,0.95): s.box(uc+du-0.16,uc+du+0.16,v0-0.24,v0+0.02,0,3.65,mat='trim')
    s.box(uc-1.35,uc+1.35,v0-0.3,v0+0.02,3.65,4.0,mat='trim')  # entablature
    s.steps(segs['S'],0.5,w=2.2,top=0.55,n=3)
    for uu in (uc-6.4,uc+6.4):
        s.box(uu-0.14,uu+0.14,v0-0.06,v1+0.06,0,EAVE,mat='trim')
    s.roof_gable(u0,uc-6.4,v0,v1,4.6,6.6,axis='u')  # 1.5-story wing roof
    s.roof_shed_v(uc-6.4,uc+6.4,v1-2.4,v1+0.35,5.9,3.7)  # rear lean-to shed roof
    for i in range(2):  # wing sash, front
        uu=u0+(uc-6.4-u0)*(i+0.5)/2
        s.win(((uu+1.2,v0),(uu-1.2,v0)),0.5,0.85,1.1,2.7,'rect')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.2m/total 9.4m from documented stories/roof form in Section 7; Overture height 8.7 corroborates order of magnitude (towers/spires excluded there).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
