#!/usr/bin/env python3
"""William Goodale House, 214 S. Fourteenth St., Laramie (91000996).
Evidence read/seen: NPS nomination Section 7 + Photos from shared Wyoming
NPS cache 2026-12-30 (east front, north side, west rear, SE corner view).
1931 Tudor Revival, large two-story native Wyoming (blonde) sandstone,
irregular plan, prominent steep cross gables on each elevation with red
clay brick decorative half-timbering in the gables, terra-cotta tile roof,
boxed eaves. East facade asymmetrical, two cross gables: south gable
double casement + transom, opal round-arch casement with sidelights/
voussoirs/keystone between floors, triple casement first story; north
gable centered large sandstone chimney with two pots, flanking double
casements second story, round-arch opal window first story; centered
stone entry porch under main roof slope, round-arch openings, batten door.
North: intersecting gables, attached two-car garage west (extended 1950s)
under sloping main gable. South: single gable, double casements, quadruple
casement bay with hipped terra-cotta roof. West: two cross gables, back
door, one-story shed-roof extension center, garage west end.
Match: top candidate 32bcaa72 v1 unnamed, 13.7 m from NRHP point,
330.3 m2 (Overture 2026-12-16.0, OSM). footprintProblem: wrong-shape
(single value) -- outline is a skewed 13.2x30.0 m strip running far north
of the house (merged/oversize northward, likely garage/drive or neighbour
absorbed); identity by address/corner position, model is the documented
house + attached garage in the southern ~2/3 of the outline, north tip
left unmodelled. Frame u east (facade u>0), v north; origin = footprint
ring vertex-mean, never NRHP point. No arguments; writes
rounds/stage-1..3.gltf retained; candidate.gltf (= stage 5 fix). No generic
generator, no photo textures, no Mapillary. Pending-judge, publishable
false."""
FOOTPRINTS=[{'gersId':'32bcaa72-bc7f-4fab-b110-7c88a2da2775','version':1,'outline':[[-105.580166,41.3103858],[-105.5801422,41.3106505],[-105.5802787,41.3106574],[-105.5803,41.310421],[-105.5802845,41.3104203],[-105.5802856,41.3104078],[-105.5802661,41.3104068],[-105.5802675,41.310391],[-105.580166,41.3103858]]}]
import sys
from pathlib import Path
REF="91000996"; NAME="William Goodale House"
GERS="32bcaa72-bc7f-4fab-b110-7c88a2da2775"
ANG=0; EAVE=5.6; TOTAL=10.2
WALL=[0.83,0.73,0.56,1]; ROOF=[0.59,0.32,0.21,1]; ACCENT=[0.17,0.21,0.26,1]  # stage5: blonde sandstone (stone texture carries WALL) vs terra-cotta/red-clay roof-mat, dark glass accent
TEXTURE="stone"
ANCHOR=(-105.58024882,41.31046757)
WKB="010300000001000000090000001310937021655ac04712ceb8baa74440e301c00c21655ac037fe4465c3a744402fc4454923655ac054a1269fc3a744409a779ca223655ac0ed7e15e0bba744400c78996123655ac0db4136dabba74440be95366623655ac02fb65a71bba744408f9e6c1423655ac05f3af768bba74440a1db4b1a23655ac083fc6ce4baa744401310937021655ac04712ceb8baa74440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.2])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
MAIN=(-3.0,6.0,-8.0,5.0)          # u0,u1,v0(south),v1(north)
SGAB=(5.0,7.3,-8.0,-2.2); NGAB=(5.0,7.3,0.2,5.0)  # east cross-gable bays
GAR=(-4.2,0.5,5.0,11.0)           # attached garage, north-west
def build(stage=5):
    s=UVSculptor(PTS,T,_th)
    s.B.c=s.T(1.5,-1.5)
    # Stage 1: two-story main mass, steep main roof (ridge N-S), two east
    # cross-gable bays, entry porch between them, garage under sloping
    # north gable, west shed extension, massive east chimney.
    s.prism([(MAIN[0],MAIN[2]),(MAIN[1],MAIN[2]),(MAIN[1],MAIN[3]),(MAIN[0],MAIN[3])],
            0,EAVE,mat="wall")
    s.roof_gable(MAIN[0],MAIN[1],MAIN[2],MAIN[3],EAVE,9.3,axis="v",over=0.35)
    for (u0,u1,v0,v1) in (SGAB,NGAB):
        s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],0,EAVE,mat="wall")
        s.roof_gable(u0,u1,v0,v1,EAVE,8.7,axis="u",over=0.3)
    s.prism([(6.0,-2.2),(7.5,-2.2),(7.5,0.2),(6.0,0.2)],0,3.1,mat="wall")  # porch
    s.roof_shed_u(5.8,7.7,-2.4,0.4,4.6,3.3,over=0.2)
    s.prism([(GAR[0],GAR[2]),(GAR[1],GAR[2]),(GAR[1],GAR[3]),(GAR[0],GAR[3])],
            0,3.0,mat="wall")
    s.roof_gable(GAR[0],GAR[1],GAR[2],GAR[3],3.0,5.6,axis="v",over=0.3)
    s.prism([(-4.4,-2.6),(-3.0,-2.6),(-3.0,0.6),(-4.4,0.6)],0,2.9,mat="wall")
    s.roof_shed_u(-4.6,-2.9,-2.8,0.8,2.9,3.7,over=0.2)   # west shed extension
    s.box(6.55,7.55,1.9,3.1,0,9.6,"wall")                 # sandstone chimney
    s.box(6.45,7.65,1.8,3.2,9.6,9.85,"trim")
    for v in (2.2,2.8):
        s.cyl(7.05,v,0.17,9.85,TOTAL,mat="trim",seg=8)    # two chimney pots
    if stage<2: return s
    # Stage 2: openings per Section 7 elevations.
    def east(u,v,w=1.3,h0=1.0,h1=2.6,kind="rect"):
        s.win(((u,v+w/2),(u,v-w/2)),0.5,w,h0,h1,kind)
    def west(u,v,w=1.3,h0=1.0,h1=2.6,kind="rect"):
        s.win(((u,v-w/2),(u,v+w/2)),0.5,w,h0,h1,kind)
    def south(u,v,w=1.3,h0=1.0,h1=2.6,kind="rect"):
        s.win(((u-w/2,v),(u+w/2,v)),0.5,w,h0,h1,kind)
    def north(u,v,w=1.3,h0=1.0,h1=2.6,kind="rect"):
        s.win(((u+w/2,v),(u-w/2,v)),0.5,w,h0,h1,kind)
    # east facade: south gable casement, opal arch, triple casement;
    # north gable flanking casements + opal arch; porch arches + door.
    east(SGAB[1],-5.1,1.4,3.6,5.2); east(SGAB[1],-3.1,1.2,2.5,4.3,"arch")
    east(SGAB[1],-6.9,1.9,1.0,2.6); east(SGAB[1],-3.4,1.0,0.5,1.3)
    east(NGAB[1],1.0,1.3,3.6,5.2); east(NGAB[1],4.1,1.3,3.6,5.2)
    east(NGAB[1],4.1,1.5,0.9,3.1,"arch")
    east(7.5,-1.0,1.15,0.15,2.75,"arch")                  # porch opening
    east(6.0,-1.0,1.05,0.15,2.6,"door")                   # batten door behind
    # south elevation: two 2nd-story casements, 1st casement + bay window
    south(0.2,MAIN[2],1.4,3.6,5.2); south(3.6,MAIN[2],1.4,3.6,5.2)
    south(3.6,MAIN[2],1.4,1.0,2.7)
    s.box(-0.6,1.8,MAIN[2]-0.55,MAIN[2]+0.05,0.55,2.75,"wall")  # bay
    s.roof_hip(-0.6,1.8,MAIN[2]-0.55,MAIN[2]+0.05,2.75,3.45,0.8,over=0.15)
    south(0.6,MAIN[2]-0.55,2.1,0.95,2.55)
    # north elevation + garage door; west elevation windows/back door
    north(2.6,MAIN[3],1.4,3.6,5.2); north(2.6,MAIN[3],1.6,0.9,3.0,"arch")
    north(-1.85,GAR[3],3.4,0.1,2.5)                       # two-car garage door
    west(MAIN[0],3.6,1.3,3.6,5.2); west(MAIN[0],-5.6,1.1,3.6,5.2)
    west(MAIN[0],-3.9,1.4,3.6,5.2); west(MAIN[0],-3.9,1.05,0.15,2.5,"door")
    west(MAIN[0],-6.6,1.4,1.0,2.6)
    west(-4.4,-1.8,1.2,1.0,2.4); west(-4.4,-0.1,1.2,1.0,2.4)  # shed ext.
    west(GAR[0],8.0,1.1,1.2,2.3); west(GAR[0],9.8,1.1,1.2,2.3)
    if stage<3: return s
    # Stage 3: brick half-timbering strips in east/south gables, boxed
    # eave bands, stone watertable, porch arch trim emphasis.
    for (u1,vc) in ((SGAB[1],-5.1),(NGAB[1],2.6)):
        for dv in (-1.7,-0.85,0,0.85,1.7):
            s.box(u1-0.02,u1+0.14,vc+dv-0.09,vc+dv+0.09,EAVE,7.6-abs(dv)*0.75,"accent")
        s.box(u1-0.02,u1+0.14,vc-2.0,vc+2.0,EAVE+0.75,EAVE+0.95,"accent")
    for du in (-1.6,0,1.6):  # south gable half-timbering
        s.box(1.5+du-0.09,1.5+du+0.09,MAIN[2]-0.14,MAIN[2]+0.02,EAVE,8.3-abs(du)*0.9,"accent")
    s.band(MAIN[0],MAIN[1],MAIN[2],MAIN[3],EAVE-0.35,EAVE,mat="trim",off=0.14)
    s.band(MAIN[0],MAIN[1],MAIN[2],MAIN[3],0,0.55,mat="trim",off=0.1)
    s.band(SGAB[0],SGAB[1],SGAB[2],SGAB[3],0,0.55,mat="trim",off=0.1)
    s.band(NGAB[0],NGAB[1],NGAB[2],NGAB[3],0,0.55,mat="trim",off=0.1)
    s.steps(((7.7,-0.1),(7.7,-1.9)),0.5,w=1.7,top=0.3,n=2)

    if stage<5: return s
    # Stage 5 (judge fix, HELD 2.80): steep east cross-gables dominating
    # facade, chimney centred in north gable front plane, red-clay-brick
    # (roof-mat) geometric half-timbering in every gable, stone porch
    # under continuing main slope with three round arches, pale opal
    # glass, garage under sloping north main gable (no separate gable).
    def diag_e(u,v0,h0,v1,h1,w=0.17):
        dv,dh=v1-v0,h1-h0; L=(dv*dv+dh*dh)**0.5; nv,nh=-dh/L*w/2,dv/L*w/2
        s.B.g.quad("roof",P(s.T(u,v0+nv),h0+nh),P(s.T(u,v1+nv),h1+nh),
                   P(s.T(u,v1-nv),h1-nh),P(s.T(u,v0-nv),h0-nh))
    def diag_s(v,u0,h0,u1,h1,w=0.17):
        du,dh=u1-u0,h1-h0; L=(du*du+dh*dh)**0.5; nu,nh=-dh/L*w/2,du/L*w/2
        s.B.g.quad("roof",P(s.T(u0+nu,v),h0+nh),P(s.T(u1+nu,v),h1+nh),
                   P(s.T(u1-nu,v),h1-nh),P(s.T(u0-nu,v),h0-nh))
    def pattern_e(u,vc):
        for dv in (-1.7,-0.85,0,0.85,1.7):
            s.box(u-0.08,u+0.08,vc+dv-0.12,vc+dv+0.12,EAVE,8.85-abs(dv)*1.18,"roof")
        s.box(u-0.08,u+0.08,vc-2.05,vc+2.05,6.32,6.56,"roof")
        s.box(u-0.08,u+0.08,vc-1.25,vc+1.25,7.28,7.50,"roof")
        diag_e(u,vc-1.7,6.44,vc,7.62); diag_e(u,vc,7.62,vc+1.7,6.44)
        diag_e(u,vc-0.85,5.68,vc,6.44); diag_e(u,vc,6.44,vc+0.85,5.68)
    def pattern_s(v,uc,sgn=-1):
        for du in (-1.6,-0.8,0,0.8,1.6):
            s.box(uc+du-0.12,uc+du+0.12,min(v,v+sgn*0.16),max(v,v+sgn*0.16),EAVE,8.55-abs(du)*1.05,"roof")
        s.box(uc-2.0,uc+2.0,min(v,v+sgn*0.16),max(v,v+sgn*0.16),6.32,6.56,"roof")
        diag_s(v+sgn*0.10,uc-1.6,6.44,uc,7.55); diag_s(v+sgn*0.10,uc,7.55,uc+1.6,6.44)
    # Enlarged steep east cross-gable bays + roofs breaking main slope.
    for (u0,u1,v0,v1) in (SGAB,NGAB):
        s.prism([(5.0,v0),(7.65,v0),(7.65,v1),(5.0,v1)],0,EAVE,mat="wall")
        s.roof_gable(5.0,7.65,v0,v1,EAVE,9.05,axis="u",over=0.34)
        pattern_e(7.78,(v0+v1)/2)
    # East openings on new gable faces; opal glass pale (trim), sidelights.
    east(7.65,-5.1,1.4,3.6,5.2); east(7.65,-6.9,1.9,1.0,2.6)
    east(7.65,1.0,1.3,3.6,5.2); east(7.65,4.1,1.3,3.6,5.2)
    for vc,h0,h1 in ((-3.1,2.5,4.3),(4.1,0.9,3.1)):
        east(7.72,vc,1.15,h0,h1,"arch")  # surround/keystone
        s.win(((7.80,vc+0.45),(7.80,vc-0.45)),0.5,0.9,h0+0.08,h1-0.08,"arch",mat="trim")
        for dv in (-0.72,0.72):
            s.box(7.70,7.84,vc+dv-0.11,vc+dv+0.11,h0+0.25,h1-0.55,"trim")
        s.box(8.02,8.10,vc-0.04,vc+0.04,h0+0.08,h1-0.20,"accent")  # opal muntins
        s.box(8.02,8.10,vc-0.45,vc+0.45,(h0+h1)/2-0.04,(h0+h1)/2+0.04,"accent")
        s.box(7.72,7.90,vc-0.13,vc+0.13,h1-0.05,h1+0.32,"roof")  # keystone
    # Massive chimney centred in north gable front plane, two pots.
    s.box(6.90,8.20,1.85,3.35,0,1.2,"wall")
    s.box(7.05,8.05,2.0,3.2,0,9.75,"wall")
    s.box(6.95,8.15,1.9,3.3,9.75,9.95,"trim")
    for v in (2.3,2.9): s.cyl(7.55,v,0.18,9.95,TOTAL,mat="trim",seg=8)
    for h in (1.6,3.2,4.8,6.4,8.0,9.2):
        s.box(8.03,8.13,2.05,3.15,h,h+0.09,"trim")
    # Stone entry porch under continuing main roof slope, three arches.
    s.prism([(6.0,-2.45),(7.75,-2.45),(7.75,0.45),(6.0,0.45)],0,3.25,mat="wall")
    s.roof_shed_u(5.35,8.05,-2.70,0.70,5.95,3.70,over=0.15)
    s.box(7.92,8.08,-2.70,0.70,3.52,3.76,"trim")  # fascia
    east(7.75,-1.0,1.45,0.15,2.95,"arch")
    s.win(((6.25,-2.45),(7.55,-2.45)),0.5,1.3,0.15,2.85,"arch")
    s.win(((7.55,0.45),(6.25,0.45)),0.5,1.3,0.15,2.85,"arch")
    s.box(7.78,7.90,-1.52,-0.48,0.15,2.52,"accent")  # batten door in arch
    for v in (-1.28,-1.0,-0.72):
        s.box(7.88,7.96,v-0.045,v+0.045,0.15,2.52,"trim")
    s.box(7.90,7.98,-1.24,-0.76,1.72,2.20,"trim")    # square opal window
    # South + north main gable half-timbering; south bay quadruple casement.
    pattern_s(-8.16,1.5,-1); pattern_s(5.16,1.5,1)
    for u in (-0.15,0.6,1.35):
        s.box(u-0.045,u+0.045,-8.70,-8.58,0.95,2.55,"trim")
    # West cross-gable projections with pattern + openings; shed between.
    for (v0,v1) in ((-7.6,-2.9),(0.9,4.9)):
        s.prism([(-4.35,v0),(-2.8,v0),(-2.8,v1),(-4.35,v1)],0,EAVE,mat="wall")
        s.roof_gable(-4.35,-2.8,v0,v1,EAVE,8.5,axis="u",over=0.30)
        vc=(v0+v1)/2
        for dv in (-1.4,-0.7,0,0.7,1.4):
            s.box(-4.52,-4.36,vc+dv-0.12,vc+dv+0.12,EAVE,8.35-abs(dv)*1.25,"roof")
        s.box(-4.52,-4.36,vc-1.75,vc+1.75,6.32,6.56,"roof")
        diag_e(-4.50,vc-1.4,6.44,vc,7.45); diag_e(-4.50,vc,7.45,vc+1.4,6.44)
    west(-4.35,-6.2,1.2,3.6,5.2); west(-4.35,-4.2,1.2,3.6,5.2)
    west(-4.35,-6.2,1.3,1.0,2.6); west(-4.35,-3.9,1.05,0.15,2.5,"door")
    west(-4.35,2.9,1.3,3.6,5.2); west(-4.35,2.9,1.3,1.0,2.6)
    s.box(-4.62,-4.30,-2.85,0.85,3.55,3.72,"trim")  # west shed fascia
    # Garage under sloping north main gable; panelled two-car door north.
    s.roof_shed_u(-4.55,-0.45,4.95,11.25,3.05,6.75,over=0.15)
    s.box(-3.55,-0.15,11.20,11.36,0.10,2.52,"trim")
    for h in (0.70,1.30,1.90):
        s.box(-3.55,-0.15,11.34,11.42,h-0.04,h+0.04,"accent")
    s.box(-1.89,-1.81,11.34,11.42,0.10,2.52,"accent")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Two-story stone Tudor Revival; eave 5.6 m, main ridge 9.3 m, chimney pots 10.2 m (photo-proportioned).")
if __name__=="__main__":
    import shutil
    # Stage 5 fix round: stages 1-3 retained untouched on disk;
    # candidate == rounds/stage-5.gltf. Pending re-judge.
    (HERE/"rounds").mkdir(exist_ok=True)
    print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,
        extras={"held":True,"stage":5,"footprintProblem":"wrong-shape","status":"pending-re-judge",
                "heldReason":"Stage-5 fix of HELD 2.80: steep east cross-gables, chimney centred in north gable front plane, red-clay geometric half-timbering all gables, stone porch with three arches under continuing slope, pale opal glass, garage under sloping north main gable; north outline tip unmodelled (wrong-shape); pending re-judge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
