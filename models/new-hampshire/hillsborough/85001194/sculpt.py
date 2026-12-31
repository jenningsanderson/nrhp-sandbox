#!/usr/bin/env python3
"""Birchwood Inn (85001194), NH 45, Temple.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos). 2.5-story gable-roofed inn facing west, brick front half + framed/clapboard rear section, fieldstone/granite foundation, broad moderate asphalt roof; five-bay brick facade, broad porch across facade and ends on square chamfered columns with paired sawn brackets, central door sidelights/semielliptical fan, 2/2 sash, ogee cornice; side gables clapboarded with attic 6/6, two ridge stove chimneys; attached ells/sheds/barns north. Photo 1 (west front, main right, white barn left) viewed.
MATCH: Chosen 613a5f1c v2 score34.9 dist5.1 area488.4 merged complex outline; next candidates >217m. Assumptive flagged. Identity: assumptive identity_held: score34.9 dist5.1m nearest, merged main+ell+barn footprint 488m2; no name/address convergence in candidate data, form/size/Temple common corner convergence only. Anchor = primary footprint ring vertex-mean, never NRHP point.
Frame: u at -50.0deg from east. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85001194"; NAME='Birchwood Inn'; GERS="613a5f1c-c003-4bd4-9425-270f49e1c04c"
ANG=-50.0; EAVE=6.6; TOTAL=9.6; W=17.0; D=14.0
WALL=[0.62, 0.32, 0.26, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92, 0.9, 0.84, 1]; TEXTURE="brick"
ANCHOR=(-71.850800247,42.820189267)
FOOTPRINTS=[
 {'gersId': '613a5f1c-c003-4bd4-9425-270f49e1c04c', 'version': 2, 'outline': [[-71.8509227, 42.8204342], [-71.8510431, 42.8203875], [-71.8508898, 42.8201751], [-71.8508474, 42.8201478], [-71.8509085, 42.8200967], [-71.8507685, 42.8200067], [-71.8506714, 42.8200881], [-71.8506252, 42.8200585], [-71.8505909, 42.8200872], [-71.8506529, 42.820127], [-71.8506721, 42.820111], [-71.850835, 42.8202155], [-71.8508213, 42.8202271], [-71.8508963, 42.820331], [-71.8508586, 42.8203456], [-71.8509227, 42.8204342]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001000000023fb7b8475f651c08dc2e4fc03694540227f7a7d77f651c00b4625750269454000e07dfa74f651c02cbf677ffb684540bf38a74874f651c07471659afa684540dcd8ec4875f651c05d07bdedf8684540e3fdb8fd72f651c01d80c3faf56845401fa9746671f651c05dab98a5f8684540d2c9ada470f651c046274badf76845409d71d01470f651c022ef0b9ef8684540d86fdc1871f651c086c8e9ebf9684540a847646971f651c0800bb265f9684540b3d2a41474f651c00e164ed2fc684540608f2edb73f651c07ee59c33fd6845406532c11575f651c08f72309b006945404d21a17774f651c071b5a9150169454023fb7b8475f651c08dc2e4fc03694540",-71.850800247,42.820189267)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(3.0,19.0,-13.5,0.5,0,6.6)  # main house, facade at v=-13.5 (west/SW)
    s.roof_gable(3.0,19.0,-13.5,0.5,6.6,9.6,axis='u',over=0.45)
    s.walls(-3.0,3.5,-7.0,1.0,0,5.4,mat='accent')  # framed/clapboard ell, white (stage 5)
    s.roof_gable(-3.0,3.5,-7.0,1.0,5.4,7.6,axis='u',over=0.35,gable='accent')
    s.walls(-13.0,-3.0,-4.5,2.5,0,4.6,mat='accent')  # connector closing ell-barn gap, white clapboard
    s.roof_gable(-13.0,-3.0,-4.5,2.5,4.6,6.4,axis='u',over=0.35,gable='accent')
    s.walls(-27.5,-13.0,-1.5,8.5,0,5.2,mat='accent')  # white barn, all faces
    s.roof_gable(-27.5,-13.0,-1.5,8.5,5.2,8.6,axis='u',over=0.4,gable='accent')
    s.box(1.2,20.8,-15.3,-13.5,3.35,3.6,mat='trim')  # porch roof, facade
    s.box(1.2,3.0,-15.3,0.5,3.35,3.6,mat='trim'); s.box(19.0,20.8,-15.3,0.5,3.35,3.6,mat='trim')  # porch wraps both ends
    # Openings/features
    F=((3.0,-13.5),(19.0,-13.5)); Bk=((19.0,0.5),(3.0,0.5)); Lf=((3.0,0.5),(3.0,-13.5)); Rt=((19.0,-13.5),(19.0,0.5))
    s.win(F,0.5,1.25,0.15,3.1,'door')
    for t in (0.14,0.32,0.68,0.86):
        s.win(F,t,1.0,0.9,3.0,'rect'); s.win(F,t,1.0,4.0,6.0,'rect')
    s.win(F,0.5,1.0,4.0,6.0,'rect')
    for seg in (Lf,Rt):
        for t in (0.3,0.7):
            s.win(seg,t,0.95,1.0,3.0,'rect'); s.win(seg,t,0.95,4.0,6.0,'rect')
        s.win(seg,0.5,0.8,7.2,8.7,'rect')  # attic gable 6/6
    s.win(((-27.5,-1.5),(-13.0,-1.5)),0.5,3.0,0.1,3.6,'door')  # barn doors
    for t in (0.2,0.5,0.8): s.win(((-27.5,-1.5),(-13.0,-1.5)),t,0.85,3.9,5.0,'rect')
    # Refinement
    for u in (3.4,6.6,9.8,13.0,16.2,18.8): s.column(u,-15.0,0,3.35,0.16)  # porch columns
    for v in (-12,-8,-4,0): s.column(1.5,v,0,3.35,0.16); s.column(20.5,v,0,3.35,0.16)  # end-porch columns
    s.brackets(((3.0,-15.25),(19.0,-15.25)),3.35,n=12); s.brackets(((1.25,-13.5),(1.25,0.5)),3.35,n=10); s.brackets(((20.75,-13.5),(20.75,0.5)),3.35,n=10)  # paired sawn brackets, wrapped
    s.band(3.0,19.0,-13.5,0.5,6.25,6.6,mat='trim',off=0.12)
    s.band(3.0,19.0,-13.5,0.5,0,0.55,mat='accent',off=0.08)
    s.chimney(7.5,-6.5,8.2,10.4,w=0.8,mat='wall'); s.chimney(14.5,-6.5,8.2,10.4,w=0.8,mat='wall')  # ridge stove chimneys
    for u in (-10,-6): s.win(((-13.0,-4.5),(-3.0,-4.5)),(u+13)/10,.9,1.0,3.0,'rect')  # connector sash
    for v in (1,4,7): s.win(((-27.5,8.5),(-27.5,-1.5)),(8.5-v)/10,.85,1.2,3.2,'rect')  # barn end windows
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.6m/total 9.6m from nomination stories/dimensions + photo proportion; Overture height 5.02660608291626 checked, not copied.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
