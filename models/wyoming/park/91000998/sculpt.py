#!/usr/bin/env python3
"""Blair, Quintin, House, 5588 Greybull Hwy., Cody (91000998).
Evidence read/seen: NPS nomination Section 7 + Photos (1989: south side
across pond, east side, northeast side, living-room interiors), fetched
to shared Wyoming NPS cache 2026-12-30. Frank Lloyd Wright 1952, only
Wright work in Wyoming: low linear house on 4-ft grid, living room of
two superimposed ~24x32 ft rectangles at ~45 degrees, ashlar sandstone
+ full-height mullioned glass walls with mitred corners, large square
shed roof at 25% slope high at northeast wall, deep overhang, stone
masses protruding through roof, small stone piano bay in NE glass wall;
flat roof over rest to garage, horizontal wood siding, thick soffits;
south solarium (enlarged, kitchen/dining) with patio + low stone
planter wall; north covered walk from integrated carport to entry near
living room, very small angled north windows; double garage added by
former workshop, Taliesin-approved changes.
MATCH SCRUTINY: matches-file candidate 1c6b20d4 (score 0, 218 m from
NRHP point, 137 m2 rotated rectangle) is NOT used: extract search of
overture-wy-00039 around the published exact location
44.509391,-109.001237 found OSM polygon 0aa0c576 whose ring vertex-mean
is that location; 33x35 m envelope, 771 m2, diagonal SE living-room
edge, north wing and west leg. That is the house; polygon also takes
in garage/carport/terraces/roof overhangs, so masses are modelled
separately inside it and it is not filled. footprintProblem: too-big.
Anchor = ring vertex-mean, never NRHP point. No arguments; writes
candidate.gltf (= rounds/stage-5.gltf, byte-identical copy) and leaves
rounds/stage-1..3.gltf untouched. Stage 5 is the fix round after the
independent judge HELD stage 3 at mean 2.80 (footprintProblem
too-big): the single roof lid is split -- a smaller, steeper shed roof
confined to the living room, high at the NE glass, with thick trim
fascia, and visibly lower separate flat roofs with soffits over the
north/west/central/solarium wings; living glass is continuous
full-height mullioned walls (4-ft grid mullions, mitred corners, only
stone sill/piers/piano bay breaking it) rising to ~15 ft at NE; piano
bay, entry + covered walk, carport/garage leg and solarium planter
made legible; ashlar sandstone (wall texture) differentiated from
pale horizontal wood siding (trim + dark siding bands) on the wings.
No generator, no photo textures, no Mapillary, no Overpass.
PENDING-REJUDGE."""
FOOTPRINTS=[{'gersId': '0aa0c576-506a-43cf-8303-0d53fd8afe09', 'version': 1, 'outline': [[-109.0011121, 44.509529], [-109.0012006, 44.5094812], [-109.0012281, 44.5094669], [-109.0012944, 44.5095004], [-109.0013883, 44.5095061], [-109.0014125, 44.5093416], [-109.0013588, 44.509332], [-109.0013749, 44.5092287], [-109.0011576, 44.5092173], [-109.0010262, 44.5092938], [-109.0011094, 44.5093665], [-109.0010188, 44.5094305], [-109.0011121, 44.509529]]}]
import sys
from pathlib import Path
REF="91000998"; NAME="Blair, Quintin, House"
GERS="0aa0c576-506a-43cf-8303-0d53fd8afe09"
ANG=0; EAVE=3.1; TOTAL=6.4
WALL=[0.72,0.58,0.42,1]; ROOF=[0.25,0.23,0.21,1]; ACCENT=[0.16,0.28,0.34,1]; TEXTURE="ashlar"
ANCHOR=(-109.001223475, 44.50939116666667)
WKB="0103000000010000000d00000050487c3812405bc08aae0b3f38414640146faeab13405bc0a3f611ae364146408555061f14405bc07ff21c3636414640c06a1b3515405bc043a6214f3741464036c6f3be16405bc0674ef27e374146408f53742417405bc0043f051b32414640f563384316405bc034677dca3141464042a2bf8616405bc0a157f2672e414640148953f712405bc05a0751082e4146401bdc31d010405bc01d870b8a30414640f72d292d12405bc0c896e5eb32414640982b28b110405bc0df8ac4043541464050487c3812405bc08aae0b3f38414640"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# Envelope local x[-15,16.3] y[-19.2,15.2]. Living room diagonal SE,
# flat-roof bedroom/work wing north, garage/carport leg west, solarium S.
LIV=[(1,-17.5),(13.5,-10),(8.5,-1),(14.5,4.5),(7,11),(0,4)]
def build_fix():
    """Stage 5 hand-sculpted fix (see docstring); stages 1-3 unchanged."""
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=(7,-3)
    # Living room: stone sill slab, continuous full-height mullioned
    # glass on SE/NE/E/NE-top edges rising toward the high NE wall
    # (~15 ft = 4.6 m), mitred corners (no corner piers in the glass).
    s.prism(LIV,0,0.35,mat="wall",cap="trim")
    glass=[((1,-17.5),(13.5,-10),3.15),((13.5,-10),(10.8,-5.5),3.55),
           ((10.8,-5.5),(8.5,-1),4.05),((8.5,-1),(11.5,1.8),4.4),
           ((11.5,1.8),(14.5,4.5),4.6),((14.5,4.5),(10.8,7.8),4.6),
           ((10.8,7.8),(7,11),4.35)]
    for p,q,top in glass:
        s.seg(p,q,0.35,top,mat="accent")
        for z in (1.25,2.45):
            if top>z+0.4: s.seg(p,q,z,z+0.09,mat="roof",off=0.04)
        n=max(2,int(((q[0]-p[0])**2+(q[1]-p[1])**2)**0.5/1.22))  # 4-ft grid
        for i in range(1,n):
            x=p[0]+(q[0]-p[0])*i/n; y=p[1]+(q[1]-p[1])*i/n
            s.box(x-0.05,x+0.05,y-0.05,y+0.05,0.35,top,"roof")  # mullions
    # NW living wall: stone below, clerestory glass above; W wall stone.
    s.seg((7,11),(0,4),0,3.0,mat="wall"); s.seg((7,11),(0,4),3.0,4.2,mat="accent")
    for i in range(1,8):
        x=7-7*i/8; y=11-7*i/8
        s.box(x-0.05,x+0.05,y-0.05,y+0.05,3.0,4.2,"roof")
    s.seg((0,4),(1,-17.5),0,3.0,mat="wall")
    # Stone piers only where documented masses break the glass.
    for (x,y) in ((1,-17.5),(7,11)):
        s.box(x-0.5,x+0.5,y-0.5,y+0.5,0,3.3,"wall")
    # Shed roof confined to the living room, steep, high at NE, deep
    # overhang with thick pale fascia/soffit edge on all four sides.
    A,B,C,D=(0.6,-18.3,3.35),(14.4,-11.0,4.05),(15.4,5.4,5.75),(6.3,12.0,5.55)
    s.B.roof_quad("roof",(s.T(A[0],A[1]),A[2]),(s.T(B[0],B[1]),B[2]),
                  (s.T(C[0],C[1]),C[2]),(s.T(D[0],D[1]),D[2]))
    for p,q in ((A,B),(B,C),(C,D),(D,A)):
        for i in range(5):
            a=(p[0]+(q[0]-p[0])*i/5,p[1]+(q[1]-p[1])*i/5)
            b=(p[0]+(q[0]-p[0])*(i+1)/5,p[1]+(q[1]-p[1])*(i+1)/5)
            h=p[2]+(q[2]-p[2])*(i+0.5)/5
            s.seg(a,b,h-0.38,h-0.02,mat="trim",off=0.03)
    # Separate lower flat-roof wings: pale horizontal wood siding
    # (trim walls + dark siding bands), thick soffit slabs, each roof
    # stopping short of the living-room shed roof.
    wings=[(-13,2,5,12.5,2.85,(-13.5,2.5,4.5,13.0,3.12)),      # north
           (-14.5,-8,-17,12,2.8,(-15.0,-7.5,-17.6,12.6,3.05)), # garage leg
           (-8,2,-10,5,2.8,(-8.4,2.4,-10.4,5.4,3.02)),         # central
           (-8,0.2,-17,-10,2.6,(-8.4,0.6,-17.5,-9.6,2.85))]    # solarium
    for (x0,x1,y0,y1,h,(rx0,rx1,ry0,ry1,rh)) in wings:
        s.B.c=((x0+x1)/2,(y0+y1)/2)
        s.walls(x0,x1,y0,y1,0,h,mat="trim")
        s.box(rx0,rx1,ry0,ry1,h,rh,"roof")
        s.box(rx0+0.18,rx1-0.18,ry0+0.18,ry1-0.18,rh,rh+0.045,"trim")  # flat deck
        s.band(rx0,rx1,ry0,ry1,h-0.22,h,mat="trim",off=0.03)   # soffit
        for z in (0.75,1.5,2.25):
            if z<h-0.3: s.band(x0,x1,y0,y1,z,z+0.09,mat="roof",off=0.035)
    s.B.c=(7,-3)
    # Stone masses through the shed roof; stone piano bay in NE glass.
    s.chimney(1.5,1.5,2.8,6.4,w=1.7,mat="wall")
    s.chimney(-3,-5,2.6,4.9,w=1.3,mat="wall")
    s.prism([(9.8,-5.2),(13.9,-2.7),(11.0,1.0)],0,3.3,mat="wall",cap="trim")
    s.win(((13.9,-2.7),(11.0,1.0)),0.5,0.55,0.5,2.9)
    # Solarium continuous south glass, patio and low stone planter.
    s.seg((-7.6,-17),(0.0,-17),0.3,2.45,mat="accent")
    for x in (-6.4,-5.2,-4.0,-2.8,-1.6,-0.4):
        s.box(x-0.05,x+0.05,-17.06,-16.94,0.3,2.45,"roof")
    s.box(-8,0.2,-18.0,-17.0,0,0.14,"trim")                    # patio
    s.box(-8,0.2,-18.6,-18.05,0,0.8,"wall")                    # planter
    s.box(-8.1,0.3,-18.7,-17.95,0.8,0.92,"trim")
    # North entry + covered walk from carport, small angled windows.
    for x in (-11,-8,-5,-2):
        s.win(((-13,12.5),(2,12.5)),(x+13)/15,0.8,1.7,2.55)
    s.win(((-13,12.5),(2,12.5)),(0.8+13)/15,1.15,0.1,2.5,"door")
    s.box(1.6,2.3,12.3,13.0,0,3.0,"wall")                      # entry pier
    s.box(-13,2.2,12.7,14.0,0,0.14,"trim")                     # walk slab
    for x in (-12,-9,-6,-3,0):
        s.column(x,13.7,0,2.55,r=0.13,mat="roof")
    s.box(-13,2.2,12.5,14.2,2.55,2.78,"roof")                  # walk roof
    s.box(-13,2.2,14.15,14.28,2.38,2.78,"trim")                # walk fascia
    s.box(-8.12,-7.9,7.5,11.8,0.15,2.45,"accent")              # carport open
    # Garage door (panelled) + west leg windows.
    s.win(((-14.5,-17),(-8,-17)),0.5,4.8,0.05,2.35,"door")
    for z in (0.8,1.6):
        s.box(-13.8,-8.7,-17.2,-17.06,z,z+0.09,"trim")
    for y in (-12,-6,0,6):
        s.win(((-14.5,-17),(-14.5,12)),(y+17)/29,1.0,1.5,2.5)
    return s
