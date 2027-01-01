#!/usr/bin/env python3
"""Smith, William, House (85002565), 412 Oswego Ct., Aurora, Colorado.
Evidence: Nomination + Photo 1 viewed: 1910 Foursquare square plan hipped roof broad bracketed eaves, two-story side bay, hipped porch square posts pedimented entrance fishscale shingles, 1/1 sash stone sills brick belt, stained glass, two external brick chimneys, rear addition.
MATCH: score39 dist1m margin4; 376m2 oversize incl porch/addition flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -53.5deg, W=26.9m D=21.9m centred CU=-0.63 CV=-1.07 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="85002565"; NAME='Smith, William, House'; GERS="7dbd1069-812a-4447-987f-9fbc0e9f7744"
ANG=-53.5; EAVE=6.8; TOTAL=9.8; W=26.9; D=21.9; CU=-0.63; CV=-1.07
WALL=[0.52, 0.38, 0.3, 1]; ROOF=[0.36, 0.32, 0.3, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE='brick'
ANCHOR=(-104.84989181,39.72146825)
FOOTPRINTS=[
 {'gersId': '7dbd1069-812a-4447-987f-9fbc0e9f7744', 'version': 2, 'outline': [[-104.8497471, 39.721407], [-104.8498113, 39.7214743], [-104.849774, 39.7214955], [-104.8498965, 39.7216237], [-104.8499772, 39.7215778], [-104.8499184, 39.7215161], [-104.8500442, 39.7214445], [-104.8499819, 39.7213793], [-104.8499165, 39.7214165], [-104.849851, 39.7213478], [-104.8497471, 39.721407]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000B000000BC17A94162365AC0800D881057DC43405C51EF4E63365AC0C6B3154559DC43406EBF7CB262365AC0085BECF659DC4340081F4AB464365AC05FC2572A5EDC43401F16C50666365AC083424EA95CDC43403211251065365AC0CC84BAA35ADC4340E3C9C91F67365AC085B01A4B58DC434049AC7B1A66365AC075C12A2856DC43402CF52C0865365AC0BB25396057DC434044DE72F563365AC05105ED1F55DC4340BC17A94162365AC0800D881057DC4340",-104.84989181,39.72146825)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_hip(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,4.5,over=0.4)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=3; SB=3
    for i,(h0,h1) in enumerate([(0.9, 2.85), (4.4, 6.25)]):
        for j in range(FB):
            t=(j+0.5)/FB
            if i==0 and abs(t-0.5)<0.51/FB: continue
            s.win(F,t,1.05,h0,h1,'rect')
            s.win(Bk,t,1.05,h0,h1,'rect')
        for j in range(SB):
            t=(j+0.5)/SB
            s.win(Lf,t,1.05,h0,h1,'rect')
            s.win(Rt,t,1.05,h0,h1,'rect')
    s.win(F,0.5,1.4,0.15,2.6,'door')
    # Stage 3: materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0.0,0.55,mat='trim',off=0.07)
    s.box(CU-W2+1,CU+W2-1,CV+D2,CV+D2+2.6,3.2,3.5,mat='roof')
    for u in (CU-W2+1.6,CU+W2-1.6): s.column(u,CV+D2+2.3,0.5,3.2,0.16)
    s.chimney(CU-W2+0.6,CV,5.5,10.4,0.75); s.chimney(CU+W2-0.6,CV,5.5,10.4,0.75)
    s.steps(F,0.5,w=2.4,top=0.55,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Overture 4.81m below eave; form-based.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
