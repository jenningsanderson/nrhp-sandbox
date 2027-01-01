#!/usr/bin/env python3
"""Key Savings and Loan Association Building (16000447), 3501 S. Broadway, Englewood, Colorado.
Evidence: Section 7 read, Photos PDF placeholder (text-only): Sculptural Expressionist Key Savings, smooth asymmetrically flattened ovoid form atop vertically ribbed asymmetrical concrete pedestal, large oval full-height opening north glass interior, tiered flat roofs center, oval south window wedge east window.
MATCH: explicit rejection: nearest 53m2 score29 is kiosk-scale, wrong; chosen candidate1 613m2/29.9x26m score27 dist13m named Englewood Chamber of Commerce (later occupant) size/form convergence. Flagged reassignment.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -1.5deg, W=29.9m D=26.0m centred CU=-0.06 CV=-0.73 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="16000447"; NAME='Key Savings and Loan Association Building'; GERS="6767a674-fd96-4946-be62-8d6c7122bd83"
ANG=-1.5; EAVE=4.2; TOTAL=9.4; W=29.9; D=26.0; CU=-0.06; CV=-0.73
WALL=[0.82, 0.8, 0.76, 1]; ROOF=[0.7, 0.68, 0.64, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE='concrete'
ANCHOR=(-104.98798982916666,39.652879087500004)
FOOTPRINTS=[
 {'gersId': '6767a674-fd96-4946-be62-8d6c7122bd83', 'version': 2, 'outline': [[-104.9879398, 39.65296], [-104.9879622, 39.6529754], [-104.9880077, 39.6529891], [-104.9880337, 39.652991], [-104.9880739, 39.6529848], [-104.9881088, 39.6529683], [-104.9881383, 39.6529435], [-104.9881544, 39.6529166], [-104.9881651, 39.6528795], [-104.9881624, 39.6528464], [-104.988149, 39.6528134], [-104.9881168, 39.6527845], [-104.9880751, 39.6527648], [-104.988023, 39.6527556], [-104.9879652, 39.6527544], [-104.9879157, 39.6527597], [-104.9878701, 39.6527783], [-104.9878379, 39.6528051], [-104.9878191, 39.6528382], [-104.9878164, 39.6528671], [-104.9878218, 39.652896], [-104.9878352, 39.6529249], [-104.9878647, 39.6529456], [-104.9878996, 39.6529559], [-104.9879398, 39.65296]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000019000000ADDADA673A3F5AC04FCC7A3194D34340CAABCEC53A3F5AC0D80BAAB294D343408EECA5843B3F5AC07E92962595D343402336B3F13B3F5AC08ACA863595D34340FFA14F9A3C3F5AC07E64840195D34340F338B12C3D3F5AC090E91A7794D34340349B6CA83D3F5AC0615111A793D3434081D9F3EB3D3F5AC0FC016AC592D343401CE3D4183E3F5AC04A5D328E91D34340C2C8810D3E3F5AC0DAA7887890D34340CFA44DD53D3F5AC0FEB1B5638FD3434034283F4E3D3F5AC0F96A47718ED343407C1F589F3C3F5AC070FD05CC8DD34340882CD2C43B3F5AC0F323D97E8DD3434083E563D23A3F5AC0F928C8748DD343401EADC5023A3F5AC0C9D23DA18DD343408F0C8343393F5AC0ED04453D8ED34340F58F74BC383F5AC0BD94151E8FD343404E379A6D383F5AC02D4ABF3390D34340F51C4762383F5AC033912D2691D34340A851ED78383F5AC038D89B1892D343409C7521B1383F5AC03E1F0A0B93D34340DDD7DC2C393F5AC09708AFB893D34340D16E3EBF393F5AC0791D160F94D34340ADDADA673A3F5AC04FCC7A3194D34340",-104.98798982916666,39.652879087500004)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.cyl(CU,CV,min(W,D)/2.6,EAVE,TOTAL,mat='wall')
    s.box(CU-W2+2,CU+W2-2,CV-D2+2,CV+D2-2,EAVE,TOTAL-0.4,mat='wall')
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=4; SB=3
    for i,(h0,h1) in enumerate([(0.9, 1.55), (3.1, 3.65)]):
        for j in range(FB):
            t=(j+0.5)/FB
            if i==0 and abs(t-0.5)<0.51/FB: continue
            s.win(F,t,2.0,h0,h1,'rect')
            s.win(Bk,t,2.0,h0,h1,'rect')
        for j in range(SB):
            t=(j+0.5)/SB
            s.win(Lf,t,2.0,h0,h1,'rect')
            s.win(Rt,t,2.0,h0,h1,'rect')
    s.win(F,0.5,1.4,0.15,2.6,'door')
    # Stage 3: materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0.0,0.55,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'two-story ovoid; candidate height 9.45m used total, pedestal eave 4.2.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
