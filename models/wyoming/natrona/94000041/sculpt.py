#!/usr/bin/env python3
"""Tribune Building, 216 E. 2nd St., Casper (94000041).
1920 Italian Renaissance Revival, Garbutt/Weidner/Sweeney, for J.E. Hanway /
Casper Tribune. Evidence: NPS nomination Section 7 + Photos (shared Wyoming
NPS cache, photos 1/3 viewed: south front, SW street view). Documented
104 ft N-S x 52 ft E-W, three-story brick (painted white by nomination,
dark-brown limestone/terra-cotta trim), recessed centre entrance flanked by
plate-glass display windows, pedimented limestone end entrances, secondary
cornice with incised sign band, second story five centre casements + two
arched end windows, third story three triple double-hung groups with belt
course, ornate bracketed projecting cornice with terra-cotta geometric
detail and red clay tile cornice roof (later asphalt), brick chimneys at
both cornice ends, north alley elevation with industrial sash, fire escape,
delivery door, elevator-shaft penthouse. Flanked west by Wyoming National
Bank, east by Fashion Crossroads (similar proportions).
Match: Overture named footprint 19728304 (v2, 'Tribune Building', height
9.70 m) is 60.4x30.9 m -- depth matches 104 ft, width is ~4x the documented
52 ft, i.e. merged with the east neighbour(s). Modelled: documented
15.85 m-wide block at the west end of the outline, against the bank
footprint 519ef114; east remainder is not modelled as Tribune.
footprintProblem (single, for index): too-big. Anchor = footprint ring
vertex-mean (centre of merged outline, east of model), never NRHP point.
No arguments; writes candidate.gltf == rounds/stage-5.gltf. Manual, no
generator, no Overpass, no photo textures.
Stage 5 (judge fix, 3.00 HELD): placement verification attempted and
FAILED to verify -- cached nomination gives Lots 10-11 Block 6, 216 E.
2nd St., bank west / Fashion Crossroads east (adjacency only, no party
wall fix); Mapillary search 2026-12-30: 0 panoramas within 250 m, 9
non-pano images (2014, creator lyonwj, CC BY-SA 4.0) 100-170 m S/SE,
none showing the E. 2nd St. frontage. West-end placement therefore
REMAINS PROVISIONAL, footprintProblem stays too-big, anchor unchanged.
Facade/material fixes: recessed centre entrance with piers, arched end
windows lowered with light tympanum (sash top at transom line), deeper
tile cornice slope, larger pediments, discrete brackets + geometric
terra-cotta blocks, white incised sign band (ticks, unlettered),
dark-brown trim (trim material recoloured in _finish), brick chimneys,
asphalt penthouse cap."""
FOOTPRINTS=[
 {'gersId': '19728304-8e2a-44d4-9081-6fbf99e68b66', 'version': 2, 'outline': [[-106.3225036, 42.8491101], [-106.323241, 42.8491085], [-106.3232399, 42.8488358], [-106.3225026, 42.8488374], [-106.3225036, 42.8491101]]},
]
import json, math, sys, shutil
from pathlib import Path
REF="94000041"; NAME="Tribune Building"
GERS="19728304-8e2a-44d4-9081-6fbf99e68b66"
ANG=0; EAVE=10.1; TOTAL=11.3
WALL=[0.88,0.85,0.80,1]; ROOF=[0.55,0.28,0.18,1]; ACCENT=[0.20,0.16,0.13,1]; TEXTURE="brick"
ANCHOR=(-106.3228718,42.848973)
WKB="01030000000100000005000000e8b523e6a3945ac0051ac7a3af6c45407cee04fbaf945ac0b8205b96af6c4540cad067f6af945ac04656c8a6a66c454000f8f1e1a3945ac0934f34b4a66c4540e8b523e6a3945ac0051ac7a3af6c4540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# Local u east / v north. Outline x -30.1..30.1, y -15.1..15.1.
# Documented block: west end, 52 ft = 15.85 m wide, full outline depth.
X0,X1,Y0,Y1=-30.05,-14.20,-15.05,15.05
assert abs((X1-X0)-15.85)<0.01
XC=(X0+X1)/2

