#!/usr/bin/env python3
"""The Brinkerhoff, Teton Park Rd, Moose (90000622) -- stage-5 fix.
Evidence: NPS Section 7 + photo BR-1 (east rear 3/4) in shared Wyoming
cache; judge stage 3 mean 3.40 held (materials 3.0, features 3.0).
Main lodge (1946, Jan Wilding, exaggerated rustic): partial two storey,
dressed varnished log first floor with buttress-like corner treatments,
exposed floor-joist tips on east rear, lighter vertical tongue-and-groove
plank second storey, V-pattern plank gable walls on one-storey west
front, saltbox roof, full-length west deck, north log-column entry,
wooden shutters; caretaker cottage SE + skid shed unmodelled.
Stage-5 fixes: log-below/plank-above contrast carried around gable ends
(dark log overlay + vertical plank battens), dark shutters/buttress
log-ends/joist tips, V-pattern west gables, invented pale chimney
removed for the small roof vent BR-1 shows, east eave/ridge lowered
(5.9/7.1 -> 5.55/6.55, shallower roof, wider overhang), east lower
shutters added, upper/lower openings re-clustered to BR-1 rhythm.
Match: largest candidate 96a52a8c 208.2 m2, 17.6x11.7 m, long axis N-S;
54.8 m2 SE candidate is caretaker cottage, 6.6 m2 skid shed -- lodge
only. footprintProblem: one-of-several. u=east (rear +u, deck -u),
v=north; origin = footprint ring vertex-mean, never NRHP point.
No generator, no photo textures, no Mapillary. Held, pending re-judge."""
FOOTPRINTS=[{'gersId': '96a52a8c-0693-4642-9ac5-59c6119002fe', 'version': 2, 'outline': [[-110.5936482, 43.8513493], [-110.5936706, 43.8511912], [-110.5935253, 43.8511805], [-110.5935029, 43.8513386], [-110.5936482, 43.8513493]]}]
import math, sys
from pathlib import Path
REF="90000622"; NAME='Brinkerhoff, The'
GERS="96a52a8c-0693-4642-9ac5-59c6119002fe"
ANG=-6; EAVE=5.55; TOTAL=7.05
# wall = lighter weathered vertical plank (upper storey/gables);
# roof = dark wood shingle, reused as dark varnished log (lower storey,
# shutters, buttress ends); accent = dark glazing; trim = pale chinking.
WALL=[0.73, 0.65, 0.51, 1]; ROOF=[0.32, 0.24, 0.17, 1]; ACCENT=[0.16, 0.18, 0.2, 1]
TEXTURE="clapboard"
ANCHOR=(-110.59358675, 43.851264900000004)
WKB="0103000000010000000500000013150555fea55bc07b7c8c03f9ec454030e6f8b2fea55bc04e524fd5f3ec45404f368a51fca55bc0183f8d7bf3ec4540326596f3fba55bc04569caa9f8ec454013150555fea55bc07b7c8c03f9ec4540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

