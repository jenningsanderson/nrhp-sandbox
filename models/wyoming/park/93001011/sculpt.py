#!/usr/bin/env python3
"""Pioneer School, Co. Rd. 1-AG north of Badger Basin, Clark (93001011).
Evidence read/seen: NPS nomination Section 7 + Photos (1992: front,
front+side, side+rear, rear, entrance detail, playground), fetched to
shared Wyoming NPS cache 2026-12-30. 1914 Curtis Oehme, large
rectangular 1.5-story wood-frame school on concrete daylight basement,
faces south, medium hipped roof over one-room classroom + 1956 music
room addition on north, gabled roof over 1953 east-end two-room
teacherage, entrance + bell tower between classroom and teacherage
facing south, white paint/dark green trim (originally brick red), wood
lap siding, wood shingle roof (asphalt on rear addition), bank of three
double windows added south classroom wall 1956, two west windows
covered, high ceilings, multi-paned window banks. Photos: pedimented
entry porch with PIONEER SCHOOL sign, louvered bell cupola with
pyramidal cap + finial, tall south classroom windows, lower teacherage
east, long low music-room addition north, brick chimney, raised
basement, entry stairs with railings.
MATCH: candidates 9e067a22 (78 m2, 15.5 m, notched SE) + 5cdbec70
(15 m2 east fragment) are ML splits of one long E-W building
(combined ~18x7 m); primary GERS 9e067a22, both in FOOTPRINTS.
North music room is outside both polygons. footprintProblem: too-small.
Anchor = primary ring vertex-mean, never NRHP point. No arguments;
writes candidate.gltf (= rounds/stage-5.gltf, byte-identical copy) and
leaves rounds/stage-1..3.gltf untouched. Stage 5 is the fix round
after the independent judge HELD stage 3 at mean 3.40
(footprintProblem too-small): teacherage bulk reduced (lower eave/
ridge, narrower depth, south face set back behind the classroom
front) so classroom + bell tower dominate; white clapboard palette
raised to near-white with dark-green accent eave bands/corner boards
so white-with-green-trim reads; pedimented entry porch modelled with
columns, gable pediment and a lettered PIONEER SCHOOL sign board
(glyph blocks); the two west classroom windows covered/boarded as
documented instead of open glazing. No generator, no photo textures,
no Mapillary, no Overpass. PENDING-REJUDGE."""
FOOTPRINTS=[
 {'gersId': '9e067a22-83e1-4441-b194-be3758316d73', 'version': 4, 'outline': [[-109.0840771, 44.9729898], [-109.0842326, 44.9729905], [-109.0842332, 44.972926], [-109.0841195, 44.9729255], [-109.0841193, 44.9729521], [-109.0840774, 44.9729519], [-109.0840771, 44.9729898]]},
 {'gersId': '5cdbec70-b6dd-4a31-93f3-7776f425de84', 'version': 4, 'outline': [[-109.0840058, 44.9729918], [-109.0840592, 44.9729895], [-109.0840565, 44.9729581], [-109.0840031, 44.9729604], [-109.0840058, 44.9729918]]},
]
import sys
from pathlib import Path
REF="93001011"; NAME="Pioneer School"
GERS="9e067a22-83e1-4441-b194-be3758316d73"
ANG=0; EAVE=4.8; TOTAL=9.6
WALL=[0.88,0.86,0.80,1]; ROOF=[0.32,0.27,0.23,1]; ACCENT=[0.14,0.24,0.22,1]; TEXTURE="clapboard"
ANCHOR=(-109.08414318333332, 44.97295596666667)
WKB="01030000000100000007000000ecb5ea8461455bc0b92b05ee8a7c46407490211164455bc0cb68e4f38a7c464032cfa51364455bc0ccb6d3d6887c46402d5dc13662455bc0e4f8a1d2887c4640989dea3562455bc08a09c5b1897c46404bd52c8661455bc0608a17b0897c4640ecb5ea8461455bc0b92b05ee8a7c4640"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# Combined envelope x[-7.1,11.1] y[-3.4,4.0]; classroom W, entry/bell
# centre, teacherage E, music room N (outside polygons).
def build(stage=5):
    fix=stage>=5          # stage-5 judge-fix round; stages 1-3 unchanged
    # Teacherage: stage 5 lower/narrower/set back (bulk down).
    TX1,TY0,TY1,TE,TR=(10.6,-2.0,2.8,2.85,4.3) if fix else (10.8,-2.6,3.6,3.4,5.3)
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    # Stage 1 massing
    s.walls(-7.1,0.5,-3.4,3.8,0,EAVE)                   # classroom block
    s.roof_hip(-7.1,0.5,-3.4,3.8,EAVE,7.1,2.6,over=0.45)
    s.walls(0.5,3.2,-3.9,3.8,0,5.2)                     # entry/bell tower block
    s.roof_gable(0.5,3.2,-3.9,3.8,5.2,6.6,axis="v",over=0.35)
    s.walls(1.05,2.65,-1.2,0.6,6.2,7.9)                 # bell cupola
    s.pyramid(1.85,-0.3,1.05,1.15,7.9,9.3)
    s.walls(3.2,TX1,TY0,TY1,0,TE)                       # teacherage east
    s.roof_gable(3.2,TX1,TY0,TY1,TE,TR,axis="u",over=0.4)
    s.walls(-6.5,0.5,3.8,6.3,0,3.0)                     # music room north addition
    s.roof_hip(-6.5,0.5,3.8,6.3,3.0,4.3,1.8,over=0.35)
    if fix: s.chimney(4.4,1.7,2.6,6.1,w=0.85,mat="wall")
    else: s.chimney(4.2,2.6,3.4,6.8,w=0.85,mat="wall")   # brick chimney (photo)
    if stage<2: return s
    # Stage 2 openings: south classroom bank of three double windows
    south=((-7.1,-3.4),(0.5,-3.4))
    for x in (-5.6,-3.3,-1.0):
        s.win(south,(x+7.1)/7.6,1.7,1.9,4.3)
    if fix:
        # Two west windows covered/boarded as documented (Section 7):
        # white boarded panels with horizontal boarding strips.
        for t in (0.35,0.68):
            s.win(((-7.1,3.8),(-7.1,-3.4)),t,1.1,2.0,4.0,mat="wall")
            yc=3.8-7.2*t
            for z in (2.35,3.0,3.65):
                s.box(-7.32,-7.1,yc-0.68,yc+0.68,z,z+0.17,"trim")
    else:
        s.win(((-7.1,3.8),(-7.1,-3.4)),0.35,1.1,2.0,4.0)    # west windows
        s.win(((-7.1,3.8),(-7.1,-3.4)),0.68,1.1,2.0,4.0)
    # entry door south + steps + pediment sign band
    s.win(((0.5,-3.9),(3.2,-3.9)),0.5,1.15,1.15,3.5,"door")
    s.steps(((0.5,-4.05),(3.2,-4.05)),0.5,w=1.7,top=1.15,n=5)
    if fix:
        # Pedimented entry porch: deck, columns, gable pediment and a
        # lettered PIONEER SCHOOL sign board (dark-green glyph blocks).
        s.box(0.55,3.15,-4.85,-3.85,0.95,1.15,"trim")
        for x in (0.8,2.9): s.column(x,-4.6,1.15,3.95,r=0.11,mat="trim")
        s.roof_gable(0.55,3.15,-4.85,-3.8,3.95,4.75,axis="v",over=0.12)
        s.box(0.5,3.2,-4.98,-4.82,3.42,3.95,"trim")      # sign board
        for i,ch in enumerate("PIONEER SCHOOL"):
            if ch==" ": continue
            x=0.63+i*0.185
            s.box(x,x+0.115,-5.04,-4.96,3.57,3.82,"accent")
    else:
        s.box(0.65,3.05,-4.15,-3.85,3.75,4.25,"trim")        # sign board
    for seg in (((1.05,-1.2),(2.65,-1.2)),((2.65,-1.2),(2.65,0.6)),
                ((2.65,0.6),(1.05,0.6)),((1.05,0.6),(1.05,-1.2))):
        s.win(seg,0.5,1.05,6.45,7.65)                    # louvered cupola openings
    # teacherage south/east windows, music room north windows
    for x in (5.2,7.4,9.6):
        s.win(((3.2,TY0),(TX1,TY0)),(x-3.2)/(TX1-3.2),1.15,
              1.25 if fix else 1.5,2.55 if fix else 2.9)
    for y in ((-1.0,1.2) if fix else (-1.2,1.4)):
        s.win(((TX1,TY0),(TX1,TY1)),(y-TY0)/(TY1-TY0),1.05,
              1.25 if fix else 1.5,2.55 if fix else 2.9)
    for x in (-5.2,-3.0,-0.8):
        s.win(((-6.5,6.3),(0.5,6.3)),(x+6.5)/7.0,1.5,1.4,2.7)
    # daylight basement windows
    for x in (-5.5,-2.5,5.5,8.5):
        seg=south if x<0 else ((3.2,TY0),(TX1,TY0))
        s.win(seg,(x+7.1)/7.6 if x<0 else (x-3.2)/(TX1-3.2),0.95,0.35,1.05)
    if stage<3: return s
    # Stage 3 materials: concrete basement, eave/cornice bands, corner
    # boards, cupola finial, entry railings, covered west window panels
    s.band(-7.1,0.5,-3.4,3.8,0,1.15,mat="trim",off=0.07)
    s.band(3.2,TX1,TY0,TY1,0,0.8,mat="trim",off=0.07)
    s.band(-7.1,0.5,-3.4,3.8,4.5,4.85,mat="trim",off=0.14)
    s.band(3.2,TX1,TY0,TY1,TE-0.25,TE+0.05,mat="trim",off=0.12)
    s.band(-6.5,0.5,3.8,6.3,2.75,3.05,mat="trim",off=0.12)
    for (x,y) in ((-7.1,-3.4),(-7.1,3.8),(TX1,TY0),(TX1,TY1)):
        s.box(x-0.14,x+0.14,y-0.14,y+0.14,0,TE if x>3 else EAVE,
              "accent" if fix else "trim")   # dark-green corner boards
    if fix:
        # Dark-green trim bands under each eave (white/green identity).
        s.band(-7.1,0.5,-3.4,3.8,4.32,4.5,mat="accent",off=0.1)
        s.band(3.2,TX1,TY0,TY1,TE-0.42,TE-0.25,mat="accent",off=0.09)
        s.band(-6.5,0.5,3.8,6.3,2.58,2.75,mat="accent",off=0.09)
        s.band(0.5,3.2,-3.9,3.8,4.95,5.2,mat="accent",off=0.08)
    s.cyl(1.85,-0.3,0.07,9.3,9.6,mat="trim",seg=8)       # finial
    for x in (0.95,2.75):                                # entry stair railings
        s.box(x-0.05,x+0.05,-5.1,-3.95,0.5,1.75,"trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Photo-estimated: classroom eave 4.8 m hip ridge 7.1 m, teacherage ridge 5.3 m, bell cupola cap/finial 9.6 m; Overture height 3.31 m is ML fragment only.")
# Stage-5 palette: white clapboard near-white (texture carries colour,
# white factor), shingle roof lightened, dark-green trim/glazing.
SPEC5=ModelSpec(REF,NAME,GERS,[0.99,0.99,0.96,1],[0.44,0.38,0.32,1],
 [0.10,0.32,0.24,1],TEXTURE,EAVE,TOTAL,
 "Photo-estimated: classroom eave 4.8 m hip ridge 7.1 m, lowered teacherage ridge 4.3 m, bell cupola cap/finial 9.6 m; Overture height 3.31 m is ML fragment only.")
if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    print(write_model(SPEC5,build(5).B.g,HERE,"candidate",stage=5,
        wall_color_from_stage=1,wall_color=[1,1,1,1],
        extras={"stage":5,"status":"pending-rejudge","footprintProblem":"too-small",
                "held":True,
                "heldReason":"pending-rejudge after stage-5 fix (judge mean 3.40 HELD); two ML fragments of one building, north music room outside polygons; anchor unverified"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
