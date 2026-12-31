#!/usr/bin/env python3
"""Roosevelt School, 140 E. K St, Casper (96001633).
Evidence read/seen: NPS nomination Section 7 + Photos (1994: east front,
east entrance, west rear + south side, south side, west rear), fetched to
shared Wyoming NPS cache 2026-12-30. 1922 south wing / 1924 centre+north
wing, red brick, central-block-with-wings, original building 135'5" along
east/west elevations x 70'8" along north/south (41.3 x 21.5 m), two levels
entered between floors. East front: projecting centre resembling portico,
concrete steps, canopy with hipped tile roof, double doors + sidelites +
brick pilasters, two windows above canopy, limestone ROOSEVELT SCHOOL panel,
parapet capped as plain pediment; brick frieze with plaster diamonds courses
round whole building, limestone coping. East wings: two window groups per
level, south groups of 3, north groups of 4 (narrower, limestone slip sills),
concrete footing as continuous lower sill; south-wing door+window to heating
room by centre. South elevation mirrors east: central entrance (original
main, flagpole moved here), name stone with fleurettes, only windows above
canopy + small window in centre projection side, wings with recessed
diagonal/diamond ornamental brickwork instead of windows. West: later
administrative/elevator addition projecting two stories at wall dropping to
one story west/north, six-lite windows, glass canopy entrance south; south
group of 3 retained; north portion groups of 4 above, service doors below,
1959 boiler/kitchen extension. North: 1959 non-contributing gymnasium/
auditorium (similar red brick, plain) obscures original north elevation at
ground level via single-story foyer; frieze + single centre second-story
window visible above. Tall brick chimney behind centre (photos).
MATCH: NRHP point (-106.32428,42.86629) is ~545 m north of the school and
its score-0 candidates are houses 277 m away -- rejected. Published address
coordinates 42.86139,-106.32389 land on Overture footprint 4b636f8d, a
merged polygon (33.7x56.9 m bbox) containing original block + north gym +
west addition; modelled as those three masses inside it; footprintProblem
wrong-shape (stepped union outline, not the original rectangle). Origin =
footprint ring vertex-mean, never NRHP point. No arguments; writes
candidate.gltf beside itself and copies it to rounds/stage-5.gltf (stages
1-3 not rewritten). Stage 5 (judge fix, mean 3.2 HELD): gym given foyer
glazing, high window rhythm, brick pilaster strips and coping contrast;
south diamond discs replaced by flush recessed diamond brickwork (dark
diamond ring, brick centre); solid frieze band replaced by brick frieze
with plaster diamond ticks; east/south pediments, entrance pilasters and
name panels strengthened (lettering as ticks); west addition windows/
coping added; brick texture carries wall colour (no near-white wash).
No generic generator, no photo textures, no Mapillary. Held, pending
independent re-judge."""
FOOTPRINTS=[
 {'gersId': '4b636f8d-1bab-4faa-b232-88b020a9c721', 'version': 3, 'outline': [[-106.324192, 42.861123], [-106.323895, 42.861119], [-106.323887, 42.861469], [-106.323815, 42.861468], [-106.323812, 42.86163], [-106.324147, 42.861633], [-106.324149, 42.861541], [-106.324197, 42.861542], [-106.324199, 42.861471], [-106.324121, 42.86147], [-106.324124, 42.861311], [-106.324207, 42.861312], [-106.32421, 42.8612], [-106.324191, 42.861199], [-106.324192, 42.861123]]},
]
import sys
from pathlib import Path
REF="96001633"; NAME="Roosevelt School"
GERS="4b636f8d-1bab-4faa-b232-88b020a9c721"
ANG=0; EAVE=9.2; TOTAL=10.6
WALL=[0.34,0.17,0.12,1]; ROOF=[0.32,0.30,0.29,1]; ACCENT=[0.16,0.19,0.23,1]; TEXTURE="brick"
ANCHOR=(-106.3240819,42.861392)
WKB="0103000000010000000f000000fd67cd8fbf945ac0ad6a4947396e4540a01518b2ba945ac06c7bbb25396e45405f268a90ba945ac048c2be9d446e454012bd8c62b9945ac078465b95446e45405a83f755b9945ac051a04fe4496e45402d060fd3be945ac0c2137afd496e4540fe8172dbbe945ac0e294b9f9466e4540861dc6a4bf945ac0b2101d02476e4540569929adbf945ac0e9b985ae446e454099bc0166be945ac0183e22a6446e454051f69672be945ac0b05758703f6e45409888b7cebf945ac080d3bb783f6e454050c24cdbbf945ac058a835cd3b6e454015aa9b8bbf945ac0882cd2c43b6e4540fd67cd8fbf945ac0ad6a4947396e4540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# Local frame (anchor = merged ring vertex-mean): original block x[-5.6,15.9]
# (21.5 m) y[-30,11.3] (41.3 m); centre bay at y~-9.4; gym north y[11.3,26.6]
# x[-5.3,22.1]; west addition x[-10.4,-5.6] y[-21,8.6] stepped.
MX0,MX1,MY0,MY1=-5.6,15.9,-30.0,11.3
EAST=((MX1,MY0),(MX1,MY1)); SOUTH=((MX0,MY0),(MX1,MY0)); WEST=((MX0,MY1),(MX0,MY0))
CY=-9.4  # centre-bay axis

