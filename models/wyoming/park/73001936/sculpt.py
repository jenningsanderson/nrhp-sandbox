#!/usr/bin/env python3
"""Irma Hotel, 1192 Sheridan Ave., Cody (73001936). Evidence read/seen:
NPS nomination Section 7 + Photos fetched to shared Wyoming NPS cache
2026-12-30 (1972 NE-corner exterior, c.1903 dining room/lobby interiors,
historic NE-corner postcard view). 1902 two-story hotel of native stone
(front sides) and common brick (back/south/west), on a 100x150 ft lot at
Sheridan Ave./12th St.; wide veranda along the east side with balcony
above at the corner; the true front is a canted wall 10-12 ft long at the
NE corner facing the intersection, with triangular IRMA pediment, finials
and flagpole; parapet with balustrade cornice; regular tall second-story
windows; ground-floor storefront/bar/dining openings north, guest entrance
west on Sheridan and south on 12th. A two-story cream-brick annex (early
1930s, 14 rooms/floor) against the west side stands on a separate lot and
is explicitly not part of the historic property; a one-story lounge block
in front of the north facade in the 1972 photo is a later addition.
Match: wyoming-matches.json NRHP point (-109.05793,44.52634) is ~580 m
east of the hotel and its candidates are other buildings; the named
'The Irma Hotel' footprint c3c633ce v2 in local Overture extract
overture-wy-00039.json sits at 1192 Sheridan Ave. (44.52578,-109.06448,
consistent with published coordinates 44.52575,-109.06444). Its L outline
(42.6x38.4 m) merges the original stone hotel (east/central) with the west
annex and later additions, i.e. too-big; the model subdivides it and
sculpts only the original block inside the east/central portion, veranda
to the footprint east edge, annex/lounge unmodelled and flagged;
footprintProblem: too-big (single value). Stage 5 fix round (judge mean
3.40 HELD, footprint fit 2.5): taller triangular mock-gable pediment with
raised THE IRMA lettering (nomination: title in large raised lettering
beneath its mock-gable, sculpted buffalo head below), larger finials,
corner window broken into three sash, common-brick differentiation on
south/west (brick-tone panels + course/joint strips; buff ashlar kept
north/east/cant). Annex still NOT modelled to fill the L. Local frame
u east / v north; origin = footprint ring vertex-mean, never the NRHP
point. No arguments; writes candidate.gltf (= stage 5) +
rounds/stage-5.gltf; rounds/stage-1..3.gltf preserved unchanged.
No generic generator, no photo textures, no Mapillary.
Pending-rejudge, publishable false."""
FOOTPRINTS=[
 {'gersId': 'c3c633ce-fea2-43be-a0da-e5135e22007f', 'version': 2, 'outline': [[-109.0643917, 44.5259172], [-109.0647874, 44.525913], [-109.0647803, 44.5255699], [-109.0642505, 44.5255755], [-109.064256, 44.5258426], [-109.0643901, 44.5258412], [-109.0643917, 44.5259172]]},
]
import math, sys
from pathlib import Path
REF="73001936"; NAME="Irma Hotel"
GERS="c3c633ce-fea2-43be-a0da-e5135e22007f"
ANG=0; EAVE=7.6; TOTAL=11.2
WALL=[0.72,0.63,0.50,1]; ROOF=[0.40,0.30,0.25,1]; ACCENT=[0.16,0.18,0.20,1]; TEXTURE="ashlar"  # roof mat warmed stage 5: doubles as common-brick tone S/W
ANCHOR=(-109.064476,44.5257766)
WKB="0103000000010000000700000091685dfe1e445bc0b3333b4151434640580c0d7a25445bc048c5ff1d51434640347b455c25445bc08921dedf454346401b1021ae1c445bc0180ad80e4643464098a432c51c445bc0fbeb70cf4e434640ea6ba7f71e445bc0d871b2c34e43464091685dfe1e445bc0b3333b4151434640"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder, P
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# Footprint local metres: x -24.7..17.9, y -22.8..15.6, NE notch (lounge/
# intersection side). Original stone block subdivided inside it:
# x -6.0..15.2 (east wall), y -22.2..7.3, canted NE corner; east veranda
# x 15.2..17.9 to the footprint edge; west annex x<-6 unmodelled.
X0,X1,Y0,Y1=-6.0,15.2,-22.2,7.3
BLK=[(X0,Y0),(X1,Y0),(X1,3.2),(11.1,Y1),(X0,Y1)]   # canted NE corner
EAST=((X1,Y0),(X1,3.2)); NORTH=((11.1,Y1),(X0,Y1))
CANT=((X1,3.2),(11.1,Y1)); SOUTH=((X0,Y0),(X1,Y0)); WEST=((X0,Y1),(X0,Y0))
# Raised-letter strokes (unit box, hand-specified) for THE IRMA pediment.
LETTERS={
 'T':[(0,1,1,1),(0.5,1,0.5,0)], 'H':[(0,0,0,1),(1,0,1,1),(0,0.5,1,0.5)],
 'E':[(1,1,0,1),(0,1,0,0),(0,0,1,0),(0,0.5,0.8,0.5)],
 'I':[(0.5,0,0.5,1),(0.15,1,0.85,1),(0.15,0,0.85,0)],
 'R':[(0,0,0,1),(0,1,0.85,1),(0.85,1,0.85,0.55),(0.85,0.55,0,0.55),(0.45,0.55,0.95,0)],
 'M':[(0,0,0,1),(0,1,0.5,0.45),(0.5,0.45,1,1),(1,1,1,0)],
 'A':[(0,0,0.5,1),(0.5,1,1,0),(0.22,0.42,0.78,0.42)],
}
def _pediment_letters(s):
    a,b=CANT; mid=((a[0]+b[0])/2,(a[1]+b[1])/2)
    d=(b[0]-a[0],b[1]-a[1]); L=math.hypot(*d); d=(d[0]/L,d[1]/L)
    n=(-d[1],d[0])
    if n[0]+n[1]<0: n=(-n[0],-n[1])          # outward = NE
    def pt(along,z,off=0.30):
        return P(s.T(mid[0]+d[0]*along+n[0]*off,mid[1]+d[1]*along+n[1]*off),z)
    def word(text,base_z,w,h,gap,stroke=0.10):
        total=len(text)*w+(len(text)-1)*gap; x0=-total/2
        for i,ch in enumerate(text):
            for (u1,v1,u2,v2) in LETTERS[ch]:
                p1=(x0+i*(w+gap)+u1*w,base_z+v1*h); p2=(x0+i*(w+gap)+u2*w,base_z+v2*h)
                du,dv=p2[0]-p1[0],p2[1]-p1[1]; ll=math.hypot(du,dv) or 1
                pu,pv=-dv/ll*stroke/2,du/ll*stroke/2
                s.B.g.quad("accent",pt(p1[0]+pu,p1[1]+pv),pt(p2[0]+pu,p2[1]+pv),
                           pt(p2[0]-pu,p2[1]-pv),pt(p1[0]-pu,p1[1]-pv))
    word("IRMA",8.72,0.66,0.86,0.20,stroke=0.13)
    word("THE",9.72,0.34,0.36,0.14,stroke=0.07)

