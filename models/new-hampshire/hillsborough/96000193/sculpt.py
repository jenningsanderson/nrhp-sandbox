#!/usr/bin/env python3
"""Goffstown Congregational Church (96000193), 10 Main St., Goffstown.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos).
Queen Anne clapboard church, L-plan, gablefront east to Main St, sanctuary E-W, offset square tower SE corner of gablefront: bracketed cornice, flared elongated pyramidal asphalt roof, gable wall dormers pointed arch, louvered belfry sawtooth trim, fishscale panel, double-door entrance gable hood; matching north entrance; centered 3-part leaded window semicircular arch; king-post truss gable; north elevation 5 bays double leaded windows stickwork fishscale; south similar; 1-story hip vestry south brick/granite foundation gabled entrance porch; slate roof, brick chimney rear slope.
MATCH: confident: point-in-footprint, score 106.2, Overture name 'Congregational Church of Goffstown'. GERS a8cf3227-fb01-44d9-8b40-e0e1dd8aebb1 v1 score 106.2 dist 0.0m area 551.3m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 6deg.
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="96000193"; NAME="Goffstown Congregational Church"; GERS="a8cf3227-fb01-44d9-8b40-e0e1dd8aebb1"
ANG=6; EAVE=7.4; TOTAL=19.0  # stage 5: elongated spire (was squat 16.6)
WALL=[0.94, 0.93, 0.9, 1]; ROOF=[0.3, 0.32, 0.36, 1]; ACCENT=[0.35, 0.38, 0.42, 1]; TEXTURE="clapboard"
ANCHOR=(-71.600439030,43.019483900)
FOOTPRINTS=[
 {'gersId': 'a8cf3227-fb01-44d9-8b40-e0e1dd8aebb1', 'version': 1, 'outline': [[-71.6005654, 43.0196055], [-71.6005897, 43.0196036], [-71.600562, 43.0194865], [-71.6005402, 43.0193839], [-71.6005292, 43.0193847], [-71.6003762, 43.0193955], [-71.6003563, 43.0193969], [-71.6003702, 43.0194706], [-71.6002397, 43.0194822], [-71.6002614, 43.0196296], [-71.6005654, 43.0196055]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000fc06dca96fe651c02ea9da6e8282454020f4c70f70e651c02371ea5e828245401a4e999b6fe651c0541b9c887e824540bbbb29406fe651c0d348f02b7b824540c19206126fe651c07a45a6327b824540fe124c906ce651c044183f8d7b824540a59cd43c6ce651c06792fd987b8245408d9f21776ce651c0e31d3b037e824540b250c6536ae651c054ed89647e8245404683caae6ae651c04c04053983824540fc06dca96fe651c02ea9da6e82824540",-71.600439030,43.019483900)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-9.5,16.1,-2,14.4,0,7.4)  # sanctuary, gablefront east (+u)
    s.roof_gable(-9.5,16.1,-2,14.4,7.4,12.2,axis='u',over=0.5)
    s.walls(-9.5,5.5,-10.3,-2,0,5.0)  # south vestry (L-plan)
    s.roof_hip(-9.5,5.5,-10.3,-2,5.0,7.6,3.2,over=0.4)
    s.walls(12.9,16.1,-2,1.6,0,10.2)  # SE tower
    s.walls(13.1,15.9,-1.8,1.4,10.2,12.6)  # belfry
    # stage 5: flared skirt + elongated pyramidal spire (12.6 -> 19.0 m),
    # so the tower, not the sanctuary roof, dominates the silhouette
    s.pyramid(14.5,-0.2,2.45,2.45,12.6,14.6)
    s.pyramid(14.5,-0.2,1.8,1.8,13.4,19.0)
    s.cone(14.5,-0.2,0.13,19.0,19.7,mat='accent',seg=8)  # finial

    Gf=((16.1,14.4),(16.1,-2)); Nf=((-9.5,14.4),(16.1,14.4)); Sf=((16.1,-2),(5.5,-2)); VF=((5.5,-10.3),(-9.5,-10.3)); Bk=((-9.5,-10.3),(-9.5,14.4))
    s.win(Gf,0.58,2.6,2.2,6.4,'arch')  # 3-part leaded window, semicircular arch
    s.win(Gf,0.88,1.5,0.1,3.2,'door')
    s.win(Gf,0.14,1.4,0.1,3.1,'door')
    for t in (0.18,0.38,0.58,0.78,0.93): s.win(Nf,t,1.7,2.0,6.2,'arch')
    for u in (7.0,9.2,11.4):  # south rhythm between vestry and tower (stage 5)
        s.win(Sf,(16.1-u)/10.6,1.7,2.0,6.2,'arch')
    for t in (0.2,0.45,0.7,0.9): s.win(VF,t,1.4,1.4,4.2)
    for t in (0.3,0.55,0.8): s.win(Bk,t,1.2,1.8,5.2)
    for seg in (((15.9,-1.8),(13.1,-1.8)),((13.1,1.4),(15.9,1.4)),((15.9,1.4),(15.9,-1.8)),((13.1,-1.8),(13.1,1.4))):
        s.win(seg,0.5,1.25,10.55,12.35,'arch')

    s.band(-9.5,16.1,-2,14.4,6.85,7.4,mat='trim',off=0.14)
    s.band(12.9,16.1,-2,1.6,9.65,10.2,mat='trim',off=0.16)  # bracketed tower cornice
    s.brackets(((16.35,1.6),(16.35,-2)),9.65,n=5)
    s.box(15.9,17.1,-1.5,0.9,3.3,3.5,mat='trim')  # tower door hood
    s.roof_gable(15.9,17.1,-1.5,0.9,3.5,4.35,axis='u',over=0.12)
    s.box(15.9,17.0,11.8,14.2,3.2,3.4,mat='trim')
    s.chimney(-6,9,10.4,12.6,w=0.85,mat='accent')
    s.band(-9.5,16.1,-2,14.4,0,0.7,mat='accent',off=0.06)
    s.steps(Gf,0.14,w=2.0,top=0.4,n=3)
    # stage 5: pointed-arch gable wall dormers on the spire faces
    s.dormer(16.05,-0.2,'E',13.1,w=1.0,h=1.7,depth=1.3)
    s.dormer(14.5,-1.95,'S',13.1,w=1.0,h=1.7,depth=1.3)
    s.dormer(14.5,1.55,'N',13.1,w=1.0,h=1.7,depth=1.3)
    s.win(((16.12,-0.7),(16.12,0.3)),0.5,0.55,13.45,14.55,'gothic')
    s.win(((14.0,-2.02),(15.0,-2.02)),0.5,0.55,13.45,14.55,'gothic')
    # fishscale frieze + stickwork uprights between north bays; sawtooth
    # brackets under the belfry cornice on south/north as well as east
    s.band(-9.5,16.1,-2,14.4,6.15,6.85,mat='accent',off=0.04)
    for u in (-4.4,0.7,5.9,11.0):
        s.box(u-0.09,u+0.09,14.4,14.52,1.2,6.85,mat='trim')
    s.brackets(((12.9,-2.2),(16.1,-2.2)),9.65,n=5)
    s.brackets(((16.1,1.8),(12.9,1.8)),9.65,n=5)
    # king-post truss in the east gable: tie beam + king post + struts
    s.box(16.08,16.24,3.4,9.0,7.55,7.8,mat='trim')
    s.box(16.08,16.24,6.05,6.35,7.55,11.9,mat='trim')
    for i in range(4):
        s.box(16.08,16.24,4.1+i*0.55,4.55+i*0.55,8.0+i*0.85,8.3+i*0.85,mat='trim')
        s.box(16.08,16.24,7.85-i*0.55,8.3-i*0.55,8.0+i*0.85,8.3+i*0.85,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4/total 19.0m elongated flared spire (stage 5; was 16.6 squat): sanctuary + tower photo proportion; no Overture height.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