def build(stage=5):
    fix=stage>=5
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(0,0)
    # Stage 1 massing: three-story block, flat roof behind cornice,
    # sloped tile cornice roof on south, elevator penthouse north.
    s.walls(X0,X1,Y0,Y1,0,EAVE,mat="wall")
    s.box(X0,X1,Y0+1.6,Y1,EAVE,EAVE+0.25,"accent")               # flat asphalt roof
    if fix:  # deeper tile cornice slope to photo-1 proportion
        s.roof_shed_v(X0,X1,Y0-0.15,Y0+2.3,EAVE+1.15,EAVE+0.15,over=0.45)
    else:
        s.roof_shed_v(X0,X1,Y0,Y0+1.9,EAVE+0.95,EAVE+0.25,over=0.35)
    s.box(XC-1.6,XC+1.6,Y1-4.2,Y1-0.6,EAVE,EAVE+2.3,"wall")      # elevator shaft penthouse
    s.box(XC-1.75,XC+1.75,Y1-4.35,Y1-0.45,EAVE+2.3,EAVE+2.5,"accent" if fix else "roof")  # asphalt cap
    if stage<2: return s
    # Stage 2 openings. South facade (photo 1).
    south=((X0,Y0),(X1,Y0))
    if fix:
        # Recessed centre entrance: proud white piers/header, door leaves set back.
        for dx in (-1.38,1.38):
            s.box(XC+dx-0.30,XC+dx+0.30,Y0-0.30,Y0,0,3.35,"wall")
        s.box(XC-1.68,XC+1.68,Y0-0.30,Y0,3.05,3.42,"wall")      # header
        s.box(XC-1.08,XC+1.08,Y0-0.04,Y0+0.02,0.12,3.05,"accent")  # recessed leaves
        for dx in (-0.54,0.54):                                   # glazed leaf panels
            s.box(XC+dx-0.36,XC+dx+0.36,Y0-0.08,Y0-0.04,1.55,2.75,"trim")
        s.box(XC-0.04,XC+0.04,Y0-0.08,Y0-0.04,0.12,3.05,"wall")  # centre stile
        for dx in (-1.08,1.08):                                   # reveal shadow lines
            s.box(XC+dx-0.05,XC+dx+0.05,Y0-0.30,Y0,0.12,3.05,"accent")
    else:
        s.win(south,0.5,2.6,0.12,3.15,"door")
    for t in (0.285,0.715): s.win(south,t,3.1,0.55,3.15,"rect")  # plate-glass display
    for t in (0.075,0.925):                                      # pedimented end entrances
        s.win(south,t,1.35,0.12,3.0,"rect")
        pw=1.18 if fix else 0.95
        s.box(X0+t*(X1-X0)-pw,X0+t*(X1-X0)+pw,Y0-0.38,Y0-0.02,3.0,3.30,"trim")
        s.pyramid(X0+t*(X1-X0),Y0-0.20,pw,0.20,3.30,3.78 if fix else 3.62,mat="trim")
        if fix:  # pediment surround pilasters (dark limestone after _finish)
            for dx in (-0.88,0.88):
                s.box(X0+t*(X1-X0)+dx-0.14,X0+t*(X1-X0)+dx+0.14,Y0-0.30,Y0,0.12,3.0,"trim")
    for t in (0.30,0.40,0.50,0.60,0.70):                         # 2nd: five centre casements
        s.win(south,t,1.05,4.55,6.95,"rect")
    for t in (0.10,0.90):                                        # arched end windows
        if fix:
            # Light tympanum arch; sash top at centre transom line (photo 1).
            s.win(south,t,1.25,4.55,7.10,"arch",mat="trim")
            cx=X0+t*(X1-X0)
            s.box(cx-0.52,cx+0.52,Y0-0.26,Y0-0.20,4.55,6.50,"accent")
            s.box(cx-0.04,cx+0.04,Y0-0.30,Y0-0.26,4.55,6.50,"wall")
            s.box(cx-0.52,cx+0.52,Y0-0.30,Y0-0.26,5.48,5.56,"wall")
        else: s.win(south,t,1.25,4.55,6.95,"arch")
    for t in (0.20,0.50,0.80):                                   # 3rd: three triple groups
        for dt,w in ((-0.052,0.62),(0,0.95),(0.052,0.62)):
            s.win(south,t+dt,w,7.75,9.75,"rect")
    # North alley elevation (Section 7): ground small sash, 2nd three sets
    # of six 9-light, 3rd five arched + two smaller arched, delivery door.
    north=((X1,Y1),(X0,Y1))
    for t in (0.22,0.5,0.78):
        s.win(north,t,3.3,4.6,6.9,"rect")
        s.win(north,t,2.2,1.1,3.0,"rect")
    for t in (0.24,0.37,0.5,0.63,0.76): s.win(north,t,0.95,7.8,9.7,"arch")
    for t in (0.09,0.91): s.win(north,t,0.7,7.9,9.5,"arch")
    s.win(north,0.5,1.15,0.12,2.6,"door")                        # steel delivery door
    # Steel fire escape, north: two grated balconies + diagonal stair hint.
    for h in (4.35,7.55):
        s.box(XC-2.6,XC+2.6,Y1,Y1+0.95,h,h+0.12,"accent")
        s.box(XC-2.6,XC+2.6,Y1+0.88,Y1+0.95,h+0.12,h+1.0,"accent")
    s.box(XC+2.2,XC+2.75,Y1+0.15,Y1+0.8,1.2,4.35,"accent")
    # Brick chimneys at both ends of cornice (photo 1).
    s.chimney(X0+0.85,Y0+1.15,EAVE+0.4,EAVE+1.85,w=0.85,mat="roof" if fix else "wall")  # brick
    s.chimney(X1-0.85,Y0+1.15,EAVE+0.4,EAVE+1.85,w=0.85,mat="roof" if fix else "wall")
    if stage<3: return s
    # Stage 3 materials/refinement: dark trim (accent) secondary cornice +
    # sign band, belt course, bracketed main cornice, kickplates, piers.
    s.seg((X0,Y0-0.05),(X1,Y0-0.05),3.42,3.78,"wall" if fix else "trim",off=0.10)  # sign band (white, incised)
    s.seg((X0,Y0-0.05),(X1,Y0-0.05),3.78,4.02,"accent",off=0.16) # secondary cornice
    s.seg((X0,Y0-0.04),(X1,Y0-0.04),7.42,7.68,"accent",off=0.08) # belt course at 3rd sills
    s.seg((X0,Y0-0.04),(X1,Y0-0.04),7.18,7.38,"accent" if fix else "trim",off=0.06)
    s.seg((X0-0.1,Y0-0.08),(X1+0.1,Y0-0.08),EAVE-0.55,EAVE-0.18,"wall" if fix else "accent",off=0.14)  # frieze band (light, dark brackets)
    s.brackets(((X0,Y0-0.28),(X1,Y0-0.28)),EAVE-0.1,n=17 if fix else 13)  # discrete brackets
    s.seg((X0-0.15,Y0-0.1),(X1+0.15,Y0-0.1),EAVE-0.18,EAVE+0.08,"accent",off=0.30)  # projecting cornice
    for t in (0.16,0.40,0.60,0.84):                              # decorative brick piers, ground
        x=X0+t*(X1-X0); s.box(x-0.28,x+0.28,Y0-0.14,Y0,0,3.42,"wall")
    s.seg((X0,Y0-0.03),(X1,Y0-0.03),0,0.5,"accent" if fix else "trim",off=0.05)  # kickplate (dark)
    s.band(X0,X1,Y0,Y1,0,0.35,mat="accent",off=0.04)             # concrete foundation
    if stage<5: return s
    # Stage 5: geometric terra-cotta blocks in bracket frieze (squares/diamonds).
    for i in range(16):
        x=X0+0.55+i*(X1-X0-1.1)/15
        if i%2==0:
            s.box(x-0.13,x+0.13,Y0-0.30,Y0-0.20,EAVE-0.48,EAVE-0.22,"trim")
        else:  # diamond (rotated square in facade plane)
            cx,cz=x,-(Y0-0.25); cy=EAVE-0.35; r=0.17
            pts=[(cx,cy+r,cz),(cx+r,cy,cz),(cx,cy-r,cz),(cx-r,cy,cz)]
            s.B.g.quad("trim",list(pts[0]),list(pts[1]),list(pts[2]),list(pts[3]))
    # White sash frames over dark trim surrounds (photo 1 sash is light).
    def sash(cx,w,h0,h1):
        for dx in (-w/2,w/2):
            s.box(cx+dx-0.045,cx+dx+0.045,Y0-0.30,Y0-0.24,h0,h1,"wall")
        for h in (h0,h1,(h0+h1)/2):
            s.box(cx-w/2,cx+w/2,Y0-0.30,Y0-0.24,h-0.04,h+0.04,"wall")
        s.box(cx-0.035,cx+0.035,Y0-0.30,Y0-0.24,h0,h1,"wall")
    for t in (0.30,0.40,0.50,0.60,0.70):
        sash(X0+t*(X1-X0),1.05,4.55,6.95)
    for t in (0.20,0.50,0.80):
        for dt,w in ((-0.052,0.62),(0,0.95),(0.052,0.62)):
            sash(X0+(t+dt)*(X1-X0),w,7.75,9.75)
    for t in (0.075,0.925):  # end display windows: light frame + glazing bars
        sash(X0+t*(X1-X0),1.35,0.12,3.0)
    for t in (0.285,0.715):  # plate-glass display windows
        sash(X0+t*(X1-X0),3.1,0.55,3.15)
    for t in (0.10,0.90):  # light arch tympanum over end sash
        cx=X0+t*(X1-X0)
        s.box(cx-0.52,cx+0.52,Y0-0.24,Y0-0.18,6.50,6.92,"wall")
        s.pyramid(cx,Y0-0.21,0.52,0.05,6.92,7.18,mat="wall")
    # Incised (unlettered) sign-band ticks in three word groups.
    for gx0,gx1 in ((X0+0.7,XC-2.2),(XC-1.7,XC+1.7),(XC+2.2,X1-0.7)):
        x=gx0
        while x<gx1-0.15:
            s.box(x,x+0.17,Y0-0.36,Y0-0.26,3.47,3.73,"accent"); x+=0.38
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights estimated from photo proportions; documented plan 104x52 ft (Section 7); Overture merged height 9.70 m.")
def _finish(path):
    """Dark-brown limestone/terra-cotta trim (Section 7/photos), not cream."""
    d=json.loads(Path(path).read_text())
    for m in d["materials"]:
        if m["name"]=="trim":
            m["pbrMetallicRoughness"]["baseColorFactor"]=[0.23,0.17,0.13,1]
    Path(path).write_text(json.dumps(d,separators=(",",":")))

if __name__=="__main__":
    print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"stage":5,"status":"held-stage5-fix","footprintProblem":"too-big",
                "heldReason":"merged outline too-big; west-end placement provisional (Mapillary/nomination check stage 5 did not verify party walls); anchor ring vertex-mean unverified"}))
    _finish(HERE/"candidate.gltf")
    (HERE/"rounds").mkdir(exist_ok=True)
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