NOTE="Partial two storeys: dark log first floor to 2.9 m, lighter vertical-plank east storey eave 5.55 m, saltbox ridge 6.55 m offset east, west front eave 3.5 m over deck; Section 7 + BR-1 proportion on 17.6x11.7 m footprint. No exterior chimney in BR-1 (small roof vent only)."
def diag(s,v,sgn,p,q,w=0.17):
    # thin diagonal plank strip in a gable-end (u,h) plane, offset outward
    du,dh=q[0]-p[0],q[1]-p[1]; L=math.hypot(du,dh) or 1
    nu,nh=-dh/L*w/2,du/L*w/2; vv=v+sgn*0.06
    pts=[P(s.T(p[0]-nu,vv),p[1]-nh),P(s.T(q[0]-nu,vv),q[1]-nh),
         P(s.T(q[0]+nu,vv),q[1]+nh),P(s.T(p[0]+nu,vv),p[1]+nh)]
    if sgn<0: pts=pts[::-1]
    s.B.g.quad("roof",*pts)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    # Saltbox massing: walls u -4.7..5.86 (deck strip west), v -8.79..8.79;
    # east wall two storeys, west wall one storey, ridge offset east.
    s.box(-5.88,5.88,-8.81,8.81,0,0.35,"trim")
    s.seg((5.86,-8.79),(5.86,8.79),0.3,5.55)         # east rear, 2 storeys
    s.seg((-4.7,8.79),(-4.7,-8.79),0.3,3.5)          # west front, 1 storey
    for v in (-8.79,8.79):                            # gable ends, stepped
        s.seg((-4.7,v),(5.86,v),0.3,3.5)
        s.seg((1.2,v),(5.86,v),3.5,5.55)
    # Saltbox roof, shallower + wider overhang than stage 3: long west
    # slope ridge(u=1.6,6.55)->west eave(-6.4,3.5), short east slope
    # ridge->east eave(6.4,5.55); asymmetric gable infill (plank).
    s.B.roof_quad("roof",(s.T(-6.4,-9.3),3.5),(s.T(-6.4,9.3),3.5),
                  (s.T(1.6,9.3),6.55),(s.T(1.6,-9.3),6.55))
    s.B.roof_quad("roof",(s.T(6.4,9.3),5.55),(s.T(6.4,-9.3),5.55),
                  (s.T(1.6,-9.3),6.55),(s.T(1.6,9.3),6.55))
    for v in (-8.79,8.79):
        s.B.g.triangle("wall",P(s.T(-4.7,v),3.5),P(s.T(1.6,v),6.55),P(s.T(1.6,v),3.5))
        s.B.g.triangle("wall",P(s.T(1.6,v),3.5),P(s.T(1.6,v),6.55),P(s.T(5.86,v),5.55))
        s.B.g.triangle("wall",P(s.T(1.6,v),3.5),P(s.T(5.86,v),5.55),P(s.T(5.86,v),3.5))
    s.box(-5.88,-4.7,-8.79,8.79,0.35,0.55,"roof")    # west deck
    for v in (-8.4,-5.6,-2.8,0,2.8,5.6,8.4):
        s.column(-5.75,v,0.55,3.35,r=0.12,mat="roof") # log deck posts
    # Dark log first storey overlay, carried around all four sides so the
    # storey split reads on gable ends too (upper plank stays light wall).
    s.seg((5.86,-8.79),(5.86,8.79),0.3,2.9,"roof",off=0.025)
    s.seg((-4.7,8.79),(-4.7,-8.79),0.3,2.9,"roof",off=0.025)
    for v in (-8.79,8.79):
        s.seg((-4.7,v),(5.86,v),0.3,2.9,"roof",off=0.025)
    # Vertical plank battens on east upper storey + gable upper east part.
    for i in range(19):
        v=-8.1+i*0.9
        s.seg((5.86,v),(5.86,v+0.08),3.08,5.5,"roof",off=0.02)
    for v in (-8.79,8.79):
        for i in range(6):
            u=1.7+i*0.75; top=6.5-(u-1.6)*0.235
            s.seg((u,v),(u+0.08,v),3.08,min(top,5.5),"roof",off=0.02)
        # V-pattern plank strips in west gable triangle (Section 7).
        sgn=1 if v>0 else -1
        for k in range(3):
            u0=-4.3+k*1.55
            diag(s,v,sgn,(u0,3.62),(u0+0.78,4.32+0.22*k))
            diag(s,v,sgn,(u0+1.55,3.62),(u0+0.78,4.32+0.22*k))
    # Openings re-clustered to BR-1: upper wide/pair/triple/triple groups
    # with dark shutters; lower windows shuttered, door between groups.
    E=((5.86,-8.79),(5.86,8.79)); W=((-4.7,8.79),(-4.7,-8.79))
    N=((-4.7,8.79),(5.86,8.79)); S=((5.86,-8.79),(-4.7,-8.79))
    for t,w in ((0.12,2.2),(0.34,1.5),(0.58,2.0),(0.84,2.0)):
        s.win(E,t,w,3.55,4.95)
        v=-8.79+17.58*t
        for dv in (-w/2-0.34,w/2+0.34):
            s.box(5.86,5.99,v+dv-0.3,v+dv+0.3,3.55,4.95,"roof")
    for t,w in ((0.12,1.6),(0.30,1.7),(0.80,1.9)):   # east lower, shuttered
        s.win(E,t,w,1.0,2.4)
        v=-8.79+17.58*t
        for dv in (-w/2-0.32,w/2+0.32):
            s.box(5.86,5.99,v+dv-0.28,v+dv+0.28,1.0,2.4,"roof")
    s.win(E,0.52,0.95,0.35,2.45,"door")              # plain east rear door
    for t in (0.16,0.38,0.62,0.84): s.win(W,t,2.2,0.8,2.9)  # west front glass
    s.win(W,0.5,1.1,0.55,2.6,"door")
    s.win(N,0.72,1.0,0.35,2.45,"door")               # north entry bay
    s.win(N,0.35,1.3,1.1,2.5); s.win(N,0.62,1.2,3.7,4.9)
    s.win(S,0.4,1.3,1.1,2.5); s.win(S,0.65,1.2,3.7,4.9)
    for u in (2.6,4.9): s.column(u,9.35,0.3,2.9,r=0.13,mat="roof")
    s.roof_gable(2.2,5.3,8.79,9.6,2.9,3.9,axis="v",over=0.18)  # entry gable
    s.rail(((-5.82,-8.7),(-5.82,8.7)),0.55,1.45,n=25)          # deck rail
    s.steps(E,0.52,w=1.3,top=0.35,n=2)
    # Log courses (pale chinking), buttress corner log-ends, joist tips.
    for h in (0.75,1.1,1.45,1.8,2.15,2.5):
        s.seg((5.86,-8.79),(5.86,8.79),h,h+0.035,"trim",off=0.05)
        s.seg((-4.7,8.79),(-4.7,-8.79),h,h+0.035,"trim",off=0.05)
        for v in (-8.79,8.79):
            s.seg((-4.7,v),(5.86,v),h,h+0.035,"trim",off=0.05)
    for u,v in ((5.86,-8.79),(5.86,8.79),(-4.7,-8.79),(-4.7,8.79)):
        for k in range(7):  # buttress-like stacked dark log corner ends
            w=0.34-0.02*k
            s.box(u-w,u+w,v-w,v+w,0.3+k*0.37,0.58+k*0.37,"roof")
    for i in range(17):     # exposed floor-joist tips, east rear
        v=-8.0+i*1.0
        s.box(5.86,6.18,v-0.09,v+0.09,2.72,2.92,"roof")
    s.seg((5.86,-8.79),(5.86,8.79),2.9,3.08,"roof",off=0.07)   # storey band
    for v in (-8.79,8.79):
        s.seg((-4.7,v),(5.86,v),2.9,3.08,"roof",off=0.07)
    s.seg((5.86,-8.79),(5.86,8.79),5.38,5.55,"roof",off=0.08)  # eave board
    # Small roof vent only -- BR-1 shows no exterior chimney stack.
    s.box(1.35,1.85,-3.75,-3.25,6.35,6.95,"accent")
    s.box(1.28,1.92,-3.82,-3.18,6.95,7.05,"roof")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,NOTE)
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,
        extras={"held":True,"heldReason":"stage-5 fix, pending re-judge"}))
