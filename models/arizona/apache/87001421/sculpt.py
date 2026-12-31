#!/usr/bin/env python3
"""Painted Desert Inn (87001421), Off US 40, Petrified Forest National Park.
Evidence: Painted Desert Inn (NHL): Pueblo Revival plastered stone/adobe, walls 2+ ft thick, multiple flat parapeted roofs at varied heights, projecting peeled-log vigas and canales, paired wood casements, covered porch/deck levels, rectangular clerestory penthouse over skylight, short chimneys, rounded wall edges, buttresses. Photo viewed: stepped parapeted masses, viga rows, porch. Duplicate listing 75000217 is same building/footprint, not separately sculpted.
MATCH: exact-name candidate, score 25.0 (name-sim 1.00), dist 180.1 m from NHL point, area 653.1 m2; same GERS is top candidate for 75000217 (score 55.0, polygon-overlap) confirming identity. Identity high; duplicate-GERS with 75000217 flagged, model placed under NHL ref only.
Frame: u width 35.3 m at 71.2 deg, v depth 13.1 m, centre offset (-3.8,5.5) from footprint anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="87001421"; NAME="Painted Desert Inn"; GERS="58e6c79d-ed3f-4d21-a3bf-ac99801031e8"
ANG=71.2; EAVE=4.6; TOTAL=6.8; W=35.3; D=13.1; OU=-3.8; OV=5.5
WALL=[0.82, 0.62, 0.52, 1]; ROOF=[0.62, 0.52, 0.44, 1]; ACCENT=[0.38, 0.26, 0.18, 1]; TEXTURE="stucco"  # stage-5 : pink earth-toned stucco (was tan)
ANCHOR=(-109.78878669,35.08385148)
FOOTPRINTS=[
 {'gersId': '58e6c79d-ed3f-4d21-a3bf-ac99801031e8', 'version': 2, 'outline': [[-109.7888165, 35.0839919], [-109.7888632, 35.0840049], [-109.7889882, 35.0837025], [-109.7888513, 35.0836647], [-109.7888367, 35.0836999], [-109.7888104, 35.0837635], [-109.7887648, 35.0837508], [-109.7887458, 35.0837966], [-109.7886925, 35.0837818], [-109.7886682, 35.0838405], [-109.7886338, 35.0839238], [-109.7887794, 35.0839641], [-109.7887596, 35.0840118], [-109.7888033, 35.0840239], [-109.7888165, 35.0839919]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f000000e48233f87b725bc080d01f3fc08a4140254113bc7c725bc0141a2dacc08a414084fb5cc87e725bc0f60b76c3b68a41400eba298a7c725bc0322a5f86b58a41409d18ed4c7c725bc0d896a6adb68a4140a9af9dde7b725bc09c8c2ac3b88a41401a0f5b1f7b725bc0c581a158b88a4140dff6a9cf7a725bc00c42d4d8b98a41406e861bf079725bc00080ad5cb98a41404b992f8a79725bc047ca1649bb8a41404be1e6f978725bc0932ddc03be8a41408bb0975c7b725bc0e0c4eb55bf8a4140fd998b097b725bc032bd0ee6c08a4140851ed6c07b725bc08b4a8f4bc18a4140e48233f87b725bc080d01f3fc08a4140",-109.78878669,35.08385148)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((OU-W2,OV+D2),(OU+W2,OV+D2)); Bk=((OU+W2,OV-D2),(OU-W2,OV-D2))
Lf=((OU-W2,OV-D2),(OU-W2,OV+D2)); Rt=((OU+W2,OV+D2),(OU+W2,OV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5 fix: irregular multi-level plan following the stepped footprint
    # outline in uv (south edge steps -1.1 -> -5.5 -> -10.6 eastward, NE notch
    # protrusion), instead of a long rectangle with two lower wings.
    # (u0,u1,v0,v1,height) masses at varied parapet heights:
    masses=[(-21.4,-9.9,-1.1,12.1,4.0),   # west block
            (-9.9,-4.5,-5.5,12.1,4.6),    # centre block (tallest)
            (-4.5,12.1,-10.6,12.1,4.3),   # east block, deepest southward step
            (12.0,17.6,3.4,7.6,3.7)]      # NE protrusion
    for u0,u1,v0,v1,h in masses:
        s.walls(u0,u1,v0,v1,0,h)
        s.box(u0-0.2,u1+0.2,v0-0.2,v1+0.2,h,h+0.4,mat='wall')  # parapet cap
    s.walls(-7.0,2.0,1.0,7.0,4.6,6.5)     # clerestory penthouse over skylight
    s.box(-7.2,2.2,0.8,7.2,6.5,6.8,mat='wall')
    # Stage 2: paired wood casements (documented), not a uniform single row
    def paired(seg,ts):
        L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1])
        for t in ts:
            s.win(seg,t-0.4/L,0.62,1.25,3.0); s.win(seg,t+0.4/L,0.62,1.25,3.0)
    paired(((-21.4,-1.1),(-9.9,-1.1)),(0.25,0.55,0.85))       # west south
    paired(((-4.5,-10.6),(12.1,-10.6)),(0.15,0.38,0.62,0.85)) # east south
    paired(((12.1,12.1),(-21.4,12.1)),(0.15,0.35,0.55,0.75,0.92))  # north
    paired(((12.1,-10.6),(12.1,3.4)),(0.3,0.65))              # east side
    s.win(((-9.9,-5.5),(-4.5,-5.5)),0.5,1.8,0.15,3.0,'door')  # centre entrance
    for t in (0.25,0.5,0.75): s.win(((-7.0,1.0),(2.0,1.0)),t,1.5,5.2,6.3)
    # Stage 3: vigas + canales on stepped south faces, terrace, buttresses, porch
    for u0,u1,v0,h in ((-21.4,-9.9,-1.1,4.0),(-9.9,-4.5,-5.5,4.6),(-4.5,12.1,-10.6,4.3)):
        n=max(2,int((u1-u0)/2.65))
        for i in range(n):
            u=u0+1.3+i*(u1-u0-2.6)/max(1,n-1)
            s.box(u-0.16,u+0.16,v0-0.75,v0+0.1,h-0.65,h-0.33,mat='accent')  # viga ends
        for u in (u0+2.0,(u0+u1)/2,u1-2.0):
            s.box(u-0.14,u+0.14,v0-0.95,v0+0.1,h-0.25,h-0.02,mat='accent')  # canales
    # flagstone terrace in the centre notch, low defining wall (documented terraces)
    s.box(-9.9,-4.5,-7.6,-5.5,0,0.18,mat='trim')
    s.box(-9.9,-4.5,-7.75,-7.55,0,0.95,mat='wall')
    s.box(-9.9,-9.7,-7.6,-5.5,0,0.95,mat='wall')
    # buttresses on east block south wall + SE corner
    for u in (-3.5,3.5,11.2):
        s.box(u-0.55,u+0.55,-11.5,-10.6,0,3.4,mat='wall')
        s.box(u-0.4,u+0.4,-11.3,-10.6,3.4,4.3,mat='wall')
    # covered porch along centre south face, over the terrace
    s.box(-9.5,-4.9,-7.3,-5.5,3.05,3.22,mat='accent')
    for du in (-9.2,-7.2,-5.2): s.column(du,-7.1,0.18,3.05,0.13,mat='accent')
    s.chimney(-13,6,4.4,5.6,0.7); s.chimney(7,0,4.7,5.8,0.7)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6 m/total 6.8 m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
