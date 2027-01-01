#!/usr/bin/env python3
"""Two Buttes Gymnasium (09001119), 5th and C Sts., Two Buttes, Colorado.
Evidence: Section7 (photos embedded): WPA stone gym 60x130ft flat roof parapet castellated corners stepped E/W, single-story balcony, east vestibule 16x40ft castellated segmental-arch entry WPA1936 shield, segmental-arch windows keystones paired sash, plaques.
MATCH: score115 point-in+name; footprint 44.4x17.9 vs text 39.6x18.3.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0.5deg, W=39.6m D=18.3m centred CU=-8.66 CV=-0.01 (footprint extents); front facade E side.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="09001119"; NAME='Two Buttes Gymnasium'; GERS="a960ecb2-687a-4638-8760-376005d58556"
ANG=0.5; EAVE=6.4; TOTAL=7.4; W=39.6; D=18.3; CU=-8.66; CV=-0.01
WALL=[0.76, 0.68, 0.56, 1]; ROOF=[0.4, 0.37, 0.34, 1]; ACCENT=[0.66, 0.58, 0.46, 1]; TEXTURE="stone"
ANCHOR=(-102.3990271,37.5601452625)
FOOTPRINTS=[
 {'gersId': 'a960ecb2-687a-4638-8760-376005d58556', 'version': 2, 'outline': [[-102.3989299, 37.5602269], [-102.3993778, 37.5602237], [-102.3993759, 37.5600615], [-102.398928, 37.5600648], [-102.3989283, 37.5600919], [-102.398873, 37.5600923], [-102.3988743, 37.5602007], [-102.3989296, 37.5602003], [-102.3989299, 37.5602269]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000061794611889959c074ebda83b5c74240e66fe7678f9959c0d9f80269b5c74240e053ef5f8f9959c0d61f6118b0c742405b5d4e09889959c005d20f34b0c74240ba7c900a889959c094a06417b1c7424079909e22879959c0e79ebf1ab1c74240c16d1228879959c021d912a8b4c74240025a0410889959c0cddab7a4b4c7424061794611889959c074ebda83b5c74240",-102.3990271,37.5601452625)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((W2+CU,-D2+CV),(W2+CU,D2+CV)); Bk=((-W2+CU,D2+CV),(-W2+CU,-D2+CV)); Lf=((-W2+CU,-D2+CV),(W2+CU,-D2+CV)); Rt=((W2+CU,D2+CV),(-W2+CU,D2+CV))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.box(CU-W2,CU+W2,CV-D2,CV+D2,EAVE-0.15,EAVE,mat='roof')
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,EAVE-0.55,EAVE,mat='trim',off=0.12)
    s.walls(CU+W2,CU+W2+4.9,CV-6.1,CV+6.1,0,5.8)
    s.box(CU+W2,CU+W2+5.2,CV-6.5,CV+6.5,5.8,6.3,mat='trim')
    # STAGE2 openings/features
    s.win(F,0.5,3.0,0.5,4.2,'arch')
    for t in (0.18,0.82):
        s.win(F,t,1.5,1.8,4.4,'arch')
    for seg in (Lf,Rt):
        for t in (0.18,0.38,0.58,0.78):
            s.win(seg,t,1.9,1.7,4.3,'arch'); s.win(seg,t,1.5,4.7,6.0)
    for t in (0.3,0.7):
        s.win(Bk,t,1.6,1.8,4.3,'arch')
    # STAGE3 materials/refinement
    for (u,v) in ((CU-W2,CV-D2),(CU-W2,CV+D2),(CU+W2,CV-D2),(CU+W2,CV+D2)):
        s.box(u-0.8,u+0.8,v-0.8,v+0.8,6.4,7.9,mat='wall')
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,5.95,6.4,mat='trim',off=0.12)
    s.steps(F,0.5,w=4.4,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4m/total 7.4m parapet; Overture 5.36m low.',photo_credit="NRHP nomination Photos/Text PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
