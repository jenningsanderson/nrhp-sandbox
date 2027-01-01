#!/usr/bin/env python3
"""Cherokee Public Library, 215 S. 2nd St., Cherokee (85000773).
Evidence: nomination Section 7 read, photos viewed where digitized (NPS cache-first, paced fetch, no 429). 1905 Carnegie library, parapetted box plan with distyle portico, central pavilion and recessed wings, generous tall arched windows (2 per wing on east facade, 3 on south side), raised basement, brick with stone trim, elevator addition noted in 1985 photos; 1997-98 two-floor west addition is outside the historic block modelled.
Match/footprint: Index GERS 58530b0f kept but footprintProblem too-big: 103.6x32.7 m merged polygon joins the historic east block (x 23.7..44.7, y -11.8..7.6 local) to a long west addition/neighbour; only the east historic lobe is modelled, offset east of the vertex-mean anchor so placement is true. Exact library location 42.74878,-95.551828 sits at the lobe NW corner.
Sculpt origin = footprint ring vertex-mean anchor. No arguments; writes
candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '58530b0f-0fb8-4da7-8a7e-0cb660a62468', 'version': 2, 'outline': [[-95.55179, 42.748494], [-95.55154, 42.748488], [-95.551533, 42.748659], [-95.551724, 42.748663], [-95.551723, 42.748703], [-95.551754, 42.748704], [-95.551752, 42.748745], [-95.552795, 42.748767], [-95.5528, 42.748626], [-95.552546, 42.748621], [-95.55255, 42.748519], [-95.552468, 42.748517], [-95.552469, 42.74848], [-95.552019, 42.748471], [-95.552017, 42.748529], [-95.551789, 42.748524], [-95.55179, 42.748494]]},
]
import math, sys
from pathlib import Path
REF="85000773"; NAME="Cherokee Public Library"; GERS="58530b0f-0fb8-4da7-8a7e-0cb660a62468"
ANG=0; EAVE=5.6; TOTAL=6.4
WALL=[0.52, 0.3, 0.22, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.18, 0.24, 0.3, 1]; TEXTURE="brick"
ANCHOR=(-95.5520793125, 42.748594375)
WKB="01030000000100000011000000a110018750e357c049a0c1a6ce5f4540e59b6d6e4ce357c067b96c74ce5f45408c6a11514ce357c0946de00ed45f4540c51a2e724fe357c0d55c6e30d45f4540dd5cfc6d4fe357c063b5f97fd55f4540fb5b02f04fe357c033315d88d55f45402ae09ee74fe357c092054ce0d65f45401c9947fe60e357c07aa9d898d75f4540a54e401361e357c0b8770dfad25f454048e2e5e95ce357c0a60c1cd0d25f4540e8d9acfa5ce357c0a2b77878cf5f45408a05bea25be357c001c0b167cf5f454072c3efa65be357c0e4da5031ce5f454052f17f4754e357c09180d1e5cd5f454082751c3f54e357c0c58d5bcccf5f4540b952cf8250e357c0b4226aa2cf5f4540a110018750e357c049a0c1a6ce5f4540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,1.2])
PTS=[[25,-11.5],[44.6,-11.5],[44.6,7.4],[25,7.4]]  # modeled-lobe plan pts (outward-normal reference)
T,_th=uv_transform(ANG)

def _strips(s,seg,t,w,h0,h1,mat,off,n=4):
    a,b=s.T(*seg[0]),s.T(*seg[1])
    L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
    for i in range(n):
        tt=t+((i+0.5)/n-0.5)*w/L
        s.B.poly(a,b,tt,w/n,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,off)
def R(s,seg,t,w,h0,h1,mat="accent"):
    _strips(s,seg,t,w+0.22,h0-0.07,h1+0.07,"trim",0.06)
    _strips(s,seg,t,w,h0,h1,mat,0.085)
    _strips(s,seg,t,w,(h0+h1)/2-0.04,(h0+h1)/2+0.04,"trim",0.11)
    _strips(s,seg,t,0.07,h0,h1,"trim",0.11,n=1)
def D(s,seg,t,w,h0,h1,transom=True):
    _strips(s,seg,t,w+0.22,h0-0.04,h1+0.08,"trim",0.06)
    _strips(s,seg,t,w,h0,h1,"accent",0.085)
    _strips(s,seg,t,w*0.62,h1-0.85,h1-0.18,"trim",0.11)
    if w>1.3: _strips(s,seg,t,0.08,h0,h1,"trim",0.11,n=1)
    if transom: R(s,seg,t,w,h1+0.14,h1+0.58)
def A(s,seg,t,w,h0,h1):
    a,b=s.T(*seg[0]),s.T(*seg[1]); r=w/2; spring=h1-r*0.55
    o=[(-.5,h0-0.05),(.5,h0-0.05),(.5,spring)]+[(0.5*math.cos(math.pi*i/8),spring+(r+0.14)*math.sin(math.pi*i/8)) for i in range(1,8)]+[(-.5,spring)]
    s.B.poly(a,b,t,w+0.3,o,"trim",0.045)
    _strips(s,seg,t,w,h0,spring,"accent",0.085)
    L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
    for i in range(5):
        x=((i+0.5)/5-0.5)*w; top=spring+math.sqrt(max(0.01,r*r-x*x))*0.82
        _strips(s,seg,t+x/L,w/5,spring,top,"accent",0.085,n=1)
    _strips(s,seg,t,0.07,h0,h1-0.2,"trim",0.11,n=1)
    _strips(s,seg,t,w+0.24,h0-0.14,h0-0.02,"trim",0.11)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.2)

    # historic east lobe only (merged footprint extends far west): pavilion + wings
    s.walls(25,43.6,-11.5,-6.0,0,5.6)   # south wing
    s.walls(25,43.6,2.0,7.4,0,5.6)      # north wing
    s.walls(25,44.6,-6.0,2.0,0,6.0)     # central pavilion, taller parapet
    s.box(24.8,43.8,-11.7,7.6,5.6,5.95,"roof")   # flat roof behind parapet
    # stage-5: pavilion cap is a narrow parapet trim line over a dark inset
    # roof plane, not a solid pale slab across the whole pavilion footprint
    s.box(25.3,44.3,-5.7,1.7,5.95,6.15,"roof")
    s.band(25,44.6,-6.0,2.0,6.0,6.4,mat="trim",off=0.14)
    s.walls(26.6,29.1,7.4,12.0,0,4.6)   # elevator addition, NW step of footprint
    s.box(26.4,29.3,7.2,12.2,4.6,4.85,"roof")
    # distyle portico east of pavilion
    s.box(44.6,46.6,-5.2,1.2,0,0.9,"trim")
    for v in (-4.3,0.3): s.column(46.1,v,0.9,4.9,r=0.26)
    # stage-5: layered portico entablature (architrave/frieze/cornice) with
    # dentils, replacing the plain slab
    s.box(44.5,46.7,-5.4,1.4,4.9,5.18,"trim")
    s.box(44.55,46.62,-5.32,1.32,5.18,5.5,"wall")
    s.box(44.45,46.78,-5.48,1.48,5.5,5.72,"trim")
    _strips(s,((46.62,1.32),(46.62,-5.32)),0.5,4.6,5.24,5.44,"accent",0.1,n=6)
    for i in range(13): s.box(46.55,46.8,-5.25+i*0.53,-5.02+i*0.53,5.32,5.5,"trim")
    for i in range(4):
        s.box(44.85+i*0.53,45.08+i*0.53,-5.55,-5.3,5.32,5.5,"trim")
        s.box(44.85+i*0.53,45.08+i*0.53,1.3,1.55,5.32,5.5,"trim")

    E=((44.6,2.0),(44.6,-6.0)); ES=((43.6,-6.0),(43.6,-11.5)); EN=((43.6,7.4),(43.6,2.0))
    S=((25,-11.5),(43.6,-11.5)); N=((43.6,7.4),(25,7.4)); W=((25,7.4),(25,-11.5))
    D(s,E,0.5,1.7,0.9,3.5)
    A(s,E,0.16,1.25,1.7,4.7); A(s,E,0.84,1.25,1.7,4.7)
    for seg in (ES,EN):
        A(s,seg,0.28,1.25,1.7,4.7); A(s,seg,0.72,1.25,1.7,4.7)
    for t in (0.22,0.5,0.78): A(s,S,t,1.25,1.7,4.7)
    for t in (0.3,0.62): A(s,N,t,1.25,1.7,4.7)
    for t in (0.3,0.7): R(s,W,t,1.0,1.9,4.2)
    for t in (0.22,0.5,0.78): R(s,S,t,0.9,0.25,1.05)  # basement windows
    s.steps(E,0.5,w=2.6,top=0.9,n=4)

    s.band(25,44.6,-11.5,7.4,0,0.85,mat="trim",off=0.09)      # raised basement stone
    s.band(25,43.6,-11.5,-6.0,5.25,5.6,mat="trim",off=0.08)   # wing cornice
    s.band(25,43.6,2.0,7.4,5.25,5.6,mat="trim",off=0.08)
    s.band(25,44.6,-6.0,2.0,5.6,6.0,mat="trim",off=0.08)      # pavilion frieze
    for seg in (((25,-11.5),(43.6,-11.5)),((43.6,7.4),(25,7.4))):
        for i in range(4): s.seg(seg[0],seg[1],1.5+i*1.05,1.56+i*1.05,"roof",0.025)
    _strips(s,((44.6,2.0),(44.6,-6.0)),0.5,3.2,5.15,5.75,"accent",0.1,n=6)  # LIBRARY frieze panel
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"One tall story over raised basement, parapetted flat roof to 6.4 m, distyle portico east.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":5,"status":"held-pending-re-judge","heldReason":"stage-5 fix candidate HELD pending independent re-judge; footprint_problem too-big (see README); anchor unverified"}))
