#!/usr/bin/env python3
"""Blair, Charles E., House, 170 N. 5th St., Laramie (80004298). Section 7 + photos viewed: 2.5-storey basically rectangular brick house (Rawlins clay) on raised stone foundation, faces east on a corner lot, cast-iron fence on north/east lot lines (not modelled); projections for chimney breasts and three two-storey slanted bays; wood trim/sashes presently painted dark brown; 1/1 double-hung windows with unequal sashes, plain brick heads, rusticated stone lug sills; asymmetrical bell-cast gable and hipped roofs, large pedimented cross gables over the projecting bays with small Palladian windows (decorative wood keystones, stained glass in centre round-arch sash); broad eaves, beaded-board soffits, molded fascias, molded wood modillions at the bays; three corbelled brick chimneys braced by scrolled iron rods at the eaves flares; single-storey raised porch along the front (east) face, shallow hipped roof on paired Ionic columns on brick pedestals (balustrade removed), shallow pediment asymmetrically on the south end of the front face over the paneled front door with sidelights; asphalt shingles replacing wood. Match: top candidate f94f9379 named 'Charles E. Blair House' v2, point-in-footprint, score 107.9, 238.9 m2 parallelogram 18.8x12.5 m. footprintProblem none (single value); main-block/bay/porch split inside the parallelogram estimated from photos. Anchor footprint ring vertex-mean, never NRHP point. No generator, no photo textures. Held, pending judge."""
FOOTPRINTS=[
 {'gersId': 'f94f9379-120d-4fd7-89d1-9a500c2f636e', 'version': 2, 'outline': [[-105.5909032, 41.3135719], [-105.5911285, 41.31359], [-105.5911446, 41.3134772], [-105.5909193, 41.3134591], [-105.5909032, 41.3135719]]},
]
import math, sys
from pathlib import Path
REF="80004298"; NAME="Blair, Charles E., House"
GERS="f94f9379-120d-4fd7-89d1-9a500c2f636e"
ANG=-6; EAVE=7.0; TOTAL=10.8
WALL=[0.56, 0.33, 0.25, 1]; ROOF=[0.27, 0.25, 0.24, 1]; ACCENT=[0.24, 0.17, 0.13, 1]; TEXTURE="brick"
ANCHOR=(-105.5910239, 41.31352455)
WKB="0103000000010000000500000083c6a75bd1655ac0e8b8bf1f23a84440f2cea10cd5655ac0232d95b723a84440400d2950d5655ac05505590520a84440d0042f9fd1655ac01a91836d1fa8444083c6a75bd1655ac0e8b8bf1f23a84440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

