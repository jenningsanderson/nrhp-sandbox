#!/usr/bin/env python3
"""McPherson County Courthouse (86003020), South Dakota tranche C. Nomination Section 7 read + photos viewed where digitized (see README); stage-5 fix round; quality pending re-judge. No generic generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '202e6752-186a-4fb1-96c1-b87e013265ca', 'version': 2, 'outline': [[-98.9401741, 45.7232625], [-98.9401742, 45.7232143], [-98.9400367, 45.7232143], [-98.9400367, 45.7231923], [-98.9399193, 45.7231923], [-98.9399193, 45.7232078], [-98.9397913, 45.7232077], [-98.9397912, 45.7232595], [-98.9397672, 45.7232595], [-98.9397671, 45.7233428], [-98.9397886, 45.7233428], [-98.9397885, 45.7233943], [-98.93992, 45.7233943], [-98.93992, 45.7234092], [-98.940041, 45.7234093], [-98.940041, 45.7233926], [-98.9401831, 45.7233927], [-98.9401832, 45.7233278], [-98.9402019, 45.7233278], [-98.940202, 45.7232625], [-98.9401741, 45.7232625]]},
]
import math, sys
from pathlib import Path
REF="86003020"; NAME="McPherson County Courthouse"
GERS="202e6752-186a-4fb1-96c1-b87e013265ca"
ANG=0; EAVE=11.0; TOTAL=12.0
WALL=[0.5, 0.24, 0.18, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.18,0.2,0.24,1]; TEXTURE="brick"
ANCHOR=(-98.93998232, 45.723300315)
WKB="01030000000100000015000000f502fdcf2bbc58c02bf697dd93dc4640c06268d02bbc58c0f13f434992dc46408be2b08f29bc58c0f13f434992dc46408be2b08f29bc58c0099cb69091dc4640459847a327bc58c0099cb69091dc4640459847a327bc58c0269bbc1292dc46402ea4688a25bc58c092dbe51192dc46406444fd8925bc58c0ba826dc493dc4640a076532525bc58c0ba826dc493dc4640d516e82425bc58c006e6327f96dc4640d589157f25bc58c006e6327f96dc46400b2aaa7e25bc58c0714e362f98dc4640ce3637a627bc58c0714e362f98dc4640ce3637a627bc58c011d033ac98dc46408bf9b9a129bc58c0a68f0aad98dc46408bf9b9a129bc58c08e95f32098dc46401fb0bcf52bbc58c02355ca2198dc4640ea0f28f62bbc58c0d1a45e0196dc4640c60897442cbc58c0d1a45e0196dc4640906802452cbc58c02bf697dd93dc4640f502fdcf2bbc58c02bf697dd93dc4640"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

# Detailed OSM outline: projecting centre sections on all four sides, flat roof.
# South front (y=-11.94 centre), three-story red brick/concrete Classical/Renaissance Revival.
OUT=[(-14.9,-4.18),(-14.91,-9.51),(-4.23,-9.51),(-4.23,-11.94),(4.9,-11.94),(4.9,-10.23),
(14.85,-10.24),(14.85,-4.51),(16.72,-4.51),(16.73,4.7),(15.05,4.7),(15.06,10.39),
(4.84,10.39),(4.84,12.04),(-4.56,12.05),(-4.56,10.2),(-15.6,10.21),(-15.61,3.04),
(-17.06,3.04),(-17.07,-4.18)]
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    s.prism(OUT,0,EAVE,mat="wall",cap="roof")  # three stories, flat roofline
    s.prism(OUT,EAVE,TOTAL-0.3,mat="wall")  # parapet
    FLOORS=((1.3,3.4),(4.9,7.0),(8.3,10.2))
    # Windows on the ACTUAL projecting-centre faces and flank planes
    # separately (stage-5 fix; rhythm inferred - nomination not digitized,
    # substitute description only, see README).
    # South: flanks y=-9.51 (W) / -10.24 (E), centre y=-11.94.
    for seg in (((-4.23,-9.51),(-14.91,-9.51)),((14.85,-10.24),(4.9,-10.24))):
        for z0,z1 in FLOORS:
            for tt in (0.3,0.7): s.win(seg,tt,1.25,z0,z1,"rect")
    C=((4.9,-11.94),(-4.23,-11.94))  # projecting south centre
    s.win(C,0.5,2.2,0.6,3.6,"door")  # entrance under eagle/columns
    for tt in (0.16,0.84): s.win(C,tt,1.2,1.3,3.4,"rect")
    for z0,z1 in FLOORS[1:]:  # 2nd/3rd-floor openings between the columns
        for tt in (0.3,0.5,0.7): s.win(C,tt,1.1,z0,z1,"rect")
    for u in (-2.9,3.2): s.column(u,-12.4,3.9,10.5,r=0.34,mat="trim")  # stone columns 2nd->3rd story
    s.box(-3.7,4.0,-12.75,-11.85,3.55,4.0,"trim")  # balcony/entablature over entrance
    s.brackets(((-3.7,-12.7),(4.0,-12.7)),3.55,n=9)  # entablature dentils
    # Legible eagle over entrance: body, spread wings, head, tail (trim).
    s.box(-0.28,0.42,-12.62,-12.2,4.0,4.95,"trim")          # body
    s.box(-1.85,-0.2,-12.58,-12.24,4.62,4.98,"trim")        # west wing
    s.box(0.35,2.0,-12.58,-12.24,4.62,4.98,"trim")          # east wing
    s.box(-2.05,-1.7,-12.58,-12.24,4.95,5.22,"trim"); s.box(1.85,2.2,-12.58,-12.24,4.95,5.22,"trim")  # wingtips up
    s.win(((-0.6,-12.65),(0.75,-12.65)),0.5,0.42,4.95,5.37,"disc",mat="trim")  # head
    s.box(-0.35,0.5,-12.58,-12.24,3.82,4.05,"trim")         # tail fan
    # North: flanks y=10.21, centre y=12.04 (centre bays on projection face).
    for seg in (((-15.6,10.21),(-4.56,10.21)),((4.84,10.39),(15.06,10.39))):
        for z0,z1 in FLOORS:
            for tt in (0.3,0.7): s.win(seg,tt,1.25,z0,z1,"rect")
    NC=((-4.56,12.04),(4.84,12.04))
    for z0,z1 in FLOORS:
        for tt in (0.25,0.5,0.75): s.win(NC,tt,1.2,z0,z1,"rect")
    s.win(NC,0.5,1.6,0.5,3.2,"door")
    # East/west projecting centres + their flank planes.
    for seg in (((16.73,-4.51),(16.73,4.7)),((-17.07,3.04),(-17.07,-4.18))):
        for z0,z1 in FLOORS:
            for tt in (0.28,0.72): s.win(seg,tt,1.2,z0,z1,"rect")
    for seg in (((15.06,4.7),(15.06,10.39)),((14.85,-10.24),(14.85,-4.51)),
                ((-15.61,3.04),(-15.61,10.21)),((-14.91,-9.51),(-14.91,-4.18))):
        for z0,z1 in FLOORS:
            for tt in (0.32,0.68): s.win(seg,tt,1.15,z0,z1,"rect")
    s.steps(C,0.5,w=3.2,top=0.6,n=4)
    # String courses / base / cornice clipped to the OUT outline, edge by
    # edge - no rectangular bands floating past the projections.
    for z0,z1,mat,off in ((3.85,4.17,"trim",0.07),(7.45,7.77,"trim",0.07),
                          (10.5,10.95,"trim",0.1),(0,0.9,"trim",0.06)):
        for i in range(len(OUT)):
            s.seg(OUT[i],OUT[(i+1)%len(OUT)],z0,z1,mat,off)
    s.box(-4.23,4.9,-12.08,-11.8,10.5,11.35,"trim")  # inscribed frieze, south centre
    s.brackets(((-4.2,-12.05),(4.85,-12.05)),10.5,n=11)  # cornice dentils, south
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights photo/nomination-estimated (see README); stage-5 fix round applied; quality pending independent re-judge.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,
        extras={"held":True,"stage":5,"footprintProblem":None,
                "heldReason":'stage-5 fix: windows on projecting-centre faces + flank planes (N/E/W/S), south-centre 2nd/3rd openings between columns, legible eagle/entablature, string courses clipped to outline; nomination not digitized/substitute description, rhythm inferred, quality pending re-judge'}))
