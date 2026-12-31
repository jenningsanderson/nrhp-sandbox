#!/usr/bin/env python3
"""Hanna Community Hall, Front St., Hanna (83004277).
Evidence read/seen: NPS nomination Section 7 + Photos fetched to shared Wyoming NPS cache 2026-12-30 (front looking north x2, rear and west side looking southeast). Single-story white clapboard hall of two rectangles, west rectangle shorter in rear; hipped asphalt-shingled roof on south/west/east with double gables in rear; two chimneys on east side, one at top of western hip; bracketed gabled overdoor with semicircular arch at main (south) entrance; randomly spaced rectangular double-hung 8/8 and 6/6 windows; COMMUNITY HALL lettering on front.
Match: top candidate a27a0de3 v1 named "Hanna Basin Museum" (0.5 m from NRHP point, 222.2 m2, score 39.5), stepped-rear outline 17.1 m wide, west depth 12.4 m / east depth 13.9 m, tracking the two-rectangle plan. footprintProblem: none. Local frame u east, v north (front south v=-8.75, rear north stepped); origin = footprint ring vertex-mean, never NRHP point. No arguments; writes candidate.gltf (= rounds/stage-5.gltf, byte-identical copy); rounds/stage-1..3.gltf retained untouched (build(1..3) still reproduces them). Stage 5 (judge fix): whitened clapboard with geometric coursing lines, squarer 8/8-6/6 sash with pale frames (3 windows west of door, 2 east), wall-hugging bracketed gabled overdoor with semicircular arch (no posts/steps), slim brick-red chimneys, legible COMMUNITY HALL lettering east of the entrance. No generic generator, no photo textures (clapboard texture carries wall colour), no Mapillary. Stage-5 pending re-judge, publishable false."""
FOOTPRINTS=[{'gersId': 'a27a0de3-4c2e-4040-854b-e385417de48a', 'version': 1, 'outline': [[-106.5646464, 41.8691263], [-106.564748, 41.8691355], [-106.5647511, 41.8690231], [-106.5645478, 41.8690231], [-106.5645447, 41.8691492], [-106.5646464, 41.8691561], [-106.5646464, 41.8691263]]}]
import sys
from pathlib import Path
REF="83004277"; NAME="Hanna Community Hall"
GERS="a27a0de3-4c2e-4040-854b-e385417de48a"
ANG=0; EAVE=3.5; TOTAL=7.0
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.25, 0.24, 0.23, 1]; ACCENT=[0.38, 0.24, 0.2, 1]
# Stage-5 palette: near-white clapboard (texture carries the colour),
# charcoal asphalt/glass/lettering (roof mat), brick-red chimneys (accent);
# trim is post-edited to pale grey in __main__ for frames/coursing shadow.
WALL5=[0.99, 0.98, 0.95, 1]; ROOF5=[0.2, 0.2, 0.19, 1]; ACCENT5=[0.58, 0.3, 0.21, 1]
TRIM5=[0.86, 0.86, 0.83, 1]
TEXTURE="clapboard"
ANCHOR=(-106.5646474, 41.8691022)
WKB="010300000001000000070000007773a72a23a45ac0f74bd5873fef4440cf9ecbd424a45ac0742502d53fef44405238cce124a45ac0f9fb20263cef4440d781188d21a45ac0f9fb20263cef444054e8178021a45ac01bacee4740ef44407773a72a23a45ac0384fd08140ef44407773a72a23a45ac0f74bd5873fef4440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