# Local frame u at -6 deg (long axis E-W), anchor=ring vertex-mean:
# outline u -9.5..9.5, v -6.3..6.3. East front u~7.7 bay / 9.4 porch edge,
# north side v=5.6. Main block u -9.3..5.9, east slanted bay to u 7.7,
# east porch deck u 7.7..9.4; north and south slanted bays to v +/-6.35.
def build(stage=3):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    def win11(seg,t,w,h0,h1):
        # Stage 5: true 1/1 double-hung, unequal sashes (meeting rail above
        # mid-height, no vertical mullion), plain brick head, stone lug sill.
        a,b=s.T(*seg[0]),s.T(*seg[1]); L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1])
        s.B.poly(a,b,t,w+0.34,[(-.5,h1),(.5,h1),(.5,h1+0.24),(-.5,h1+0.24)],"wall",0.085)   # brick head
        s.B.poly(a,b,t,w+0.42,[(-.5,h0-0.22),(.5,h0-0.22),(.5,h0-0.02),(-.5,h0-0.02)],"trim",0.09)  # lug sill
        s.B.poly(a,b,t,w+0.18,[(-.5,h0-0.06),(.5,h0-0.06),(.5,h1+0.06),(-.5,h1+0.06)],"accent",0.055)  # dark-brown frame
        s.B.poly(a,b,t,w,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],"accent",0.075)                # dark glass/sash
        hr=h0+0.58*(h1-h0)
        s.B.poly(a,b,t,w,[(-.5,hr-0.045),(.5,hr-0.045),(.5,hr+0.045),(-.5,hr+0.045)],"trim",0.09)  # meeting rail line
    def palladian(seg):
        # Stage 5: tripartite Palladian, stained centre arch, wood keystone.
        L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1])
        s.win(seg,0.5,0.72,7.85,9.45,"arch",mat="trim")
        for dt in (-0.68/L,0.68/L):
            win11(seg,0.5+dt,0.36,7.85,8.95)
        a,b=s.T(*seg[0]),s.T(*seg[1])
        s.B.poly(a,b,0.5,0.24,[(-.5,9.38),(.5,9.38),(.5,9.78),(-.5,9.78)],"accent",0.11)     # keystone
    s.walls(-9.3,5.9,-5.6,5.6,0,7.0)                         # main 2.5-storey brick block
    s.roof_hip(-9.3,6.2,-5.6,5.6,7.0,10.8,inset=4.6,over=0.5)  # bell-cast hip/gable assemblage
    s.prism([(5.9,-1.9),(7.7,-0.9),(7.7,2.7),(5.9,3.7)],0,7.0,mat="wall")  # east slanted bay
    s.roof_gable(1.8,7.7,-2.3,4.1,7.0,10.6,axis="u",over=0.45)  # pedimented east cross gable
    s.prism([(-2.8,5.6),(-1.9,6.35),(1.6,6.35),(2.5,5.6)],0,7.0,mat="wall")  # north slanted bay
    s.roof_gable(-3.2,2.9,0.5,6.35,7.0,10.2,axis="v",over=0.45)  # north cross gable
    s.prism([(-6.4,-5.6),(-5.6,-6.35),(-2.4,-6.35),(-1.6,-5.6)],0,7.0,mat="wall")  # south slanted bay
    s.roof_gable(-6.8,-1.2,-6.35,-0.5,7.0,10.0,axis="v",over=0.45)  # south cross gable
    s.box(5.9,9.4,-5.6,3.9,0,0.85,"accent")                   # raised east porch deck/pedestal base
    s.roof_hip(5.7,9.55,-5.85,4.1,3.55,4.35,inset=1.1,over=0.25)  # shallow hipped porch roof
    if stage<2: return s
    E=((7.7,-0.9),(7.7,2.7)); N=((5.9,5.6),(-9.3,5.6)); S=((-9.3,-5.6),(5.9,-5.6)); W=((-9.3,5.6),(-9.3,-5.6))
    W11=win11 if stage>=5 else (lambda seg,t,w,h0,h1: s.win(seg,t,w,h0,h1))
    for h0,h1 in ((1.25,3.15),(4.35,6.35)):                   # 1/1 sash, unequal sashes
        W11(E,0.5,2.0,h0,h1)                                  # east bay large windows (photo 1)
        for t in (0.10,0.30,0.72,0.90): W11(N,t,1.15,h0,h1)
        for t in (0.12,0.34,0.68,0.88): W11(S,t,1.15,h0,h1)
        for t in (0.28,0.72): W11(W,t,1.15,h0,h1)
        W11(((-1.9,6.35),(1.6,6.35)),0.5,1.7,h0,h1)           # north bay
        W11(((-5.6,-6.35),(-2.4,-6.35)),0.5,1.7,h0,h1)       # south bay
    s.win(((5.9,-5.6),(5.9,-1.9)),0.42,1.5,0.85,3.15,"door")  # front door + sidelights, south end of front
    if stage>=5:
        for v in (-5.05,-3.05):                               # explicit sidelights flanking door (v=-4.05)
            win11(((5.9,v-0.28),(5.9,v+0.28)),0.5,0.44,1.05,3.0)
    W11(((5.9,3.7),(5.9,5.6)),0.5,1.1,1.25,3.15)
    W11(((5.9,3.7),(5.9,5.6)),0.5,1.1,4.35,6.35)
    # Palladian windows centred in the cross gables.
    if stage>=5:
        palladian(E); palladian(((-1.9,6.35),(1.6,6.35))); palladian(((-5.6,-6.35),(-2.4,-6.35)))
    else:
        s.win(((7.7,-0.9),(7.7,2.7)),0.5,0.85,7.9,9.5,"arch")
        s.win(((-1.9,6.35),(1.6,6.35)),0.5,0.85,7.9,9.3,"arch")
        s.win(((-5.6,-6.35),(-2.4,-6.35)),0.5,0.85,7.9,9.1,"arch")
    # Paired Ionic porch columns on pedestals; stage 5 adds the missing
    # pairs across the east-bay front (v -0.1, 1.7) and paints them dark
    # brown (accent) per Section 7, pedestals blond brick (wall).
    col_vs=(-5.15,-3.55,-1.95,-0.1,1.7,3.45) if stage>=5 else (-5.15,-3.55,-1.95,3.45)
    for v in col_vs:
        for dv in (-0.22,0.22):
            s.column(9.15,v+dv,0.85,3.55,0.11,"accent" if stage>=5 else "trim")
        s.box(8.85,9.45,v-0.42,v+0.42,0,0.9,"wall")           # brick pedestals
    if stage>=5:
        # Shallow triangular porch pediment over the south-end front door.
        s.roof_gable(5.7,9.55,-5.65,-2.45,3.55,4.6,axis="u",over=0.18,gable="wall")
        a,b=s.T(9.5,-5.65),s.T(9.5,-2.45)
        s.B.poly(a,b,0.5,3.35,[(-.5,3.5),(.5,3.5),(0,4.68)],"accent",0.06)   # dark barge
        s.B.poly(a,b,0.5,3.05,[(-.5,3.58),(.5,3.58),(0,4.55)],"wall",0.1)    # blond pediment face
    s.steps(((9.4,-4.6),(9.4,-2.6)),0.5,w=1.9,top=0.85,n=4)   # stone porch steps
    if stage<3: return s
    # Stage 3: stone foundation, floor bands, modillions, chimneys, pediment.
    s.band(-9.3,5.9,-5.6,5.6,0,0.85,mat="trim",off=0.08)      # raised stone foundation
    s.band(-9.3,5.9,-5.6,5.6,3.55,3.75,mat="accent",off=0.05) # dark-brown wood trim band
    s.band(-9.3,5.9,-5.6,5.6,6.65,6.95,mat="accent",off=0.09) # broad eave fascia
    if stage>=5:
        # Molded modillions painted dark brown (accent), hand-placed.
        for seg in (((7.7,-0.9),(7.7,2.7)),((-1.9,6.35),(1.6,6.35)),((-5.6,-6.35),(-2.4,-6.35))):
            for i in range(6):
                t=(i+0.5)/6; u=seg[0][0]+(seg[1][0]-seg[0][0])*t; v=seg[0][1]+(seg[1][1]-seg[0][1])*t
                s.box(u-0.1,u+0.1,v-0.1,v+0.1,6.2,6.68,"accent")
        # Corbelled blond-brick chimneys: stepped cap bands at the flare.
        for u,v,h0,h1,w in ((4.6,5.15,6.4,12.3,1.05),(-7.6,-4.6,6.4,11.3,1.0),(-0.6,4.9,7.4,11.6,1.0)):
            s.box(u-w/2,u+w/2,v-w/2,v+w/2,h0,h1-0.55,"wall")
            s.box(u-w/2-0.13,u+w/2+0.13,v-w/2-0.13,v+w/2+0.13,h1-0.55,h1-0.32,"wall")  # corbel course
            s.box(u-w/2-0.07,u+w/2+0.07,v-w/2-0.07,v+w/2+0.07,h1-0.32,h1-0.12,"wall")
            s.box(u-w/2-0.16,u+w/2+0.16,v-w/2-0.16,v+w/2+0.16,h1-0.12,h1,"accent")     # cap
    else:
        s.brackets(((7.7,-0.9),(7.7,2.7)),6.65,n=6)           # molded modillions at bays
        s.brackets(((-1.9,6.35),(1.6,6.35)),6.65,n=6)
        s.brackets(((-5.6,-6.35),(-2.4,-6.35)),6.65,n=6)
        s.chimney(4.6,5.15,6.4,12.3,1.05,"wall")              # tall NE corbelled brick chimney (photo 1)
        s.chimney(-7.6,-4.6,6.4,11.3,1.0,"wall")
        s.chimney(-0.6,4.9,7.4,11.6,1.0,"wall")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0 m, main ridge 10.8 m, tall chimney 12.3 m from photo proportions; Overture ML height 5.52 m below eave, not used. Held pending independent judge.")
