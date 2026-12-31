#!/usr/bin/env python3
"""Manges Cabin, S end of park SE of Taggart Lake, Moose (98001035).
Evidence read/seen: NPS nomination Section 7 + continuation + Photos
(1995: interior, view W to east gable, view NE/SE, east gable detail)
and HABS WY-22 sheets in the Text PDF (east/west/north/south
elevations, section: 1st floor 7'-8", total about 19'-2"), fetched
cache-first paced to shared Wyoming NPS cache 2026-12-31. 1911
one-and-one-half-story hewn square-notched log cabin, dry stone
foundation, rectangular plan, steep front-gable roof of double-layer
random-width boards over log purlins with very wide open eaves
hanging five feet over the walls on large log brackets, exposed
purlin ends; mud/sand daubing secured with small poles. East gable:
centered vertical-plank Z-brace door, exterior ladder immediately
left to large shuttered second-story opening (vertical-plank
shutters), small metal stovepipe above. South wall window opening
toward east end; north wall similar opening west of center; west
gable centered window below vertical-plank half-story door.
Match: candidate 61de2795 v2 named 'Manges Cabin' (OSM+Microsoft ML,
79.4 m2, height 2.51 m, score 62.6, dist 2.4 m, name-sim 1.00);
outline 10.06x7.84 m is the wide-eaved ROOF plan, so log walls are
modelled inset (7.4x4.8 m) under eaves reaching the outline.
footprintProblem: none. Local frame u ESE along ridge (east gable
u>0), v NNE; origin = footprint ring vertex-mean, never NRHP point.
Stage 5 fix (judge stage 3, mean 3.00): solid narrow Z-brace plank
door and tall closed plank-shutter loft opening (no glazing cross),
legible exterior ladder, large round purlin ends + continuous
diagonal log eave brackets, board-roof battens/seams + fascia.
No arguments; writes candidate.gltf (=rounds/stage-5.gltf).
No generator, no photo textures, no Mapillary, no Overpass.
PENDING-JUDGE (re-judge), publishable false."""
FOOTPRINTS=[{'gersId': '61de2795-3633-4114-8a75-e3bf00870a03', 'version': 2, 'outline': [[-110.7337922, 43.6984332], [-110.7339058, 43.6984708], [-110.7339464, 43.6984065], [-110.7338328, 43.6983689], [-110.7337922, 43.6984332]]}]
import sys
from pathlib import Path
REF="98001035"; NAME="Manges Cabin"
GERS="61de2795-3633-4114-8a75-e3bf00870a03"
ANG=-24.4; EAVE=3.1; TOTAL=5.9
WALL=[0.42,0.32,0.22,1]; ROOF=[0.48,0.44,0.40,1]; ACCENT=[0.16,0.18,0.20,1]
TEXTURE="clapboard"  # horizontal log coursing
ANCHOR=(-110.7338693, 43.6984199)
WKB="01030000000100000005000000d5438f73f6ae5bc06638544266d9454010560850f8ae5bc0019bbd7d67d94540154152faf8ae5bc02b685a6265d94540db2ed91df7ae5bc09105f12664d94540d5438f73f6ae5bc06638544266d94540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder, P
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# Walls inset from the 10.06x7.84 roof outline by the 5-ft eaves.
U0,U1,V0,V1=-3.7,3.7,-2.4,2.4
def plank_u(s,u,sgn,vc,w,h0,h1,z=False):
    """Solid vertical-plank panel on a gable (u=const) face: pale board
    frame, wall-mat planks, dark seams, roof-mat ledges (+Z diagonal).
    Never win(): its mullion cross reads as glazing."""
    a,b=sorted((u,u+sgn*0.16)); s.box(a,b,vc-w/2-0.09,vc+w/2+0.09,h0-0.09,h1+0.09,"trim")
    a,b=sorted((u+sgn*0.04,u+sgn*0.20)); s.box(a,b,vc-w/2,vc+w/2,h0,h1,"wall")
    a,b=sorted((u+sgn*0.20,u+sgn*0.26))
    for dv in (-w/6,w/6): s.box(a,b,vc+dv-0.025,vc+dv+0.025,h0,h1,"accent")
    for f in (0.08,0.5,0.92):
        h=h0+f*(h1-h0); s.box(a,b,vc-w/2,vc+w/2,h-0.09,h+0.09,"roof")
    if z:
        for k in range(7):
            f=k/6; h=h0+0.18+f*(h1-h0-0.36); v=vc-w/2+0.10+f*(w-0.20)
            s.box(a,b,v-0.11,v+0.11,h-0.10,h+0.10,"roof")
