#!/usr/bin/env python3
"""C & M Garage (86000908), 204 S. Milton Rd., Flagstaff.
Evidence: Text not digitized; Photos PDF = inventory form + photo viewed: C&M Garage 1926, Commercial, 1.5 stories, 40x80 ft, wood frame, pressed-metal wall sheathing/surfaces, concrete foundation, gable roof corrugated metal, exposed rafters and stepped parapet, 1/1 double-hung wood windows, central entry and open bays on north, metal addition at north. Photo: long low garage, stepped parapet sign tower at east end lettered C&M, large open service bays, flat canopy over forecourt.
MATCH: GERS dbe02343-2d3e-4ed2-88b1-4a06a2441527 v2 score 37.9 dist 2.1m area 340.3m2; see README match decision. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: front (+v) azimuth 345deg, modelled block 24.0x12.2m (documented 80x40ft) centred at (OU,OV)=(0.0,-1.0) in footprint frame; openings on modelled walls only.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="86000908"; NAME="C & M Garage"; GERS="dbe02343-2d3e-4ed2-88b1-4a06a2441527"
ANG=-345; EAVE=4.8; TOTAL=7.2; W=24.0; D=12.2; OU=0.0; OV=-1.0
WALL=[0.74, 0.7, 0.62, 1]; ROOF=[0.55, 0.56, 0.58, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="clapboard"  # pressed-metal seam courses
ANCHOR=(-111.6541721,35.19561318333333)
FOOTPRINTS=[
 {'gersId': 'dbe02343-2d3e-4ed2-88b1-4a06a2441527', 'version': 2, 'outline': [[-111.6542929, 35.1955397], [-111.6541144, 35.1954801], [-111.6540273, 35.1956543], [-111.6541682, 35.1957014], [-111.6541961, 35.1956455], [-111.6542337, 35.1956581], [-111.6542929, 35.1955397]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000052e053efdfe95bc0ea48e47107994140eef5a402dde95bc06842ee7d059941403c0c5295dbe95bc030e939330b99414053454ce4dde95bc0056454be0c994140edaa5159dee95bc0060e68e90a9941403b5c06f7dee95bc048591a530b99414052e053efdfe95bc0ea48e47107994140",-111.6541721,35.19561318333333)
T,_th=uv_transform(ANG)
U0=OU-W/2; U1=OU+W/2; V0=OV-D/2; V1=OV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))

def panel_walls(s,u0,u1,v0,v1,h0,h1,mat='wall'):
    # panelized walls (~1.8m panels) vs painter-sort shards on single quads
    for a,b in [((u0,v1),(u1,v1)),((u1,v0),(u0,v0)),((u1,v0),(u1,v1)),((u0,v1),(u0,v0))]:
        n=max(1,int(max(abs(b[0]-a[0]),abs(b[1]-a[1]))/1.8)+1)
        for i in range(n):
            s.seg((a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n),(a[0]+(b[0]-a[0])*(i+1)/n,a[1]+(b[1]-a[1])*(i+1)/n),h0,h1,mat)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8)
    # Stage 1: footprint lock + massing
    panel_walls(s,U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.4)
    s.walls(U1-4.2,U1,V1-3.5,V1+1.2,0,7.4)
    # Stage 2: openings on modelled walls
    s.win(F,0.40,1.4,0.2,2.8,'door')
    s.win(F,0.16,4.4,0.05,3.6,'rect')  # large open service bays (dark)
    s.win(F,0.62,4.4,0.05,3.6,'rect')
    for _cu in (U0+W*0.16,U0+W*0.62):
        for _h in (0.95,1.85,2.75):  # bay door slats
            s.box(_cu-2.2,_cu+2.2,V1,V1+0.14,_h,_h+0.1,mat='trim')
    s.win(Lf,0.3,1.1,1.2,3.0,'rect')
    s.win(Lf,0.65,1.1,1.2,3.0,'rect')
    s.win(Rt,0.35,1.1,1.2,3.0,'rect')
    s.win(Rt,0.7,1.1,1.2,3.0,'rect')
    s.win(Bk,0.25,1.1,1.2,3.0,'rect')
    s.win(Bk,0.5,1.1,1.2,3.0,'rect')
    s.win(Bk,0.75,1.1,1.2,3.0,'rect')
    # Refinement + stage-5 fix (az6-1): documented features, dark-glass regular panes
    s.box(U1-4.2,U1,V1+1.2,V1+1.45,7.4,8.15,mat='trim')
    s.box(U1-3.4,U1-0.8,V1+1.2,V1+1.5,5.6,7.2,mat='trim')  # sign panel, no lettering
    s.box(U1-4.2,U1-3.3,V1+1.2,V1+1.45,7.4,7.85,mat='trim')  # stepped parapet
    s.box(U0,U1-4.2,V1,V1+3.8,3.8,4.08,mat='roof')  # flat forecourt canopy on front (+v)
    s.box(U0,U1-4.2,V1+3.65,V1+3.9,3.55,4.1,mat='trim')  # canopy fascia
    for du in (-11.0,-6.0,-1.0,4.0,7.2):
        s.column(OU+du,V1+3.55,0,3.8,0.1)
    s.band(U0,U1,V0,V1,4.5,4.8,mat='trim',off=0.08)
    s.brackets(F,4.75,n=12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.8m/total 7.2m from documented stories/form + photo proportion; Overture height 4.6959919929504395 not used directly.",photo_credit="NRHP nomination/inventory evidence; see README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
