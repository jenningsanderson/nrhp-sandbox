#!/usr/bin/env python3
"""Cottonwood County Courthouse (77000728), 900 3rd Ave., Windom.
Evidence read/viewed: NPS nomination Text (Section 7/description) + Photos PDF, cache-mn3.
1904 Neo-Classical/Renaissance Revival courthouse (O'Meyer and Thori), centre of public square, essentially rectangular mass, two storeys on high basement, monumental Corinthian porticoes on east and west principal facades, central domed tower surmounted by statue of Justice (statue, not spire), low domed corner pavilions, all facades symmetrical; deep-red sandstone rusticated basement, window arches/sills, porticoes, pilaster capitals and ball finials; buff brick principal floors/parapets; metal-sheathed domes. Photo 1 viewed: portico, arched first-floor and rectangular second-floor windows, octagonal lantern, dome and statue.
MATCH: Chosen score 90.0 point-in-footprint, dist 0.0 m, area 630.5 m2, height 13.74 m, margin 90.0. Footprint 29.5x28.7 m stepped plan; west portico protrusion clear, east portico modelled symmetrically per nomination though footprint east side is less protruding - flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0.0deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="77000728"; NAME="Cottonwood County Courthouse"; GERS="53a6892b-356e-4344-8521-aade1c6e68cc"
ANG=0.0; EAVE=11.0; TOTAL=25.5
WALL=[0.72, 0.58, 0.42, 1]; ROOF=[0.35, 0.38, 0.36, 1]; ACCENT=[0.16, 0.19, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-95.11708621,43.86598464)
FOOTPRINTS=[
 {'gersId': '53a6892b-356e-4344-8521-aade1c6e68cc', 'version': 2, 'outline': [[-95.1169062, 43.8661163], [-95.1171636, 43.8661129], [-95.1171627, 43.8660793], [-95.1172163, 43.8660786], [-95.1172152, 43.866033], [-95.1172715, 43.8660322], [-95.1172691, 43.8659375], [-95.1172111, 43.8659383], [-95.1172101, 43.8658996], [-95.1171716, 43.8659001], [-95.1171705, 43.8658568], [-95.1170294, 43.8658586], [-95.1170303, 43.8658953], [-95.1169633, 43.8658962], [-95.1169643, 43.8659357], [-95.1169348, 43.8659361], [-95.1169374, 43.8660424], [-95.1169043, 43.8660429], [-95.1169062, 43.8661163]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000013000000c76c24647bc757c02a841fe6dcee45400692c19b7fc757c065129ac9dcee4540e833fb977fc757c00d9fbeafdbee4540b8c3cb7880c757c0fb61dfa9dbee454006a62e7480c757c0de205a2bdaee45402f50526081c757c03724a424daee45403555415681c757c0a4703d0ad7ee45409b4efc6280c757c04b6df310d7ee4540b290ca5e80c757c04bcf4fccd5ee454048814fbd7fc757c0338d81d0d5ee45409563b2b87fc757c076824765d4ee4540ea6ae1687dc757c0edfa6074d4ee454007c9a76c7dc757c04ba13da8d5ee45404315a3537cc757c0875dcaafd5ee45402cd3d4577cc757c02df823fbd6ee4540ea7019dc7bc757c080f67efed6ee4540792b01e77bc757c08479347adaee4540c1502c5c7bc757c06c37667edaee4540c76c24647bc757c02a841fe6dcee4540",-95.11708621,43.86598464)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    # STAGE1
    s.walls(-10.4,10.3,-9.8,14.2,0,11.0)  # main block, high basement + two storeys
    s.roof_hip(-10.4,10.3,-9.8,14.2,11.0,12.6,5.0,over=0.3)
    for a,b in ((-14.9,-10.4),(10.3,14.6)):  # east/west portico bases
        s.box(a,b,-5.2,5.3,0,1.2,mat='trim')
    for cx,cy in ((-9.6,-9.0),(9.5,-9.0),(-9.6,13.4),(9.5,13.4)):  # corner pavilions
        s.cyl(cx,cy,2.3,0,12.2,mat='wall',seg=12)
    s.box(-4.2,4.2,-2.0,6.4,11.0,15.0,mat='wall')  # central tower base
    s.cyl(0,2.2,3.3,15.0,19.2,mat='trim',seg=8)  # octagonal lantern
    s.cone(0,2.2,3.8,19.2,23.4,mat='roof',seg=12)  # metal dome
    # STAGE2
    for seg in (((-10.4,-9.8),(10.3,-9.8)),((10.3,14.2),(-10.4,14.2))):
        for t in (0.1,0.25,0.4,0.6,0.75,0.9):
            s.win(seg,t,1.15,3.4,6.2,'arch'); s.win(seg,t,1.05,7.6,10.2)
        s.win(seg,0.5,1.6,1.2,4.2,'door')
    for seg in (((-10.4,14.2),(-10.4,-9.8)),((10.3,-9.8),(10.3,14.2))):
        for t in (0.12,0.28,0.72,0.88):
            s.win(seg,t,1.15,3.4,6.2,'arch'); s.win(seg,t,1.05,7.6,10.2)
    # STAGE3
    for a,b,sgn in ((-14.9,-10.4,-1),(10.3,14.6,1)):  # Corinthian porticoes + pediments
        for v in (-4.6,-2.3,0.05,2.4,4.7): s.column((a+b)/2+sgn*1.7,v,1.2,9.6,0.42,mat='trim')
        s.box(a,b,-5.6,5.7,9.6,10.4,mat='trim')
        s.pyramid((a+b)/2,0.05,abs(b-a)/2,5.6,10.4,12.4,mat='trim')
        s.steps(((a,-5.2),(a,5.3)) if sgn<0 else ((b,5.3),(b,-5.2)),0.5,w=5.0,top=1.2,n=5)
    for cx,cy in ((-9.6,-9.0),(9.5,-9.0),(-9.6,13.4),(9.5,13.4)):
        s.cone(cx,cy,2.6,12.2,14.4,mat='roof',seg=12)  # pavilion domes
        s.cyl(cx,cy,0.32,14.4,15.0,mat='trim',seg=8)  # ball finial stem
    s.band(-10.4,10.3,-9.8,14.2,0,2.6,mat='accent',off=0.12)  # red sandstone rusticated basement (dark band)
    s.band(-10.4,10.3,-9.8,14.2,10.4,11.0,mat='trim',off=0.12)  # parapet/cornice
    s.column(0,2.2,23.4,24.3,0.16,mat='trim')  # Justice statue pedestal
    s.box(-0.32,0.32,1.9,2.5,24.3,25.5,mat='trim')  # statue of Justice figure (not a spire)
    s.box(0.25,0.85,2.05,2.2,24.9,25.05,mat='trim')  # outstretched arm/scales suggestion
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0m/total 25.5m from nomination description + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