def dark_u(s,u,sgn,vc,w,h0,h1):
    a,b=sorted((u,u+sgn*0.12)); s.box(a,b,vc-w/2-0.09,vc+w/2+0.09,h0-0.09,h1+0.09,"trim")
    a,b=sorted((u+sgn*0.04,u+sgn*0.16)); s.box(a,b,vc-w/2,vc+w/2,h0,h1,"accent")
def dark_v(s,v,sgn,uc,w,h0,h1):
    a,b=sorted((v,v+sgn*0.12)); s.box(uc-w/2-0.09,uc+w/2+0.09,a,b,h0-0.09,h1+0.09,"trim")
    a,b=sorted((v+sgn*0.04,v+sgn*0.16)); s.box(uc-w/2,uc+w/2,a,b,h0,h1,"accent")
def log_u(s,u0,u1,v,h,r):
    """Round log along u (purlin), pale end-grain cap at outer end."""
    import math
    pts=[(v+r*math.cos(k*math.pi/4),h+r*math.sin(k*math.pi/4)) for k in range(8)]
    for k in range(8):
        (v0,h0),(v1,h1)=pts[k],pts[(k+1)%8]
        s.B.g.quad("wall",P(s.T(u0,v0),h0),P(s.T(u1,v0),h0),P(s.T(u1,v1),h1),P(s.T(u0,v1),h1))
    ue=u1 if abs(u1)>abs(u0) else u0
    for k in range(8):
        (v0,h0),(v1,h1)=pts[k],pts[(k+1)%8]
        s.B.g.triangle("trim",P(s.T(ue,v),h),P(s.T(ue,v0),h0),P(s.T(ue,v1),h1))
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.0); s.B.c=s.T(0,0)
    # Log box on stone foundation, gable triangles, steep board roof
    # planes reaching the outline eaves (tips low).
    s.walls(U0,U1,V0,V1,0,EAVE)
    for u in (U0,U1):
        s.B.g.triangle("wall",P(s.T(u,V0),EAVE),P(s.T(u,V1),EAVE),P(s.T(u,0),5.55))
    for vtip in (-3.92,3.92):
        s.B.roof_quad("roof",(s.T(-5.03,vtip),2.05),(s.T(5.03,vtip),2.05),
                      (s.T(5.03,0),TOTAL),(s.T(-5.03,0),TOTAL))
        # eave fascia (roof thickness at the tips) + board seams
        s.box(-5.03,5.03,min(vtip,vtip-0.10 if vtip>0 else vtip+0.10),
              max(vtip,vtip-0.10 if vtip>0 else vtip+0.10),1.86,2.08,"wall")
        sgn=1 if vtip>0 else -1
        for av in (1.30,2.60):  # horizontal board seams up the slope
            h=TOTAL-av/3.92*(TOTAL-2.05)
            s.box(-5.03,5.03,sgn*av-0.05,sgn*av+0.05,h+0.01,h+0.09,"accent")
        for u in (-4.4,-3.3,-2.2,-1.1,0,1.1,2.2,3.3,4.4):  # battens
            s.B.roof_quad("accent",(s.T(u-0.05,vtip),2.10),(s.T(u+0.05,vtip),2.10),
                          (s.T(u+0.05,sgn*0.12),5.82),(s.T(u-0.05,sgn*0.12),5.82))
    for sgn in (-1,1):  # sloped gable fascia along both roof edges
        for vs in (-1,1):
            s.B.roof_quad("wall",(s.T(sgn*5.03,vs*3.92),1.98),(s.T(sgn*4.93,vs*3.92),1.98),
                          (s.T(sgn*4.93,0),5.83),(s.T(sgn*5.03,0),5.83))
    # Large exposed round purlin ends under both gable overhangs,
    # spaced as purlins (5 per gable), following the roof slope.
    for sgn in (-1,1):
        for v in (-2.4,-1.2,0,1.2,2.4):
            h=5.50-abs(v)*0.98
            log_u(s,sgn*3.55,sgn*4.98,v,h,0.17)
    # Openings/features, per Section 7 + HABS elevations.
    plank_u(s,U1,1,0,0.82,0.22,2.32,z=True)       # narrow Z-brace door
    plank_u(s,U1,1,0,0.98,3.28,4.98)              # tall shuttered loft
    s.box(U1+0.20,U1+0.27,-0.035,0.035,3.28,4.98,"accent")  # shutter split
    # Exterior ladder immediately left (north) of the east door,
    # thick pale-weathered rails/rungs standing off the log wall.
    for v in (0.82,1.30):
        s.box(U1+0.16,U1+0.34,v-0.07,v+0.07,0.05,3.62,"roof")
    for k in range(9):
        s.box(U1+0.16,U1+0.34,0.82,1.30,0.32+k*0.38,0.46+k*0.38,"roof")
    s.cyl(U1-0.5,0.0,0.09,5.2,6.15,mat="accent")  # metal stovepipe
    plank_u(s,U0,-1,0,0.82,3.32,4.72,z=True)      # west half-story door
    dark_u(s,U0,-1,0,0.85,1.05,2.15)              # west window below it
    dark_v(s,V0,-1,2.05,0.85,1.15,2.30)           # south, toward east
    dark_v(s,V1,1,-0.85,0.85,1.15,2.30)           # north, west of center
    # Materials: stone foundation band, log-course shadow lines,
    # square-notch corner stacks, large diagonal log eave brackets.
    s.band(U0,U1,V0,V1,0,0.42,mat="trim",off=0.10)
    for k in range(1,8):
        s.band(U0,U1,V0,V1,0.42*k,0.42*k+0.07,mat="accent",off=0.035)
    for u in (U0,U1):
        for v in (V0,V1):
            for k in range(7):
                wdt=0.30 if k%2 else 0.22
                s.box(u-wdt,u+wdt,v-wdt,v+wdt,0.15+k*0.42,0.42+k*0.42,"wall")
    for u in (-3.2,-1.1,1.1,3.2):  # continuous diagonal brackets N+S
        for sgn in (-1,1):
            for k in range(6):     # thick overlapping steps = one beam
                v=sgn*(2.30+k*0.26)
                s.box(u-0.15,u+0.15,min(v,v+sgn*0.42),max(v,v+sgn*0.42),
                      1.78+k*0.20,2.12+k*0.20,"wall")
    for v in (-1.8,1.8):           # diagonal gable brackets E+W
        for sgn in (-1,1):
            for k in range(5):
                u=sgn*(3.60+k*0.28)
                s.box(min(u,u+sgn*0.44),max(u,u+sgn*0.44),v-0.15,v+0.15,
                      2.10+k*0.30,2.46+k*0.30,"wall")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "HABS section total about 19'-2\" (5.84 m) modelled 5.9 m ridge; wall top 3.1 m, eave tips 2.05 m at the 5-ft overhang; Overture height 2.51 m is the low eave read.")
if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    print(write_model(SPEC,build().B.g,HERE,"candidate",
        extras={"stage":5,"status":"pending-judge","footprintProblem":"none",
                "heldReason":"stage-5 fix pending re-judge; named footprint is roof plan, walls inset under 5-ft eaves; anchor unverified"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