def build(stage=5):
    fix=stage>=5
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    WEST=(-8.6,0.1,-8.75,3.68); EAST=(0.1,8.5,-8.75,5.19)
    def roof_hall(u0,u1,v0,v1):
        # Hip on south/east/west, gable at rear (north), ridge along v.
        o=0.35; um=(u0+u1)/2; vr=v0+(u1-u0)/2
        s.B.roof_quad("roof",(s.T(u0-o,v0-o),EAVE),(s.T(u0-o,v1+o),EAVE),(s.T(um,v1+o),6.1),(s.T(um,vr),6.1))
        s.B.roof_quad("roof",(s.T(u1+o,v1+o),EAVE),(s.T(u1+o,v0-o),EAVE),(s.T(um,vr),6.1),(s.T(um,v1+o),6.1))
        s.B.g.triangle("roof",P(s.T(u0-o,v0-o),EAVE),P(s.T(u1+o,v0-o),EAVE),P(s.T(um,vr),6.1))
        s.B.g.triangle("wall",P(s.T(u0,v1),EAVE),P(s.T(u1,v1),EAVE),P(s.T(um,v1),6.1))
    # Stage 1 massing: two rectangles (west shorter in rear), hall roofs,
    # bracketed gabled entrance overdoor.
    for (u0,u1,v0,v1) in (WEST,EAST):
        s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],0,EAVE,mat="wall")
        roof_hall(u0,u1,v0,v1)
    if fix:
        # Stage 5: small wall-hugging hood, 0.65 m projection, no portico.
        s.box(-3.05,-1.35,-9.35,-8.7,2.95,3.1,"trim")
        s.roof_gable(-3.05,-1.35,-9.35,-8.7,3.1,3.68,axis="v",over=0.12)
    else:
        s.box(-3.35,-1.05,-9.6,-8.7,2.95,3.1,"trim")
        s.roof_gable(-3.35,-1.05,-9.6,-8.7,3.1,3.8,axis="v",over=0.15)
    if stage<2: return s
    # Stage 2 openings/features.
    def S(u,v,w,h0,h1,k="rect",mat="accent"): s.win(((u+w/2,v),(u-w/2,v)),0.5,w,h0,h1,k,mat=mat)
    def N(u,v,w,h0,h1,k="rect",mat="accent"): s.win(((u-w/2,v),(u+w/2,v)),0.5,w,h0,h1,k,mat=mat)
    def E(u,v,w,h0,h1,k="rect",mat="accent"): s.win(((u,v-w/2),(u,v+w/2)),0.5,w,h0,h1,k,mat=mat)
    def W(u,v,w,h0,h1,k="rect",mat="accent"): s.win(((u,v+w/2),(u,v-w/2)),0.5,w,h0,h1,k,mat=mat)
    if fix:
        # Stage 5: squarer sash, charcoal glass (roof mat) in pale frames;
        # three windows west of the door, two east, per the front photos.
        # Muntin grids (8/8 front, 6/6 sides/rear) are added in stage 5
        # refinement below from this same hand-placed list.
        wins=[("S",u,-8.75,1.15,1.3,2.6) for u in (-7.2,-5.7,-4.2,1.8,4.8)]
        wins+=[("E",8.5,v,1.05,1.3,2.6) for v in (-5.0,-1.0,2.5)]
        wins+=[("W",-8.6,v,1.05,1.3,2.6) for v in (-5.0,-1.0,2.0)]
        wins+=[("N",u,3.68,1.05,1.3,2.6) for u in (-6.0,-3.5)]
        wins+=[("N",u,5.19,1.05,1.3,2.6) for u in (4.8,7.0)]
        for face,a,b,w,h0,h1 in wins:
            {"S":S,"N":N,"E":E,"W":W}[face](a,b,w,h0,h1,mat="roof")
        # Pale paneled door with round window, under the hood.
        s.box(-2.78,-1.62,-8.94,-8.76,0.18,2.58,"trim")
        s.box(-2.62,-1.78,-9.0,-8.9,0.32,2.44,"wall")
        S(-2.2,-9.02,0.52,1.78,2.3,"disc",mat="roof")
        N(-4.25,3.68,0.6,4.2,5.0,mat="roof")
        N(2.2,5.19,1.05,0.25,2.5,"door")
        N(4.3,5.19,0.6,4.2,5.0,mat="roof")
        # Slim tall brick stacks: two east, one at the western hip.
        s.chimney(6.8,-4.5,4.4,7.1,w=0.48,mat="accent")
        s.box(8.18,8.68,3.55,4.05,0,6.95,"accent")
        s.box(8.1,8.76,3.47,4.13,6.8,6.95,"trim")
        s.chimney(-6.5,0.5,5.0,6.7,w=0.45,mat="accent")
    else:
        for u in (-7.2,-5.7,-4.2,1.8,4.8): S(u,-8.75,1.0,1.15,2.75)
        S(-2.2,-8.75,1.05,0.25,2.5,"door")
        S(-2.2,-8.82,0.8,2.72,3.42,"disc")
        for v in (-5.0,-1.0,2.5): E(8.5,v,1.0,1.15,2.75)
        for v in (-5.0,-1.0,2.0): W(-8.6,v,1.0,1.15,2.75)
        for u in (-6.0,-3.5): N(u,3.68,1.0,1.15,2.75)
        N(-4.25,3.68,0.6,4.2,5.0)
        N(2.2,5.19,1.05,0.25,2.5,"door")
        for u in (4.8,7.0): N(u,5.19,1.0,1.15,2.75)
        N(4.3,5.19,0.6,4.2,5.0)
        for u in (-3.2,-1.2): s.column(u,-9.45,0,3.0,r=0.09)
        s.steps(((-1.0,-9.6),(-3.4,-9.6)),0.5,w=1.8,top=0.3,n=2)
        s.chimney(6.8,-4.5,4.4,7.0,w=0.85,mat="accent")
        s.box(7.85,8.75,3.35,4.2,0,6.9,"accent")
        s.chimney(-6.5,0.5,5.0,6.6,w=0.7,mat="accent")
    if stage<3: return s
    # Stage 3 materials/refinement: foundation and eave bands, corner
    # boards, COMMUNITY HALL sign board (lettering abstracted).
    for (u0,u1,v0,v1) in (WEST,EAST):
        s.band(u0,u1,v0,v1,0,0.5,mat="trim",off=0.09)
        s.band(u0,u1,v0,v1,3.22,EAVE,mat="trim",off=0.12)
    for u,v in ((-8.6,-8.75),(8.5,-8.75),(-8.6,3.68),(8.5,5.19)):
        s.box(u-0.15,u+0.15,v-0.15,v+0.15,0,EAVE,"trim")
    if not fix:
        s.box(2.8,6.2,-8.93,-8.8,2.95,3.3,"trim")
        s.brackets(((-3.35,-9.55),(-1.05,-9.55)),3.05,n=5)
        return s
    # ---- Stage 5 judge fixes -------------------------------------------
    # Visible horizontal clapboard coursing on every exterior face
    # (pale-grey shadow lines over the whitened wall).
    faces=[((-8.6,-8.75),(8.5,-8.75)),((8.5,-8.75),(8.5,5.19)),
           ((8.5,5.19),(0.1,5.19)),((0.1,5.19),(0.1,3.68)),
           ((0.1,3.68),(-8.6,3.68)),((-8.6,3.68),(-8.6,-8.75))]
    h=0.34
    while h<3.3:
        for p,q in faces: s.seg(p,q,h,h+0.045,mat="trim",off=0.035)
        h+=0.28
    # Muntin grids over the stage-5 sash: front 8/8 (2 cols x 4 rows per
    # sash), sides/rear 6/6 (2 x 3); pale trim bars proud of the glass.
    for face,a,b,w,h0,h1 in wins:
        rows=8 if face=="S" else 6
        for i in range(1,rows):
            hh=h0+(h1-h0)*i/rows
            if face=="S": s.box(a-w/2,a+w/2,-9.03,-8.9,hh-0.015,hh+0.015,"trim")
            elif face=="N": s.box(a-w/2,a+w/2,b+0.15,b+0.28,hh-0.015,hh+0.015,"trim")
            elif face=="E": s.box(a+0.15,a+0.28,b-w/2,b+w/2,hh-0.015,hh+0.015,"trim")
            else: s.box(a-0.28,a-0.15,b-w/2,b+w/2,hh-0.015,hh+0.015,"trim")
        if face=="S": s.box(a-0.015,a+0.015,-9.03,-8.9,h0,h1,"trim")
        elif face=="N": s.box(a-0.015,a+0.015,b+0.15,b+0.28,h0,h1,"trim")
        elif face=="E": s.box(a+0.15,a+0.28,b-0.015,b+0.015,h0,h1,"trim")
        else: s.box(a-0.28,a-0.15,b-0.015,b+0.015,h0,h1,"trim")
    # Bracketed hood: semicircular arch in the hood gable (lower half of
    # the disc masked by the hood beam), diagonal brackets to the wall.
    S(-2.2,-9.18,0.72,3.0,3.72,"disc",mat="roof")
    s.box(-2.64,-1.76,-9.52,-9.38,2.9,3.36,"trim")
    def stroke(x0,h0,x1,h1,mat="trim",th=0.09):
        import math as _mm
        du,dh=x1-x0,h1-h0; L=_mm.hypot(du,dh) or 1
        pu,ph=-dh/L*th/2,du/L*th/2
        o=[(x0+pu,h0+ph),(x1+pu,h1+ph),(x1-pu,h1-ph),(x0-pu,h0-ph)]
        s.B.poly(s.T(-0.5,-8.75),s.T(0.5,-8.75),0.5,1.0,o,mat,0.12)
    stroke(-3.0,2.95,-2.62,2.52); stroke(-1.4,2.95,-1.78,2.52)
    for u in (-2.98,-1.42):
        s.box(u-0.07,u+0.07,-9.32,-8.78,2.78,2.96,"trim")
    # Legible COMMUNITY HALL lettering east of the entrance, hand-stroked
    # block letters in charcoal on the front wall.
    LETTERS={
      "C":[(0.85,1,0.15,1),(0.15,1,0.15,0),(0.15,0,0.85,0)],
      "O":[(0.1,0,0.1,1),(0.1,1,0.9,1),(0.9,1,0.9,0),(0.9,0,0.1,0)],
      "M":[(0,0,0,1),(0,1,0.5,0.42),(0.5,0.42,1,1),(1,1,1,0)],
      "U":[(0,1,0,0),(0,0,1,0),(1,0,1,1)],
      "N":[(0,0,0,1),(0,1,1,0),(1,0,1,1)],
      "I":[(0.5,0,0.5,1),(0.15,1,0.85,1),(0.15,0,0.85,0)],
      "T":[(0,1,1,1),(0.5,1,0.5,0)],
      "Y":[(0,1,0.5,0.5),(1,1,0.5,0.5),(0.5,0.5,0.5,0)],
      "H":[(0,0,0,1),(1,0,1,1),(0,0.5,1,0.5)],
      "A":[(0,0,0.5,1),(0.5,1,1,0),(0.24,0.42,0.76,0.42)],
      "L":[(0,1,0,0),(0,0,0.9,0)],
      " ":[]}
    u=0.55
    for ch in "COMMUNITY HALL":
        for x0,y0,x1,y1 in LETTERS[ch]:
            stroke(u+x0*0.34,2.9+y0*0.42,u+x1*0.34,2.9+y1*0.42,mat="roof",th=0.062)
        u+=0.43
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Single-story hall; eave 3.5 m, ridge 6.1 m, brick chimneys 7.0 m estimated from photos.")
SPEC5=ModelSpec(REF,NAME,GERS,WALL5,ROOF5,ACCENT5,TEXTURE,EAVE,TOTAL,
 "Single-story white clapboard hall; eave 3.5 m, ridge 6.1 m, slim brick chimneys 7.1 m estimated from photos. Stage-5 fix: whitened coursed clapboard, bracketed arched overdoor, COMMUNITY HALL lettering.")
if __name__=="__main__":
    (HERE/"rounds").mkdir(exist_ok=True)
    import json, shutil
    # Stages 1-3 retained untouched; candidate is the stage-5 fix.
    print(write_model(SPEC5,build(5).B.g,HERE,"candidate",stage=5,
        extras={"held":True,"heldReason":"stage-5-pending-rejudge"}))
    # Pale-grey trim (frames/coursing) instead of the shared pale cream.
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    for _m in d["materials"]:
        if _m["name"]=="trim":
            _m["pbrMetallicRoughness"]["baseColorFactor"]=TRIM5
    p.write_text(json.dumps(d,separators=(",",":")))
    shutil.copyfile(p,HERE/"rounds"/"stage-5.gltf")
    print("trim",TRIM5,"bytes",p.stat().st_size)
