""" Park-McCullough House (72000090), North Bennington, Bennington County, VT.
1865 mansion: 3-story rectangular main block + basement + cupola, clapboard balloon frame, slate mansard roof, bracketed cornice, eight brick chimneys (Sec.7).
Spacious verandah partly around south, across east and partly north elevations with porte-cochere at main entrance; kitchen wing north side of west elevation; arched windows in photo.
Match: matched score 110.6, point-in-footprint, name 'Park-McCullough Historic House'. Footprint problem: footprint merges main block, verandah and kitchen wing.
Frame u at 88.5 deg, v perpendicular; anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions.
Rounds: stage-1 massing, stage-2 identity, stage-3 materials (judged HELD), stage-5 fix addressing the judge's largest discrepancy (pending re-judge)."""
import sys
from pathlib import Path
REF='72000090'; NAME='Park-McCullough House'; GERS='cebc47c9-3652-45e7-b9ef-36805e8bcb83'
ANG=88.5; EAVE=11.0; TOTAL=17.0
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.3, 0.32, 0.36, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE='clapboard'
ANCHOR=(-73.2465428875,42.928492549999994)
FOOTPRINTS=[{"gersId":'cebc47c9-3652-45e7-b9ef-36805e8bcb83',"version":2,"outline":[[-73.2463684, 42.9283807], [-73.246348, 42.9283964], [-73.2463409, 42.928576], [-73.2463539, 42.9285949], [-73.2463633, 42.9285984], [-73.2463978, 42.9285998], [-73.2463998, 42.9285728], [-73.2464031, 42.928568], [-73.2464102, 42.9285627], [-73.2465945, 42.9285664], [-73.2465939, 42.9285817], [-73.24667, 42.9285832], [-73.2466705, 42.9285689], [-73.2468079, 42.9285717], [-73.2468099, 42.9285182], [-73.24676, 42.9285172], [-73.2467638, 42.9284157], [-73.2467395, 42.9284152], [-73.2467405, 42.9283883], [-73.2465536, 42.9283845], [-73.2465548, 42.9283521], [-73.2465029, 42.9283511], [-73.2465018, 42.9283799], [-73.2463803, 42.9283774], [-73.2463684, 42.9283807]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb('010300000001000000190000002431f77fc44f52c0695ec42dd5764540d7db662ac44f52c0b0dc77b1d5764540b44a9f0cc44f52c0ddec0f94db7645407eef2543c44f52c0bf5d9b32dc764540d11b936ac44f52c0188ff74fdc7645409b3347fbc44f52c03c09b65bdc7645406cafaa03c54f52c042fa3779db76454083088211c54f52c05a0ef450db764540a799492fc54f52c08a647e24db764540e7374c34c84f52c00d158843db76454028f9c731c84f52c00195e0c3db764540e0b9f770c94f52c0b9ce75d0db764540d4981073c94f52c096ca8058db7645403eb95cb3cb4f52c0ddbefd6fdb7645400f35c0bbcb4f52c0d25e33afd9764540807d74eaca4f52c002e3cfa6d97645408cb564faca4f52c0e64b5e53d676454069c87894ca4f52c0fe8d2c4fd67645405186aa98ca4f52c0993e856dd5764540822dc088c74f52c081cea44dd5764540ffaac88dc74f52c02256da3dd4764540a07719b4c64f52c052da7635d4764540ee597cafc64f52c0c3610e27d57645403cb8e0b1c44f52c03aac1512d57645402431f77fc44f52c0695ec42dd5764540',-73.2465428875,42.928492549999994)
T,_th=uv_transform(ANG)
def _stage1(s):
    s.walls(-10.56,11.05,-14.32,19.93,0,11.0,mat='wall')
    s.roof_hip(-10.56,11.05,-14.32,19.93,11.0,14.2,6.48)
    s.band(-10.56,11.05,-14.32,19.93,10.5,11.0,mat="trim",off=0.12)
    s.walls(-15.0,-7.24,7.37,19.93,0,7.4,mat='trim')
    s.roof_gable(-15.0,-7.24,7.37,19.93,7.4,10.0,axis="v")
def _stage2(s):
    s.win(((-8.83,-14.32),(9.32,-14.32)),0.071,1.05,0.6,3.8,kind='rect')
    s.win(((-8.83,-14.32),(9.32,-14.32)),0.214,1.05,0.6,3.8,kind='rect')
    s.win(((-8.83,-14.32),(9.32,-14.32)),0.357,1.05,0.6,3.8,kind='rect')
    s.win(((-8.83,-14.32),(9.32,-14.32)),0.643,1.05,0.6,3.8,kind='rect')
    s.win(((-8.83,-14.32),(9.32,-14.32)),0.786,1.05,0.6,3.8,kind='rect')
    s.win(((-8.83,-14.32),(9.32,-14.32)),0.929,1.05,0.6,3.8,kind='rect')
    s.win(((-8.83,-14.32),(9.32,-14.32)),0.071,1.05,4.6,7.6,kind='rect')
    s.win(((-8.83,-14.32),(9.32,-14.32)),0.214,1.05,4.6,7.6,kind='rect')
    s.win(((-8.83,-14.32),(9.32,-14.32)),0.357,1.05,4.6,7.6,kind='rect')
    s.win(((-8.83,-14.32),(9.32,-14.32)),0.5,1.05,4.6,7.6,kind='rect')
    s.win(((-8.83,-14.32),(9.32,-14.32)),0.643,1.05,4.6,7.6,kind='rect')
    s.win(((-8.83,-14.32),(9.32,-14.32)),0.786,1.05,4.6,7.6,kind='rect')
    s.win(((-8.83,-14.32),(9.32,-14.32)),0.929,1.05,4.6,7.6,kind='rect')
    s.win(((-8.83,-14.32),(9.32,-14.32)),0.071,1.05,8.4,10.8,kind='rect')
    s.win(((-8.83,-14.32),(9.32,-14.32)),0.214,1.05,8.4,10.8,kind='rect')
    s.win(((-8.83,-14.32),(9.32,-14.32)),0.357,1.05,8.4,10.8,kind='rect')
    s.win(((-8.83,-14.32),(9.32,-14.32)),0.5,1.05,8.4,10.8,kind='rect')
    s.win(((-8.83,-14.32),(9.32,-14.32)),0.643,1.05,8.4,10.8,kind='rect')
    s.win(((-8.83,-14.32),(9.32,-14.32)),0.786,1.05,8.4,10.8,kind='rect')
    s.win(((-8.83,-14.32),(9.32,-14.32)),0.929,1.05,8.4,10.8,kind='rect')
    s.win(((-8.83,19.93),(9.32,19.93)),0.125,1.05,0.6,3.8,kind='rect')
    s.win(((-8.83,19.93),(9.32,19.93)),0.375,1.05,0.6,3.8,kind='rect')
    s.win(((-8.83,19.93),(9.32,19.93)),0.625,1.05,0.6,3.8,kind='rect')
    s.win(((-8.83,19.93),(9.32,19.93)),0.875,1.05,0.6,3.8,kind='rect')
    s.win(((-8.83,19.93),(9.32,19.93)),0.125,1.05,4.6,7.6,kind='rect')
    s.win(((-8.83,19.93),(9.32,19.93)),0.375,1.05,4.6,7.6,kind='rect')
    s.win(((-8.83,19.93),(9.32,19.93)),0.625,1.05,4.6,7.6,kind='rect')
    s.win(((-8.83,19.93),(9.32,19.93)),0.875,1.05,4.6,7.6,kind='rect')
    s.win(((-8.83,19.93),(9.32,19.93)),0.125,1.05,8.4,10.8,kind='rect')
    s.win(((-8.83,19.93),(9.32,19.93)),0.375,1.05,8.4,10.8,kind='rect')
    s.win(((-8.83,19.93),(9.32,19.93)),0.625,1.05,8.4,10.8,kind='rect')
    s.win(((-8.83,19.93),(9.32,19.93)),0.875,1.05,8.4,10.8,kind='rect')
    s.win(((-10.56,-11.58),(-10.56,17.19)),0.125,1.05,0.6,3.8,kind='rect')
    s.win(((-10.56,-11.58),(-10.56,17.19)),0.375,1.05,0.6,3.8,kind='rect')
    s.win(((-10.56,-11.58),(-10.56,17.19)),0.625,1.05,0.6,3.8,kind='rect')
    s.win(((-10.56,-11.58),(-10.56,17.19)),0.875,1.05,0.6,3.8,kind='rect')
    s.win(((-10.56,-11.58),(-10.56,17.19)),0.125,1.05,4.6,7.6,kind='rect')
    s.win(((-10.56,-11.58),(-10.56,17.19)),0.375,1.05,4.6,7.6,kind='rect')
    s.win(((-10.56,-11.58),(-10.56,17.19)),0.625,1.05,4.6,7.6,kind='rect')
    s.win(((-10.56,-11.58),(-10.56,17.19)),0.875,1.05,4.6,7.6,kind='rect')
    s.win(((-10.56,-11.58),(-10.56,17.19)),0.125,1.05,8.4,10.8,kind='rect')
    s.win(((-10.56,-11.58),(-10.56,17.19)),0.375,1.05,8.4,10.8,kind='rect')
    s.win(((-10.56,-11.58),(-10.56,17.19)),0.625,1.05,8.4,10.8,kind='rect')
    s.win(((-10.56,-11.58),(-10.56,17.19)),0.875,1.05,8.4,10.8,kind='rect')
    s.win(((11.05,-11.58),(11.05,17.19)),0.125,1.05,0.6,3.8,kind='rect')
    s.win(((11.05,-11.58),(11.05,17.19)),0.375,1.05,0.6,3.8,kind='rect')
    s.win(((11.05,-11.58),(11.05,17.19)),0.625,1.05,0.6,3.8,kind='rect')
    s.win(((11.05,-11.58),(11.05,17.19)),0.875,1.05,0.6,3.8,kind='rect')
    s.win(((11.05,-11.58),(11.05,17.19)),0.125,1.05,4.6,7.6,kind='rect')
    s.win(((11.05,-11.58),(11.05,17.19)),0.375,1.05,4.6,7.6,kind='rect')
    s.win(((11.05,-11.58),(11.05,17.19)),0.625,1.05,4.6,7.6,kind='rect')
    s.win(((11.05,-11.58),(11.05,17.19)),0.875,1.05,4.6,7.6,kind='rect')
    s.win(((11.05,-11.58),(11.05,17.19)),0.125,1.05,8.4,10.8,kind='rect')
    s.win(((11.05,-11.58),(11.05,17.19)),0.375,1.05,8.4,10.8,kind='rect')
    s.win(((11.05,-11.58),(11.05,17.19)),0.625,1.05,8.4,10.8,kind='rect')
    s.win(((11.05,-11.58),(11.05,17.19)),0.875,1.05,8.4,10.8,kind='rect')
    s.win(((-9.26,-14.32),(9.75,-14.32)),0.5,1.5,0.1,2.9,kind="door")
def _stage3(s):
    s.band(-10.56,11.05,-14.32,19.93,0,0.55,mat="accent",off=0.06)
    s.band(-10.56,11.05,-14.32,19.93,10.55,11.0,mat="trim",off=0.10)
    s.box(-8.4,8.89,-16.52,-14.32,3.35,3.6,mat="trim")
    s.column(-7.97,-16.27,0.0,3.35,r=0.16,mat="trim")
    s.column(-3.86,-16.27,0.0,3.35,r=0.16,mat="trim")
    s.column(0.24,-16.27,0.0,3.35,r=0.16,mat="trim")
    s.column(4.35,-16.27,0.0,3.35,r=0.16,mat="trim")
    s.column(8.46,-16.27,0.0,3.35,r=0.16,mat="trim")
    s.walls(-3.4,0.0,1.1,4.5,12.6,14.8,mat="trim")
    s.pyramid(-1.7,2.8,2.0,2.0,14.8,17.0)
    s.steps(((-9.26,-14.32),(9.75,-14.32)),0.5,w=2.4,top=0.55,n=3)
def build():
    s=UVSculptor(PTS,T,_th); _stage1(s); _stage2(s); _stage3(s)
    # stage-5: steep slate mansard + dormers, open cupola, verandah S/E/N + porte-cochere, arched windows, 8 chimneys, bracketed cornice
    s.roof_hip(-10.7,11.2,-14.45,20.05,10.95,13.85,2.1)   # steep mansard slope
    s.roof_hip(-8.65,9.15,-12.4,18.0,13.85,14.75,3.2)     # mansard cap
    s.band(-10.56,11.05,-14.32,19.93,10.35,11.0,mat="trim",off=0.17)  # bracketed cornice band
    s.brackets(((11.05,-13.5),(11.05,19.1)),10.45,n=18); s.brackets(((-10.56,-13.5),(-10.56,19.1)),10.45,n=18)
    for v in (-10.0,-3.0,4.0,11.0,17.0):
        s.dormer(10.35,v,"E",10.8,w=1.3,h=1.85); s.dormer(-9.85,v,"W",10.8,w=1.3,h=1.85)
    for u in (-6.0,0.25,6.5):
        s.dormer(u,-13.6,"S",10.8,w=1.3,h=1.85); s.dormer(u,19.2,"N",10.8,w=1.3,h=1.85)
    s.walls(-3.65,-0.0,0.85,4.75,12.35,14.9,mat="trim")    # cupola, enlarged/open
    for seg in [((-3.65,0.85),(-0.0,0.85)),((-3.65,4.75),(-0.0,4.75)),((-3.65,0.85),(-3.65,4.75)),((-0.0,0.85),(-0.0,4.75))]:
        s.win(seg,0.5,1.25,12.75,14.55,kind="arch")
    s.band(-3.65,0.0,0.85,4.75,14.85,15.25,mat="trim",off=0.15)
    s.pyramid(-1.82,2.8,2.25,2.25,15.25,17.35)
    s.box(-1.9,-1.74,2.72,2.88,17.3,18.1,mat="accent")     # finial
    for u in (-8.2,-3.4,3.4,8.4):                          # eight brick chimneys
        for v in (-8.5,13.5): s.chimney(u,v,12.3,15.1,w=0.95,mat="accent")
    s.box(11.05,13.45,-13.6,19.2,3.55,3.85,mat="trim")     # east verandah, full length
    s.roof_shed_u(11.0,13.6,-13.7,19.3,4.5,3.85)
    for v in (-12.8,-7.6,-2.4,2.8,8.0,13.2,18.4): s.box(13.05,13.45,v-0.2,v+0.2,0,3.85,mat="trim")
    s.rail(((13.4,-13.4),(13.4,19.0)),0.15,0.95,n=24)
    s.box(-8.4,11.05,19.93,22.15,3.55,3.85,mat="trim")     # north verandah, partial
    for u in (-7.6,-2.4,2.8,8.0,10.6): s.box(u-0.2,u+0.2,21.75,22.15,0,3.85,mat="trim")
    s.rail(((-8.2,22.05),(10.9,22.05)),0.15,0.95,n=14)
    s.box(-4.6,5.1,-18.6,-14.32,3.75,4.1,mat="roof")       # porte-cochere, main entrance
    s.box(-4.6,5.1,-18.6,-14.32,3.45,3.75,mat="trim")
    for u in (-4.15,0.25,4.65): s.box(u-0.22,u+0.22,-18.45,-18.0,0,3.75,mat="trim")
    for v in (-10.5,-4.5,1.5,7.5,13.5,17.5):               # tall arched windows, east
        for z0,z1 in [(0.7,3.9),(4.7,7.7),(8.5,10.75)]: s.win(((11.05,v-1.05),(11.05,v+1.05)),0.5,1.4,z0,z1,kind="arch")
    for u in (-7.5,-2.5,2.5,7.5):
        for z0,z1 in [(0.7,3.9),(4.7,7.7)]: s.win(((u-1.05,-14.32),(u+1.05,-14.32)),0.5,1.4,z0,z1,kind="arch")
    for seg in [((-14.2,8.2),(-14.2,19.0)),((-15.0,8.2),(-15.0,19.0))]:  # kitchen wing
        for t in (0.2,0.5,0.8):
            for z0,z1 in [(0.7,3.2),(4.1,6.6)]: s.win(seg,t,1.3,z0,z1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 11.0m, total 17.0m; Overture height 13.8; form/bays from nomination evidence in README.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
