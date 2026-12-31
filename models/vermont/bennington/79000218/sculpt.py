""" Tudor House (79000218), Stamford, Bennington County, VT.
1900-01 Queen Anne/Colonial Revival house: rectangular box with ridged hipped roof, bay windows, corner turrets with conical roofs, cross gables and dormers, clapboard 2.5 stories on rock-faced granite (Sec.7).
Central 2.5-story cross-gable pavilion south with Doric pilasters/Palladian gable window/recessed porch; SW and NE 2-story turrets; east swept cross gable with recessed round-arch porch and semi-hexagonal bay.
Match: matched score 90, point-in-footprint on VT 8. Footprint problem: footprint merges turrets, bays, porches and rear ell into one polygon.
Frame u at -7.4 deg, v perpendicular; anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions.
Rounds: stage-1 massing, stage-2 identity, stage-3 materials (judged HELD), stage-5 fix addressing the judge's largest discrepancy (pending re-judge)."""
import sys
from pathlib import Path
REF='79000218'; NAME='Tudor House'; GERS='5502ce31-f20e-4eee-9fc2-34e578ec43c0'
ANG=-7.4; EAVE=8.2; TOTAL=13.0
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.25, 0.25, 0.26, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE='clapboard'
ANCHOR=(-73.06917665416667,42.75155875833334)
FOOTPRINTS=[{"gersId":'5502ce31-f20e-4eee-9fc2-34e578ec43c0',"version":1,"outline":[[-73.0690543, 42.7514327], [-73.0690542, 42.7514331], [-73.0690517, 42.7514471], [-73.0690263, 42.7515887], [-73.069033, 42.7515893], [-73.0690483, 42.7515908], [-73.0690695, 42.7515929], [-73.0690997, 42.7515958], [-73.0691223, 42.751598], [-73.0691437, 42.7516001], [-73.0691752, 42.7516032], [-73.069195, 42.7516051], [-73.0692281, 42.7516083], [-73.0692464, 42.7516101], [-73.0692733, 42.7516127], [-73.0692756, 42.7515992], [-73.0692783, 42.7515837], [-73.0692755, 42.7515834], [-73.0692543, 42.7515817], [-73.0692544, 42.7515812], [-73.069267, 42.7515109], [-73.0692674, 42.7515084], [-73.0692689, 42.7515001], [-73.0692773, 42.7514537], [-73.0690543, 42.7514327]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb('010300000001000000190000007c09ba626b4452c08fd25bf22e604540b1a94e626b4452c0e2d0b6f52e604540ed4ed2576b4452c04796276b2f604540174449ed6a4452c08645fb0e34604540115663096b4452c003c30314346045400b968f496b4452c0bcfc982034604540abe97aa26b4452c0f1b336323460454075ea25216c4452c0cd678a4a34604540287bf07f6c4452c098defe5c346045405d8eb2d96c4452c0cd959c6e346045406f6cd15d6d4452c0d3c89d8834604540fd82ddb06d4452c0df008e9834604540b65db23b6e4452c07af365b33460454068d773886e4452c0f16b7fc2346045401b7f47f96e4452c00fe14ed8346045404a1aed026f4452c092d90f6734604540a334400e6f4452c074da09e53360454080ba81026f4452c0b69b85e233604540df6696a96e4452c0d4e242d433604540aac601aa6e4452c0eb2411d0336045404aecdade6e4452c0340b598231604540746b88e06e4452c0ab55606d316045405008d3e66e4452c06a38c02731604540bb760e0a6f4452c0a6fa84a22f6045407c09ba626b4452c08fd25bf22e604540',-73.06917665416667,42.75155875833334)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # massing (footprint-rooted)
    s.walls(-7.8,10.95,-11.53,3.84,0,8.2,mat='wall')
    s.roof_hip(-7.8,10.95,-11.53,3.84,8.2,12.5,6.46)    # identity / openings
    s.win(((-6.3,-11.53),(9.45,-11.53)),0.1,0.9,0.9,3.4,kind='rect')
    s.win(((-6.3,-11.53),(9.45,-11.53)),0.3,0.9,0.9,3.4,kind='rect')
    s.win(((-6.3,-11.53),(9.45,-11.53)),0.7,0.9,0.9,3.4,kind='rect')
    s.win(((-6.3,-11.53),(9.45,-11.53)),0.9,0.9,0.9,3.4,kind='rect')
    s.win(((-6.3,-11.53),(9.45,-11.53)),0.1,0.9,4.9,7.6,kind='rect')
    s.win(((-6.3,-11.53),(9.45,-11.53)),0.3,0.9,4.9,7.6,kind='rect')
    s.win(((-6.3,-11.53),(9.45,-11.53)),0.5,0.9,4.9,7.6,kind='rect')
    s.win(((-6.3,-11.53),(9.45,-11.53)),0.7,0.9,4.9,7.6,kind='rect')
    s.win(((-6.3,-11.53),(9.45,-11.53)),0.9,0.9,4.9,7.6,kind='rect')
    s.win(((-6.3,3.84),(9.45,3.84)),0.125,0.9,0.9,3.4,kind='rect')
    s.win(((-6.3,3.84),(9.45,3.84)),0.375,0.9,0.9,3.4,kind='rect')
    s.win(((-6.3,3.84),(9.45,3.84)),0.625,0.9,0.9,3.4,kind='rect')
    s.win(((-6.3,3.84),(9.45,3.84)),0.875,0.9,0.9,3.4,kind='rect')
    s.win(((-6.3,3.84),(9.45,3.84)),0.125,0.9,4.9,7.6,kind='rect')
    s.win(((-6.3,3.84),(9.45,3.84)),0.375,0.9,4.9,7.6,kind='rect')
    s.win(((-6.3,3.84),(9.45,3.84)),0.625,0.9,4.9,7.6,kind='rect')
    s.win(((-6.3,3.84),(9.45,3.84)),0.875,0.9,4.9,7.6,kind='rect')
    s.win(((-7.8,-10.3),(-7.8,2.61)),0.125,0.9,0.9,3.4,kind='rect')
    s.win(((-7.8,-10.3),(-7.8,2.61)),0.375,0.9,0.9,3.4,kind='rect')
    s.win(((-7.8,-10.3),(-7.8,2.61)),0.625,0.9,0.9,3.4,kind='rect')
    s.win(((-7.8,-10.3),(-7.8,2.61)),0.875,0.9,0.9,3.4,kind='rect')
    s.win(((-7.8,-10.3),(-7.8,2.61)),0.125,0.9,4.9,7.6,kind='rect')
    s.win(((-7.8,-10.3),(-7.8,2.61)),0.375,0.9,4.9,7.6,kind='rect')
    s.win(((-7.8,-10.3),(-7.8,2.61)),0.625,0.9,4.9,7.6,kind='rect')
    s.win(((-7.8,-10.3),(-7.8,2.61)),0.875,0.9,4.9,7.6,kind='rect')
    s.win(((10.95,-10.3),(10.95,2.61)),0.125,0.9,0.9,3.4,kind='rect')
    s.win(((10.95,-10.3),(10.95,2.61)),0.375,0.9,0.9,3.4,kind='rect')
    s.win(((10.95,-10.3),(10.95,2.61)),0.625,0.9,0.9,3.4,kind='rect')
    s.win(((10.95,-10.3),(10.95,2.61)),0.875,0.9,0.9,3.4,kind='rect')
    s.win(((10.95,-10.3),(10.95,2.61)),0.125,0.9,4.9,7.6,kind='rect')
    s.win(((10.95,-10.3),(10.95,2.61)),0.375,0.9,4.9,7.6,kind='rect')
    s.win(((10.95,-10.3),(10.95,2.61)),0.625,0.9,4.9,7.6,kind='rect')
    s.win(((10.95,-10.3),(10.95,2.61)),0.875,0.9,4.9,7.6,kind='rect')
    s.win(((-6.67,-11.53),(9.82,-11.53)),0.5,1.5,0.1,2.9,kind="door")    # materials / refinement
    s.band(-7.8,10.95,-11.53,3.84,0,0.55,mat="accent",off=0.06)
    s.band(-7.8,10.95,-11.53,3.84,7.75,8.2,mat="trim",off=0.10)
    s.box(-5.92,9.07,-13.73,-11.53,3.35,3.6,mat="trim")
    s.column(-5.55,-13.48,0.0,3.35,r=0.16,mat="trim")
    s.column(-1.99,-13.48,0.0,3.35,r=0.16,mat="trim")
    s.column(1.58,-13.48,0.0,3.35,r=0.16,mat="trim")
    s.column(5.14,-13.48,0.0,3.35,r=0.16,mat="trim")
    s.column(8.7,-13.48,0.0,3.35,r=0.16,mat="trim")
    s.walls(-0.46,3.61,-13.98,-12.58,0,8.2)
    s.roof_gable(-0.46,3.61,-13.98,-12.58,8.2,10.0,axis="v",gable="trim")
    s.walls(5.24,9.32,-13.68,-12.58,0,7.4,mat="trim")
    s.box(5.24,9.32,-13.68,-12.58,7.4,7.75,mat="roof")
    s.cyl(-7.39,-11.53,1.9,0,7.8,mat="wall")
    s.cone(-7.39,-11.53,2.25,7.8,13.0,mat="roof")
    s.cyl(10.54,3.84,1.9,0,7.8,mat="wall")
    s.cone(10.54,3.84,2.25,7.8,13.0,mat="roof")
    s.dormer(-3.52,-10.98,"S",7.8)
    s.dormer(6.67,-10.98,"S",7.8)
    s.chimney(1.57,-3.85,8.8,12.6,w=0.85)
    s.steps(((-6.67,-11.53),(9.82,-11.53)),0.5,w=2.4,top=0.55,n=3)
    # stage-5: Palladian gable window, Doric pilasters, recessed porches, east bay
    s.win(((-0.46,-13.98),(3.61,-13.98)),0.5,1.3,8.7,10.0,kind="arch")  # Palladian centre
    s.win(((-0.46,-13.98),(3.61,-13.98)),0.22,0.55,8.7,9.6); s.win(((-0.46,-13.98),(3.61,-13.98)),0.78,0.55,8.7,9.6)
    for u in (-0.35,3.5): s.box(u-0.24,u+0.24,-14.25,-13.9,0,8.2,mat="trim")  # Doric pilasters
    s.box(-0.46,3.61,-14.3,-13.95,7.7,8.2,mat="trim")
    s.box(0.2,2.95,-13.15,-12.95,0.4,3.3,mat="accent")  # recessed south porch shadow
    for u in (0.35,2.8): s.column(u,-13.75,0,3.35,r=0.18,mat="trim")
    s.prism([(10.95,-7.5),(12.6,-6.2),(13.1,-3.85),(12.6,-1.5),(10.95,-0.2)],0,7.4,mat="wall")  # semi-hexagonal east bay
    s.prism([(10.85,-7.7),(12.75,-6.3),(13.3,-3.85),(12.75,-1.4),(10.85,0.0)],7.4,7.75,mat="roof")
    s.roof_gable(9.2,13.1,-6.6,-1.1,7.75,10.2,axis="u",gable="trim")  # east swept cross-gable
    for v in (-5.6,-3.85,-2.1):
        for z0,z1 in [(0.9,3.4),(4.9,7.2)]: s.win(((12.75,v-1.2),(12.75,v+1.2)),0.5,0.9,z0,z1)
    s.win(((10.95,-1.0),(10.95,2.6)),0.5,1.2,0.5,3.4,kind="arch")  # round-arch east porch
    s.box(10.9,11.15,0.1,1.5,0.4,3.3,mat="accent")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.2m, total 13.0m; Overture height 12.5; form/bays from nomination evidence in README.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
