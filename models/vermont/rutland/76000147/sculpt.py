#!/usr/bin/env python3
"""Longfellow School (76000147), Rutland, Rutland County, VT.
Evidence: 1890 Longfellow School: 2.5-story machine-pressed brick, 70x50 ft, broad hipped slate roof with deck, massive chimneys, marble quoins/water table, Richardsonian arch entrance, center gable with octagonal wood bell tower, hipped dormers, projecting side/rear pavilions.
Match: Chosen ab7a5067 score 103.7, dist 0.0m, area 722m2, named 'Longfellow Administration Building'; evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.55 'Longfellow Administration Building'"]. Rejected neighbours: 6ec0b043 (13, 27m), 04fe078c (11, 29m).
Footprint problem: merged footprint includes side/rear pavilions; modelled as main block + pavilion rhythm
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 107 deg
(long axis of footprint), front facade on S side. Explicit dimensions
from evidence; rounds stage-1 massing, stage-2 identity/openings,
stage-3 candidate judged HELD; stage-5 fix round applied (pending independent re-judge, no self-score).Stage-5 fix (judge HELD, pending re-judge): Bell tower moved from the rear to the front centre (it was modelled on the back elevation) and rebuilt as the centre gable with octagonal tower, arched belfry openings and conical cap; Richardsonian arch entrance built under it with steps, projecting front pavilions with hip roofs, marble quoins/water table, massive brick chimneys, front dormers and tall regular arched sash; glazing darkened (accent was marble-white) and brick darkened."""
import math, sys
from pathlib import Path
REF="76000147"; NAME='Longfellow School'; GERS="ab7a5067-5267-4a43-9d4f-97b1de87efbf"
ANG=107; EAVE=8.6; TOTAL=12.8; FRONT="S"
WALL=[0.47, 0.22, 0.16, 1]; ROOF=[0.3, 0.33, 0.38, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-72.9777995117647, 43.60869187647059)
FOOTPRINTS=[{'gersId': 'ab7a5067-5267-4a43-9d4f-97b1de87efbf', 'version': 1, 'outline': [[-72.9778498, 43.6088069], [-72.9779763, 43.6087796], [-72.9779501, 43.608716], [-72.9779413, 43.6086946], [-72.9779482, 43.6086931], [-72.9779213, 43.6086276], [-72.9779068, 43.6086307], [-72.9778709, 43.6085434], [-72.9777439, 43.6085708], [-72.977734, 43.6085468], [-72.9776094, 43.6085737], [-72.9776437, 43.6086571], [-72.9775936, 43.6086679], [-72.9776431, 43.6087881], [-72.9776841, 43.6087792], [-72.9777167, 43.6088585], [-72.9778585, 43.6088279], [-72.9778498, 43.6088069]]}]
U0,U1,V0,V1=(-16.97, 15.77, -15.17, 11.46)  # footprint bounds in frame (m)
BANDS=[(1.4, 3.6), (5.0, 7.2)]; BAYS_FRONT=9; BAYS_SIDE=5; KIND="arch"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000120000009cd95317953e52c0218a6e62edcd4540d630e829973e52c0693c6c7deccd4540ad2704bc963e52c0a646e867eacd4540183a1b97963e52c03b2064b4e9cd4540a70b0cb4963e52c083e6cea7e9cd4540f5633843963e52c0b3b85a82e7cd45404e226706963e52c0b9eb5b9ce7cd454072cdd36f953e52c02c9908c0e4cd45404397265b933e52c079a6e1a5e5cd4540fc8ba031933e52c0f00a8edce4cd4540c8500427913e52c0555a35bee5cd4540fda8e1b6913e52c0367dd179e8cd4540da31bfe4903e52c000506ad4e8cd45403e6a5db4913e52c0d4d8b9c4eccd45406ed45460923e52c0163e117aeccd454032d010e9923e52c020b24813efcd45406667d13b953e52c039b29712eecd45409cd95317953e52c0218a6e62edcd4540",-72.9777995117647,43.60869187647059)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    u0,u1,v0,v1=U0+0.12,U1-0.12,V0+0.12,V1-0.12
    uc,vc=(u0+u1)/2,(v0+v1)/2
    # ---- stage 1: footprint lock + massing
    s.walls(u0,u1,v0,v1,0,EAVE)
    s.roof_hip(u0,u1,v0,v1,EAVE,TOTAL,inset=min(u1-u0,v1-v0)*0.32)
    # tower massing (stage 1) + belfry openings (stage 2 in final)
    tu,tv=u0+(u1-u0)*0.5,v0+(v1-v0)*0.12  # stage-5: bell tower on front (S), was rear
    s.walls(tu-1.5,tu+1.5,tv-1.5,tv+1.5,0,12.2)
    s.band(tu-1.5,tu+1.5,tv-1.5,tv+1.5,11.7,12.2,mat='trim',off=0.1)
    s.cone(tu,tv,2.16,12.2,14.799999999999999,seg=8)
    s.win(((tu-1.5,tv+1.5),(tu+1.5,tv+1.5)),0.5,1.1,9.6,11.5,'arch')
    s.win(((tu+1.5,tv-1.5),(tu+1.5,tv+1.5)),0.5,1.1,9.6,11.5,'arch')


    # ---- stage 2: identity / openings / features
    segs={'N':((u0,v1),(u1,v1)),'S':((u1,v0),(u0,v0)),'E':((u1,v0),(u1,v1)),'W':((u0,v1),(u0,v0))}
    back={'N':'S','S':'N','E':'W','W':'E'}[FRONT]
    side_bays=BAYS_SIDE  # stage-5: documented front/side bay counts (were swapped on E/W fronts)
    front_bays=BAYS_FRONT
    for bi,(h0,h1) in enumerate(BANDS):
        for i in range(front_bays):
            t=(i+0.5)/front_bays
            if bi==0 and front_bays%2==1 and i==front_bays//2:  # single centre door (no twin doors on even-bay fronts)
                s.win(segs[FRONT],t,1.5,0.15,min(h1,2.9),'door')
            else:
                s.win(segs[FRONT],t,0.9,h0,h1,KIND)
        for i in range(front_bays):
            s.win(segs[back],(i+0.5)/front_bays,0.85,h0,h1,KIND)
        for sd in ('E','W') if FRONT in 'NS' else ('N','S'):
            for i in range(side_bays):
                s.win(segs[sd],(i+0.5)/side_bays,0.85,h0,h1,KIND)
    # ---- stage 3: materials / refinement
    s.band(u0,u1,v0,v1,0,0.65,mat='trim',off=0.07)  # foundation/water table
    s.band(u0,u1,v0,v1,EAVE-0.38,EAVE,mat='trim',off=0.1)  # cornice/entablature
    for i in range(2):  # dormers, front + rear slopes
        uu=u0+(u1-u0)*(i+0.5)/2
        if FRONT=='N': s.dormer(uu,v1-0.7,'N',EAVE+0.15,w=1.15,h=1.45)
        elif FRONT=='S': s.dormer(uu,v0+0.7,'S',EAVE+0.15,w=1.15,h=1.45)
        elif FRONT=='E': s.dormer(u1-0.7,vc+(i-(2-1)/2)*2.6,'E',EAVE+0.15,w=1.15,h=1.45)
        else: s.dormer(u0+0.7,vc+(i-(2-1)/2)*2.6,'W',EAVE+0.15,w=1.15,h=1.45)
    s.chimney(u0+(u1-u0)*0.5,v0+(v1-v0)*0.22,TOTAL-1.6,TOTAL+0.55,w=0.85,mat='accent')
    s.chimney(u0+(u1-u0)*0.5,v0+(v1-v0)*0.78,TOTAL-1.6,TOTAL+0.55,w=0.85,mat='accent')
    s.steps(segs[FRONT],0.5,w=2.6,top=0.75,n=4)
    fseg={'N':((u0,v1+0.08),(u1,v1+0.08)),'S':((u0,v0-0.08),(u1,v0-0.08)),'E':((u1+0.08,v0),(u1+0.08,v1)),'W':((u0-0.08,v0),(u0-0.08,v1))}[FRONT]
    # stage-5 fix: front centre gable + octagonal bell tower, arch entrance, pavilions
    s.roof_gable(uc-3.6,uc+3.6,v0-0.3,vc-1.0,EAVE-0.3,TOTAL+0.5,axis='v',gable='trim')
    s.win(((uc-1.7,v0-0.36),(uc+1.7,v0-0.36)),0.5,1.15,EAVE+0.7,TOTAL-0.5,'arch')
    s.cyl(uc,v0+0.9,2.05,EAVE-0.2,12.35,mat='wall',seg=8)  # octagonal bell tower
    for sg in (((uc-2.0,v0-1.22),(uc+2.0,v0-1.22)),((uc+2.12,v0-1.1),(uc+2.12,v0+2.9)),
               ((uc-2.12,v0-1.1),(uc-2.12,v0+2.9))):
        s.win(sg,0.5,1.2,9.75,11.85,'arch')
    s.cone(uc,v0+0.9,2.55,12.35,15.1,seg=8)
    s.cone(uc,v0+0.9,0.2,15.05,15.9,seg=8)
    s.win(fseg,0.5,2.3,0.2,3.9,'arch')  # Richardsonian arch entrance
    s.steps(((u0,v0-0.1),(u1,v0-0.1)),0.5,w=3.4,top=0.9,n=5)
    for cx in (u0+3.1,u1-3.1):  # projecting pavilions
        s.box(cx-2.9,cx+2.9,v0-1.25,v0+0.1,0,EAVE-0.4,mat='wall')
        s.roof_hip(cx-3.05,cx+3.05,v0-1.4,v0+0.4,EAVE-0.4,TOTAL-0.9,inset=1.6)
        for h0,h1 in BANDS: s.win(((cx-2.9,v0-1.33),(cx+2.9,v0-1.33)),0.5,1.1,h0,h1,'arch')
    for i in range(7):
        t=0.17+0.66*(i+0.5)/7
        for h0,h1 in BANDS:
            if not (i==3 and h0<3): s.win(fseg,t,1.0,h0,h1,'arch')
    for cx in (u0+0.3,u1-0.3):
        for k in range(7): s.box(cx-0.32,cx+0.32,v0-0.14,v0+0.04,0.8+k*1.05,1.35+k*1.05,mat='trim')
    s.band(u0,u1,v0,v1,0,1.0,mat='trim',off=0.11)  # marble water table
    for cx in (u0+(u1-u0)*0.3,u0+(u1-u0)*0.7): s.chimney(cx,vc,TOTAL-2.2,TOTAL+1.15,w=1.35,mat='wall')
    for i in range(4): s.dormer(u0+(u1-u0)*(i+0.5)/4,v0+0.75,'S',EAVE+0.1,w=1.25,h=1.55)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.6m/total 12.8m from documented stories/roof form in Section 7; Overture height 18.0 corroborates order of magnitude (towers/spires excluded there).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