def build(stage=5):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(4.0,-7.0)
    # Stage 1 massing: two-story stone block, flat roof, parapet, veranda.
    s.prism(BLK,0,EAVE,mat="wall",cap="roof")
    for i in range(len(BLK)):
        s.seg(BLK[i],BLK[(i+1)%len(BLK)],EAVE,8.35,mat="wall")
    s.box(X1-0.2,17.95,Y0-0.2,3.6,0,0.35,"trim")          # veranda deck
    s.box(X1-0.3,18.05,Y0-0.3,3.7,3.55,3.85,"roof")       # veranda roof/balcony floor
    s.box(11.0,18.05,3.4,7.6,3.55,3.85,"roof")            # balcony wrap at corner
    s.box(11.0,18.0,3.4,7.6,0,0.35,"trim")                # corner veranda deck
    if stage<2: return s
    # Stage 2 openings/features. East facade (12th St, behind veranda):
    # nine tall second-story windows, ground doors/windows between columns.
    for i in range(9):
        v=-20.2+i*2.75
        s.win(((X1,v-0.55),(X1,v+0.55)),0.5,1.05,4.45,6.95,"rect")
    for i in range(7):
        v=-19.0+i*3.4
        kind="door" if i in (0,6) else "rect"
        s.win(((X1,v-0.8),(X1,v+0.8)),0.5,1.5,0.35,3.2,kind)
    # North facade (Sheridan Ave): six second-story windows, storefronts,
    # west guest/bar entrance.
    for i in range(6):
        u=-3.8+i*2.9
        s.win(((u-0.55,Y1),(u+0.55,Y1)),0.5,1.05,4.45,6.95,"rect")
    for i in range(4):
        u=0.5+i*3.1
        s.win(((u-1.0,Y1),(u+1.0,Y1)),0.5,1.9,0.5,3.25,"rect")
    s.win(((-5.2,Y1),(-3.4,Y1)),0.5,1.6,0.2,3.25,"door")
    # Canted true front: corner entrance, second-story window(s).
    s.win(CANT,0.5,1.7,0.2,3.3,"door")
    if stage>=5:
        for tt in (0.27,0.5,0.73):  # documented sash pattern, not one slab
            s.win(CANT,tt,0.95,4.5,6.95,"rect")
    else:
        s.win(CANT,0.5,1.9,4.5,6.95,"rect")
    # South (brick back) windows; west wall few (annex-covered, undocumented).
    for i in range(6):
        u=-3.5+i*3.4
        s.win(((u+0.55,Y0),(u-0.55,Y0)),0.5,1.05,4.45,6.8,"rect")
        s.win(((u+0.55,Y0),(u-0.55,Y0)),0.5,1.05,1.1,3.1,"rect")
    for v in (-16,-8,0):
        s.win(((X0,v+0.55),(X0,v-0.55)),0.5,1.0,4.45,6.8,"rect")
    # Veranda columns (east edge) and balcony railings east + corner wrap.
    for i in range(10):
        s.column(17.65,-21.6+i*2.8,0.35,3.55,r=0.11,mat="trim")
    for u in (12.0,14.5,17.65):
        s.column(u,7.3,0.0,3.55,r=0.11,mat="trim")
    s.rail(((17.95,Y0),(17.95,3.6)),3.85,4.75,n=36)
    s.rail(((17.95,3.6),(17.95,7.55)),3.85,4.75,n=6)
    s.rail(((17.95,7.55),(11.2,7.55)),3.85,4.75,n=10)
    s.steps(((16.4,Y0-0.2),(17.9,Y0-0.2)),0.5,w=1.4,top=0.35,n=2)
    if stage<3: return s
    # Stage 3 materials/refinement: balustrade parapet cap, string courses,
    # stone sills, IRMA pediment + finials + flagpole at the canted corner.
    for i in range(len(BLK)):
        a,b=BLK[i],BLK[(i+1)%len(BLK)]
        s.seg(a,b,8.35,8.55,mat="trim",off=0.10)          # parapet cap
        s.seg(a,b,7.25,7.6,mat="trim",off=0.09)           # cornice band
        s.seg(a,b,3.85,4.1,mat="trim",off=0.07)           # floor string course
        s.seg(a,b,0,0.6,mat="trim",off=0.06)              # stone base
    for i in range(9):                                    # east sills
        v=-20.2+i*2.75; s.box(X1,X1+0.18,v-0.65,v+0.65,4.3,4.45,"trim")
    for i in range(6):                                    # north sills
        u=-3.8+i*2.9; s.box(u-0.65,u+0.65,Y1,Y1+0.18,4.3,4.45,"trim")
    # Triangular pediment in the canted plane above the parapet.
    a,b=CANT; mid=((a[0]+b[0])/2,(a[1]+b[1])/2)
    if stage>=5:
        # Taller, clearly triangular mock-gable, proud of the cant plane,
        # with raised THE IRMA lettering + buffalo head below (nomination).
        d=(b[0]-a[0],b[1]-a[1]); dl=math.hypot(*d); n=(-d[1]/dl,d[0]/dl)
        if n[0]+n[1]<0: n=(-n[0],-n[1])
        def cp(p,off): return (p[0]+n[0]*off,p[1]+n[1]*off)
        s.B.g.triangle("accent",P(s.T(*cp(a,0.18)),8.30),P(s.T(*cp(b,0.18)),8.30),
                       P(s.T(*cp(mid,0.18)),10.22),normal=[0.707,0,-0.707])
        s.B.g.triangle("trim",P(s.T(*cp(a,0.24)),8.52),P(s.T(*cp(b,0.24)),8.52),
                       P(s.T(*cp(mid,0.24)),10.02),normal=[0.707,0,-0.707])       # inset field for letters
        for (p1,z1,p2,z2) in ((cp(a,0.30),8.42,cp(b,0.30),8.42),
                              (cp(a,0.30),8.42,cp(mid,0.30),10.16),
                              (cp(b,0.30),8.42,cp(mid,0.30),10.16)):
            # pediment edge beams (outline reads at map scale)
            du,dv=p2[0]-p1[0],p2[1]-p1[1]
            s.B.g.quad("accent",P(s.T(p1[0],p1[1]),z1-0.07),P(s.T(p2[0],p2[1]),z2-0.07),
                       P(s.T(p2[0],p2[1]),z2+0.07),P(s.T(p1[0],p1[1]),z1+0.07),
                       normal=[0.707,0,-0.707])
        _pediment_letters(s)
        for p in (a,b):                                   # larger finials
            s.box(p[0]-0.30,p[0]+0.30,p[1]-0.30,p[1]+0.30,8.35,9.25,"trim")
            s.cyl(p[0],p[1],0.24,9.25,9.55,mat="trim",seg=10)
            s.cone(p[0],p[1],0.40,9.55,10.12,mat="trim",seg=8)
        s.cyl(mid[0]+n[0]*0.18,mid[1]+n[1]*0.18,0.07,10.0,11.2,mat="accent",seg=6)
        # Sculpted buffalo head below pediment, over corner window.
        s.B.disc(s.T(*a),s.T(*b),0.5,0.92,7.62,"roof",off=0.16,ring=True,seg=14)
        for sgn in (-1,1):
            hx,hy=mid[0]+d[0]/dl*sgn*0.62+n[0]*0.16,mid[1]+d[1]/dl*sgn*0.62+n[1]*0.16
            s.box(hx-0.20,hx+0.20,hy-0.20,hy+0.20,7.78,7.98,"trim")  # horns
        # Common-brick back/south/west differentiation: brick-tone panels
        # (roof mat) + course strips + vertical joints; stone kept N/E/cant.
        s.seg((X0,Y0),(X1,Y0),0.55,EAVE,mat="roof",off=0.035)   # south
        s.seg((X0,Y1),(X0,Y0),0.55,EAVE,mat="roof",off=0.035)   # west
        for z in [0.95+0.62*i for i in range(11)]:   # pale mortar courses
            s.seg((X0,Y0),(X1,Y0),z,z+0.045,mat="trim",off=0.05)
            s.seg((X0,Y1),(X0,Y0),z,z+0.045,mat="trim",off=0.05)
    else:
        s.B.g.triangle("trim",P(s.T(*a),8.45),P(s.T(*b),8.45),P(s.T(*mid),9.45))
        for p in (a,b):                                       # finials
            s.box(p[0]-0.22,p[0]+0.22,p[1]-0.22,p[1]+0.22,8.45,9.05,"trim")
            s.cone(p[0],p[1],0.3,9.05,9.45,mat="trim",seg=8)
        s.cyl(mid[0],mid[1],0.05,9.3,11.2,mat="accent",seg=6) # flagpole
    s.box(X1-0.35,18.1,Y0-0.35,3.75,3.85,4.0,"trim")      # balcony edge trim
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights photo-estimated: eave/parapet 7.6/8.55 m, pediment 10.22 m with raised THE IRMA lettering (stage 5), flagpole 11.2 m; named footprint merged/too-big, original block subdivided inside it, west annex and lounge unmodelled (see README).")
if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,
        extras={"held":True,"stage":5,"footprintProblem":"too-big","status":"pending-rejudge",
                "heldReason":"stage-5 fix pending independent re-judge; judge stage3 mean 3.40 HELD footprint fit 2.5; named footprint too-big (west annex + later additions merged), original stone block subdivided inside it, annex/lounge deliberately unmodelled; pediment lettering/finials/corner sash/brick S-W differentiation added; anchor unverified"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
