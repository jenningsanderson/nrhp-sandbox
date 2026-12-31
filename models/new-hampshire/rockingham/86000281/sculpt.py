#!/usr/bin/env python3
"""Young, Gen. Mason J., House (86000281), 4 Young Rd., Londonderry.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (text+photos). 1802 William Boyd/Young connected farm: 2-story rectangular wood-frame clapboard house ~30x40ft granite foundation asphalt gable central brick chimney ridge, south 5-bay facade central door gable portico Tuscan columns, 6/6 windows moulded caps/classical cornice, west 2 windows/floor east 3 deep porch, attic 12/6 gable windows; north 2-story wing 15x25ft, woodsheds, 1.5-story carriage house 40x23ft, dairy barn 60x35ft clapboard/asphalt double doors transoms, hen house. Photo south front viewed.
MATCH: Chosen 1cbd171d 675m2 dist13m score27 nearest, outline is connected house-wing-shed-carriage-barn complex north of Young Rd point; no other candidate within 210m. Assumptive identity_held (<=25m, road/address convergence, complex merged).
Frame: u width 30m at -34.9deg, v depth 71m. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="86000281"; NAME="Young, Gen. Mason J., House"; GERS="1cbd171d-f734-4e03-bda8-e879b7d198c7"
ANG=-34.9; EAVE=6; TOTAL=8.5; W=30; D=71
WALL=[0.9, 0.88, 0.82, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.24, 0.22, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-71.365132215, 42.845034165)
FOOTPRINTS=[{'gersId': '1cbd171d-f734-4e03-bda8-e879b7d198c7', 'version': 1, 'outline': [[-71.3651847, 42.8449712], [-71.3651986, 42.8450197], [-71.3650339, 42.8451911], [-71.3649352, 42.8451402], [-71.3647921, 42.8452891], [-71.3649031, 42.8453464], [-71.3650215, 42.8452232], [-71.3650915, 42.8452593], [-71.3652028, 42.8451435], [-71.3651658, 42.8451244], [-71.3652596, 42.8450268], [-71.3652409, 42.8449614], [-71.3652562, 42.8449591], [-71.3652301, 42.8448675], [-71.3653155, 42.8448544], [-71.3652887, 42.8447608], [-71.3650909, 42.8447911], [-71.3651197, 42.8448922], [-71.3651446, 42.8448883], [-71.3651689, 42.8449736], [-71.3651847, 42.8449712]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000015000000f9dfa52f5fd751c0ec072b04286c4540e1e2f2695fd751c0e5fc039b296c45409b9b25b75cd751c065afd2382f6c4540314a2b195bd751c078c4d78d2d6c4540b5d5f6c058d751c02815e86e326c4540612d88925ad751c04ae5924f346c45408f3523835cd751c005e91846306c45400c23bda85dd751c0e711ed74316c4540179a907b5fd751c0a77686a92d6c4540882760e05ed751c09c864d092d6c45403423cd6960d751c02c1f93d6296c4540582a5e1b60d751c0f2b0f5b1276c4540526a8a5b60d751c0927aaa9e276c4540f3c011ee5fd751c005fa449e246c4540334e435461d751c0dcf06030246c45404b06dbe360d751c0ae78341f216c45404de438a65dd751c0d739611d226c454005a8041f5ed751c09fd2776d256c4540e7d374875ed751c0f3a2c04c256c45400bc160ed5ed751c0e0fd4c18286c4540f9dfa52f5fd751c0ec072b04286c4540",-71.365132215,42.845034165)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-5: house re-axed onto its diagonal southern footprint lobe
    # (corners from outline); barn/carriage clipped to their lobes.
    A,Bb,D,E=(6.8,-32.1),(18.1,-20.1),(10.4,-12.9),(-0.9,-24.9)  # house 5-bay front A-Bb
    s.prism([A,Bb,D,E],0,EAVE,mat='wall')
    R1,R2=(2.95,-28.5),(14.25,-16.5)  # ridge parallel to front
    s.B.roof_quad('roof',(s.T(*A),EAVE),(s.T(*Bb),EAVE),(s.T(*R2),TOTAL),(s.T(*R1),TOTAL))
    s.B.roof_quad('roof',(s.T(*D),EAVE),(s.T(*E),EAVE),(s.T(*R1),TOTAL),(s.T(*R2),TOTAL))
    s.B.g.triangle('wall',P(s.T(*A),EAVE),P(s.T(*E),EAVE),P(s.T(*R1),TOTAL))
    s.B.g.triangle('wall',P(s.T(*Bb),EAVE),P(s.T(*D),EAVE),P(s.T(*R2),TOTAL))
    s.walls(0.5,6.5,-13,7,0,5.6); s.roof_gable(0.5,6.5,-13,7,5.6,7.8,axis='v',over=0.35)  # north wing, clipped
    s.walls(-8,0.5,-7,7,0,4.2); s.roof_shed_v(-8,0.5,-7,7,3.8,4.8,over=0.3)  # sheds
    s.walls(-11.5,-4.0,7,22.3,0,4.6); s.roof_gable(-11.5,-4.0,7,22.3,4.6,6.6,axis='v',over=0.3)  # carriage house lobe
    s.walls(-4.4,6.6,19,39,0,6.2); s.roof_gable(-4.4,6.6,19,39,6.2,9.2,axis='v',over=0.4)  # barn clipped to lobe
    for t in (0.14,0.32,0.68,0.86):  # 5-bay front on diagonal
     s.win((A,Bb),t,0.95,1.15,3.4,'rect'); s.win((A,Bb),t,0.95,3.9,5.7,'rect')
    s.win((A,Bb),0.5,1.2,0.6,3.3,'door'); s.win((A,Bb),0.5,0.95,3.9,5.7,'rect')
    for t in (0.3,0.7):  # east side / porch elevation
     s.win((Bb,D),t,0.9,1.15,3.4,'rect'); s.win((Bb,D),t,0.9,3.9,5.7,'rect')
     s.win((E,A),t,0.9,1.15,3.4,'rect'); s.win((E,A),t,0.9,3.9,5.7,'rect')
    for v in (-9,-4,1,5):  # wing fenestration both faces
     s.win(((6.5,-13),(6.5,7)),(v+13)/20,0.85,1.1,3.2,'rect'); s.win(((6.5,-13),(6.5,7)),(v+13)/20,0.85,3.7,5.4,'rect')
     s.win(((0.5,7),(0.5,-13)),(7-v)/20,0.85,1.1,3.2,'rect')
    for v in (24,31,36): s.win(((-4.4,19),(-4.4,39)),(v-19)/20,2.4,0.2,4.2,'door')  # barn wagon doors
    s.win(((-4.4,39),(6.6,39)),0.5,2.6,0.2,4.4,'door')
    s.win(((-11.5,7),(-11.5,22.3)),0.5,2.4,0.2,3.8,'door')  # carriage doors
    # gable portico on diagonal front: columns offset along outward normal
    cx,cy=(A[0]+Bb[0])/2,(A[1]+Bb[1])/2; nx,ny=0.73,-0.68
    s.column(cx-1.3*0.68+nx*1.5,cy+1.3*0.73+ny*1.5,0.6,3.45,0.13)
    s.column(cx+1.3*0.68+nx*1.5,cy-1.3*0.73+ny*1.5,0.6,3.45,0.13)
    s.steps((A,Bb),0.5,w=2.0,top=0.6,n=3)
    s.chimney(8.6,-22.5,8.0,9.6,0.9); s.chimney(3.5,-4,7.2,8.7,0.8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6m/total 8.5m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