def build(stage=5):
    if stage>=5: return build_fix()
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    # Stage 1 massing
    s.prism(LIV,0,3.0,mat="wall")                       # living room stone/glass block
    # large square shed roof, low SW to high NE, deep overhang
    s.B.roof_quad("roof",(s.T(0,-18.5),3.6),(s.T(14.5,-10.5),3.6),
                  (s.T(15.5,4),5.9),(s.T(5.5,9),5.9))
    s.walls(-13,2,5,12.5,0,EAVE)                        # north flat-roof wing
    s.box(-13.6,2.6,4.4,13.1,EAVE,3.5,"roof")           # thick soffit slab
    s.walls(-14.5,-8,-17,12,0,3.0)                      # west garage/carport leg
    s.box(-15,-7.4,-17.6,12.6,3.0,3.4,"roof")
    s.walls(-8,2,-10,5,0,3.0)                           # central connecting wing
    s.box(-8.5,2.5,-10.5,5.5,3.0,3.35,"roof")
    s.walls(-8,1,-17,-10,0,2.8)                         # south solarium/bedroom wing
    s.box(-8.5,1.5,-17.6,-9.4,2.8,3.15,"roof")
    s.chimney(1.5,1.5,3.0,6.4,w=1.6,mat="wall")          # stone mass through roof
    s.chimney(-3,-5,2.8,5.2,w=1.3,mat="wall")
    if stage<2: return s
    # Stage 2 openings: full-height glass SE/SW living walls, mullion rhythm
    se=((1,-17.5),(13.5,-10)); ne=((13.5,-10),(8.5,-1)); e2=((8.5,-1),(14.5,4.5))
    for seg in (se,ne,e2):
        for t in (0.18,0.38,0.58,0.78):
            s.win(seg,t,1.7,0.25,3.1)
    # stone piano bay jutting from NE glass wall
    s.prism([(10.5,-4.5),(13,-2.5),(11,0.5)],0,2.6,mat="wall")
    # solarium south glass + patio planter wall
    for x in (-6.5,-4,-1.5):
        s.win(((-8,-17),(1,-17)),(x+8)/9,1.9,0.3,2.55)
    s.box(-8,1,-18.5,-18.0,0,0.65,"wall")
    # north wing: small angled windows + entry near living room, covered walk
    for x in (-11,-8,-5,-2):
        s.win(((-13,12.5),(2,12.5)),(x+13)/15,0.8,1.7,2.6)
    s.win(((-13,12.5),(2,12.5)),0.93,1.1,0.1,2.5,"door")
    for x in (-12,-9,-6,-3,0):
        s.column(x,13.6,0,2.9,r=0.09,mat="trim")
    s.box(-13,2,12.5,14.1,2.9,3.2,"roof")               # covered walk roof
    # garage doors west leg south + west, bedroom south windows
    s.win(((-14.5,-17),(-8,-17)),0.5,4.6,0.05,2.4,"door")
    for y in (-12,-6,0,6):
        s.win(((-14.5,-17),(-14.5,12)),(y+17)/29,1.0,1.5,2.5)
    if stage<3: return s
    # Stage 3 materials: stone piers at living corners, horizontal siding
    # bands, soffit trim, clerestory strip under shed roof
    for (x,y) in LIV:
        s.box(x-0.45,x+0.45,y-0.45,y+0.45,0,3.3,"wall")
    for h in (1.0,2.0):
        s.band(-13,2,5,12.5,h,h+0.14,mat="trim",off=0.05)
        s.band(-14.5,-8,-17,12,h,h+0.14,mat="trim",off=0.05)
    s.band(-13.6,2.6,4.4,13.1,3.35,3.52,mat="trim",off=0.04)
    for t in (0.25,0.5,0.75):                           # clerestory under high roof
        s.win(((0,4),(7,11)),t,1.6,3.2,4.6)
    s.prism(LIV,0,0.35,mat="trim")                      # concrete slab edge
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Photo/Section-7 estimated: flat-roof wing eave 3.1 m, living shed roof 3.4 m SW to 6.0 m NE (15 ft NE glass), stone chimney 6.4 m.")
# Stage-5 palette: richer red/gold ashlar (texture carries the colour,
# white factor), roof lightened off near-black, glass blue-green.
SPEC5=ModelSpec(REF,NAME,GERS,[0.80,0.62,0.42,1],[0.36,0.32,0.29,1],
 [0.34,0.54,0.58,1],TEXTURE,EAVE,TOTAL,
 "Photo/Section-7 estimated: flat-roof wings 2.6-3.1 m, living shed roof 3.35 m SW to 5.75 m NE (15 ft NE glass), stone chimney 6.4 m.")
if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    print(write_model(SPEC5,build(5).B.g,HERE,"candidate",stage=5,
        wall_color_from_stage=1,wall_color=[1,1,1,1],
        extras={"stage":5,"status":"pending-rejudge","footprintProblem":"too-big",
                "held":True,
                "heldReason":"pending-rejudge after stage-5 fix (judge mean 2.80 HELD); OSM polygon at published exact location, too-big (garage/terraces/overhangs), masses modelled inside; score-0 candidate 218m from NRHP point rejected; anchor unverified"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