def build(stage=5):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(0,0)
    # Stage 1 massing: original block, projecting centres E+S, gym, west addition.
    s.box(MX0,MX1,MY0,MY1,0,EAVE,"wall")
    s.box(MX1-0.2,MX1+1.1,CY-4.2,CY+4.2,0,TOTAL-0.7,"wall")   # east centre projection
    s.box(1.0,9.3,MY0-1.1,MY0+0.2,0,TOTAL-0.7,"wall")         # south centre projection
    s.box(-5.3,22.1,11.3,26.6,0,7.4,"wall")                   # 1959 gym/auditorium
    s.box(MX1,22.1,8.4,11.3,0,3.6,"wall"); s.box(MX1,22.1,8.4,11.3,3.6,3.85,"roof")                     # single-story foyer link
    s.box(-10.4,MX0,-8.9,8.6,0,4.6,"wall")                    # west addition, 1 story
    s.box(-8.6,MX0,-8.9,8.6,4.6,8.4,"wall")                   # west addition, 2nd story at wall
    s.box(MX0,MX1,MY0,MY1,EAVE-0.2,EAVE+0.1,"roof")
    s.box(-5.3,22.1,11.3,26.6,7.2,7.5,"roof")
    s.chimney(2.0,CY+3.0,EAVE,15.5,w=1.3,mat="wall")          # tall chimney (photos)
    if stage<2: return s
    # Stage 2 openings. East front: south wing groups of 3, north groups of 4.
    for gy in (-24.5,-17.5):
        for dy in (-2.2,0,2.2):
            s.win(((MX1,gy+dy-1),(MX1,gy+dy+1)),0.5,1.5,1.2,3.9,"rect")
            s.win(((MX1,gy+dy-1),(MX1,gy+dy+1)),0.5,1.5,5.2,7.9,"rect")
    for gy in (-1.5,5.5):
        for dy in (-3.0,-1.0,1.0,3.0):
            s.win(((MX1,gy+dy-1),(MX1,gy+dy+1)),0.5,1.25,1.2,3.9,"rect")
            s.win(((MX1,gy+dy-1),(MX1,gy+dy+1)),0.5,1.25,5.2,7.9,"rect")
    # East centre entrance: steps to between-floors entry, canopy, doors, pair above.
    s.steps(((MX1+3.4,CY-2.2),(MX1+3.4,CY+2.2)),0.5,w=3.6,top=1.7,n=6)
    s.win(((MX1+1.1,CY-2.4),(MX1+1.1,CY+2.4)),0.5,2.4,1.7,4.4,"door")
    s.roof_hip(MX1-0.1,MX1+2.3,CY-3.2,CY+3.2,4.6,5.5,1.0,over=0.1,mat="roof")  # hipped tile canopy
    for dy in (-1.4,1.4):
        s.win(((MX1+1.1,CY+dy-1),(MX1+1.1,CY+dy+1)),0.5,1.6,5.6,8.0,"rect")
    # South centre entrance mirrored; wings blank (ornamental brick stage 3).
    s.steps(((3.0,MY0-3.4),(7.3,MY0-3.4)),0.5,w=3.6,top=1.7,n=6)
    s.win(((2.7,MY0-1.1),(7.6,MY0-1.1)),0.5,2.4,1.7,4.4,"door")
    s.roof_hip(1.8,8.5,MY0-2.3,MY0+0.1,4.6,5.5,1.0,over=0.1,mat="roof")
    for dx in (-1.4,1.4):
        s.win(((5.15+dx-1,MY0-1.1),(5.15+dx+1,MY0-1.1)),0.5,1.6,5.6,8.0,"rect")
    # West rear: south group of 3, north groups of 4 above, service doors below.
    for dy in (-2.2,0,2.2):
        s.win(((MX0,-25.5+dy-1),(MX0,-25.5+dy+1)),0.5,1.5,5.2,7.9,"rect")
        s.win(((MX0,-25.5+dy-1),(MX0,-25.5+dy+1)),0.5,1.5,1.2,3.9,"rect")
    for gy in (-1.5,5.5):
        for dy in (-3.0,-1.0,1.0,3.0):
            s.win(((MX0,gy+dy-1),(MX0,gy+dy+1)),0.5,1.25,5.2,7.9,"rect")
    s.win(WEST,0.30,1.1,0.1,2.5,"door"); s.win(WEST,0.18,1.1,0.1,2.5,"door")
    # West addition windows + south glass-canopy entrance; gym sparse.
    for y in (-5,0,5):
        s.win(((-10.4,y-1.2),(-10.4,y+1.2)),0.5,1.7,1.3,3.6,"rect")
    s.win(((-9.5,-8.9),(-6.5,-8.9)),0.5,1.6,0.1,2.7,"door")
    if stage>=5:
        # West addition upper rhythm + coping (west-view legibility).
        for y in (-5,0,5):
            s.win(((-8.6,y-1.2),(-8.6,y+1.2)),0.5,1.7,5.2,7.6,"rect")
        s.band(-10.4,MX0,-8.9,8.6,4.35,4.6,mat="trim",off=0.08)
        s.band(-8.6,MX0,-8.9,8.6,8.15,8.4,mat="trim",off=0.08)
        s.box(-9.6,-6.4,-9.7,-8.9,2.85,3.02,"accent")     # entrance canopy
        # Gym/auditorium rhythm: high windows east/north/south, foyer
        # glazing/door east+south, so the 1959 block reads as gym+foyer,
        # not a blank slab. Exact gym fenestration is not in the
        # nomination photos; rhythm is inferred and labelled as such.
        for y in (15.5,19.0,22.5):
            s.win(((22.1,y-1),(22.1,y+1)),0.5,1.6,4.2,6.4,"rect")
            s.win(((-5.3,y-1),(-5.3,y+1)),0.5,1.6,4.2,6.4,"rect")  # gym west
        for x in (0,5.5,11,16.5,20.5):
            s.win(((x-1.1,26.6),(x+1.1,26.6)),0.5,1.7,3.6,6.2,"rect")
        for x in (18.0,20.6):
            s.win(((x-0.9,11.3),(x+0.9,11.3)),0.5,1.4,4.5,6.3,"rect")
        s.win(((22.1,13.2),(22.1,15.2)),0.5,1.8,0.1,3.0,"door")   # gym door E
        s.win(((22.1,8.7),(22.1,11.0)),0.5,1.9,0.7,3.1,"rect")    # foyer glazing E
        for x in (17.5,20.3):
            s.win(((x-1,8.4),(x+1,8.4)),0.5,1.7,0.7,3.1,"rect")   # foyer glazing S
        for y in (13.0,17.2,21.2,25.4):                            # gym pilasters E
            s.box(22.1,22.34,y-0.32,y+0.32,0,7.4,"wall")
        for x in (-3.0,2.8,8.6,14.4,20.0):                         # gym pilasters N
            s.box(x-0.32,x+0.32,26.6,26.84,0,7.4,"wall")
    else:
        for x in (2,9,16):
            s.win(((x-1.2,26.6),(x+1.2,26.6)),0.5,1.8,3.4,5.8,"rect")
        s.win(((22.1,15),(22.1,23)),0.5,2.2,0.1,3.0,"door")
    if stage<3: return s
    # Stage 3 materials/refinement: frieze, coping, pediments, name panels,
    # south diamond brickwork, concrete footing sill, pilasters.
    if stage>=5:
        # Brick frieze with plaster diamonds (not a solid cream band):
        # wall-material band + flush plaster diamond ticks round building.
        s.band(MX0,MX1,MY0,MY1,8.35,9.2,mat="wall",off=0.10)
        dia=[(-.5,8.78),(0,9.04),(.5,8.78),(0,8.52)]
        for a,b in [((MX1,MY0),(MX1,MY1)),((MX0,MY0),(MX1,MY0)),
                    ((MX0,MY1),(MX0,MY0)),((MX1,MY1),(MX0,MY1))]:
            L=abs(b[0]-a[0])+abs(b[1]-a[1]); n=int(L/1.7)
            for i in range(n):
                s.B.poly(s.T(*a),s.T(*b),(i+0.5)/n,0.52,dia,"trim",0.16)
    else:
        s.band(MX0,MX1,MY0,MY1,8.35,9.2,mat="trim",off=0.10)  # frieze (approx band)
    s.band(MX0,MX1,MY0,MY1,EAVE,EAVE+0.28,mat="trim",off=0.14)  # limestone coping
    s.prism([(MX0,MY0),(MX1,MY0),(MX1,MY1),(MX0,MY1)],0,1.05,mat="trim")  # concrete footing
    # Plain pediment caps over east/south centres (triangular prisms approx).
    s.roof_gable(MX1-0.2,MX1+1.1,CY-4.2,CY+4.2,TOTAL-0.7,TOTAL,axis="u",over=0.05,mat="wall",gable="wall")
    s.roof_gable(1.0,9.3,MY0-1.1,MY0+0.2,TOTAL-0.7,TOTAL,axis="v",over=0.05,mat="wall",gable="wall")
    s.box(MX1+1.02,MX1+1.22,CY-3.4,CY+3.4,8.05,8.6,"trim")    # ROOSEVELT SCHOOL panel E
    s.box(1.8,8.5,MY0-1.22,MY0-1.02,8.05,8.6,"trim")          # name panel S
    for dy in (-4.0,4.0):                                     # entrance pilasters
        s.box(MX1+0.9,MX1+1.25,CY+dy-0.35,CY+dy+0.35,0,4.6,"trim")
    if stage>=5:
        # South-wing recessed diagonal/diamond ornamental brickwork:
        # flush dark diamond ring with brick centre (not applied discs),
        # lattice grid over both south wings as in the south photo.
        for cx in (-2.2,12.5):
            for dx in (-2.7,-1.35,0,1.35,2.7):
                for h in (2.1,3.8,5.5,7.2):
                    seg=((cx+dx-0.55,MY0),(cx+dx+0.55,MY0))
                    s.B.poly(s.T(*seg[0]),s.T(*seg[1]),0.5,1.1,
                             [(-.5,h),(0,h+0.72),(.5,h),(0,h-0.72)],"roof",0.045)
                    s.B.poly(s.T(*seg[0]),s.T(*seg[1]),0.5,0.72,
                             [(-.5,h),(0,h+0.47),(.5,h),(0,h-0.47)],"wall",0.065)
        # Gym/foyer coping contrast.
        s.band(-5.3,22.1,11.3,26.6,7.4,7.78,mat="trim",off=0.16)   # gym coping
        s.band(MX1,22.1,8.4,11.3,3.6,3.92,mat="trim",off=0.12)     # foyer coping
        # Pediments/name panels/entrances strengthened: trim band under
        # each pediment, recessed name panel with lettering ticks (ticks,
        # not text), south entrance pilasters to match east, canopy fascia.
        s.box(MX1+0.85,MX1+1.3,CY-4.35,CY+4.35,8.68,8.92,"trim")
        s.box(0.85,9.45,MY0-1.3,MY0-0.85,8.68,8.92,"trim")
        s.box(MX1+1.18,MX1+1.3,CY-3.15,CY+3.15,8.14,8.51,"accent")
        s.box(2.05,8.25,MY0-1.3,MY0-1.18,8.14,8.51,"accent")
        for i in range(16):  # ROOSEVELT SCHOOL lettering ticks, east
            y=CY-2.9+i*0.39
            s.box(MX1+1.28,MX1+1.36,y,y+0.2,8.24,8.42,"trim")
        for i in range(16):  # lettering ticks, south
            x=2.3+i*0.39
            s.box(x,x+0.2,MY0-1.36,MY0-1.28,8.24,8.42,"trim")
        for dx in (-4.0,4.0):  # south entrance pilasters
            s.box(5.15+dx-0.35,5.15+dx+0.35,MY0-1.25,MY0-0.9,0,4.6,"trim")
        s.box(MX1+1.9,MX1+2.35,CY-3.25,CY+3.25,4.42,4.62,"trim")  # canopy fascia E
        s.box(1.75,8.55,MY0-2.35,MY0-1.9,4.42,4.62,"trim")        # canopy fascia S
    else:
        # South-wing recessed diamond ornamental brickwork: diamond discs grid.
        for cx in (-2.2,12.5):
            for dx in (-2.4,0,2.4):
                for h in (2.6,5.2,7.4):
                    s.win(((cx+dx-0.55,MY0-0.05),(cx+dx+0.55,MY0-0.05)),0.5,1.0,h-0.5,h+0.5,"disc",mat="trim")
        s.band(-5.3,22.1,11.3,26.6,7.4,7.65,mat="trim",off=0.08)  # gym coping
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights photo-estimated: two levels + parapet 9.2 m, centre pediment 10.6 m, gym 7.4 m; original plan documented 135'5\"x70'8\".")
if __name__=="__main__":
    # Stage 5 only: candidate.gltf beside this script, copied byte-identical
    # to rounds/stage-5.gltf; earlier rounds not rewritten. Brick texture
    # carries wall colour (no near-white wash); trim = limestone.
    import json, shutil
    print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,
        extras={"held":True,"stage":5,"footprintProblem":"wrong-shape",
                "heldReason":"stage-5 judge fix; stepped union outline original+gym+west addition (wrong-shape), masses modelled separately inside it; NRHP point 545m off; pending independent re-judge"}))
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    for m in d["materials"]:
        if m["name"]=="trim":  # limestone trim/coping
            m["pbrMetallicRoughness"]["baseColorFactor"]=[0.82,0.77,0.64,1]
    p.write_text(json.dumps(d,separators=(",",":")))
    (HERE/"rounds").mkdir(exist_ok=True)
    shutil.copyfile(p,HERE/"rounds"/"stage-5.gltf")