if __name__=="__main__":
    (HERE/"rounds").mkdir(exist_ok=True)
    import shutil
    for stage in (1,2,3):
        print(write_model(SPEC,build(stage).B.g,HERE,f"rounds/stage-{stage}",stage=stage))
    print(write_model(SPEC,build(3).B.g,HERE,"candidate",stage=3,
        extras={"held":True,"stage":3,"footprintProblem":'none',
                "heldReason":'pending-judge stage 3; exact-name point-in footprint, main-block/bay/porch split inside parallelogram estimated'}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-3.gltf")
    # Stage 5 judge fix (stages 1-3 retained exactly as judged above):
    # blond/buff Rawlins brick walls+chimneys (texture carries the colour),
    # dark-brown columns/modillions/trim, bay-front column pairs, porch
    # pediment+sidelights, 1/1 unequal sashes with brick heads/lug sills,
    # tripartite Palladians, corbelled chimney caps. Pending re-judge.
    SPEC.wall=[0.82,0.68,0.47,1]; SPEC.roof=[0.28,0.26,0.25,1]; SPEC.accent=[0.23,0.16,0.11,1]
    SPEC.height_note+=" Stage 5 judge fix: blond brick, dark-brown trim/columns, bay columns, porch pediment, 1/1 windows, Palladians, corbelled chimneys; pending re-judge."
    print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,
        extras={"held":True,"stage":5,"footprintProblem":'none',
                "heldReason":'stage-5 judge fix pending independent re-judge (stage-3 mean 3.40); blond-brick palette corrected'}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
