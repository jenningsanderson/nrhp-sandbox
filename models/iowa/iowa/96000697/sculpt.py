#!/usr/bin/env python3
"""Hughes, David and M. Maria, House (96000697), 101 W. Penn St., Williamsburg.
Evidence: nomination Section 7 read + Photos viewed (NPS cache-first, paced fetch 2026-12-31, no 429).
1901 free-classic Queen Anne, 2.5 story balloon frame, wraparound porch, hipped roof with front dormer and cross gables, metal-roofed tower with finial (wooden tower railing removed), limestone foundation, patterned masonry chimney, different siding each story (wide/narrow boards 1st, narrow 2nd, fishscale shingles attic), one-story open porch classic columns/turned spindles/dentils/pedimented portico with raised carvings, ornate brackets/modillion cornice 2nd-3rd, 8-ft oak double front doors, east entries, west portico entry, south 2nd-story balcony, 1/1 windows in 3-4 window bays, bay windows several rooms, Tudor casements attic/west. Photos: front portico+tower+cross gable, wraparound porch corner under tower, front elevation in snow.
Match/footprint: Footprint complex polygon 15.7x17.9 m incl. porch/tower bulges, area 197.3 m2; house+porch+tower modelled inside it, modern garage west not modelled. footprintProblem: none.
Sculpt origin = footprint ring vertex-mean anchor. No arguments; writes
candidate.gltf beside itself. No generator, no photo textures. HELD: independent judge held stage 5; stage-6 fix
pending independent re-judge (see README/JUDGE.md)."""
FOOTPRINTS=[{'gersId': '6e8b4d1f-e597-4880-b6c3-d2d628067d59', 'version': 2, 'outline': [[-92.007845, 41.6595011], [-92.0078929, 41.6595011], [-92.0078912, 41.6593592], [-92.0077619, 41.6593617], [-92.0077603, 41.6594407], [-92.007735, 41.6594581], [-92.0077341, 41.6594904], [-92.007753, 41.6595125], [-92.0077795, 41.6595208], [-92.0078343, 41.6595188], [-92.007845, 41.6595011]]}]
import math, sys
from pathlib import Path
REF="96000697"; NAME="Hughes, David and M. Maria, House"; GERS="6e8b4d1f-e597-4880-b6c3-d2d628067d59"
ANG=0; EAVE=7.4; TOTAL=12.6
WALL=[0.88, 0.84, 0.74, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.3, 0.38, 0.42, 1]; TEXTURE="clapboard"
ANCHOR=(-92.00779872,41.65946644)
WKB="0103000000010000000b000000fa9b5088800057c0881634886ad44440b8d73851810057c0881634886ad44440477b174a810057c08a28dce165d44440e9a9c42b7f0057c013ded4f665d4444042ad0e257f0057c05f13888d68d444403602f1ba7e0057c0894a7e1f69d4444018a42ab77e0057c05303722e6ad44440895c70067f0057c0cf66d5e76ad44440128596757f0057c01184752d6bd444405f926f5b800057c0708cae1c6bd44440fa9b5088800057c0881634886ad44440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,1.2])
PTS=footprint_from_wkb(WKB,*ANCHOR)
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
    _strips(s,seg,t,w,(h0+h1)/2-0.035,(h0+h1)/2+0.035,"trim",0.11)
    _strips(s,seg,t,0.07,h0,h1,"trim",0.11,n=1)
def D(s,seg,t,w,h0,h1):
    _strips(s,seg,t,w+0.24,h0-0.04,h1+0.09,"trim",0.06)
    _strips(s,seg,t,w,h0,h1,"accent",0.085)
    if w>1.25: _strips(s,seg,t,0.08,h0,h1,"trim",0.11,n=1)
    _strips(s,seg,t,w*0.7,h1-0.75,h1-0.15,"trim",0.11)
def A(s,seg,t,w,h0,h1,mat="accent"):
    a,b=s.T(*seg[0]),s.T(*seg[1]); r=w/2; spring=h1-r*0.62
    o=[(-.5,h0-0.05),(.5,h0-0.05),(.5,spring)]+[(0.5*math.cos(math.pi*i/8),spring+(r+0.15)*math.sin(math.pi*i/8)) for i in range(1,8)]+[(-.5,spring)]
    s.B.poly(a,b,t,w+0.3,o,"trim",0.045)
    _strips(s,seg,t,w,h0,spring,mat,0.085)
    L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
    for i in range(5):
        x=((i+0.5)/5-0.5)*w; top=spring+math.sqrt(max(0.01,r*r-x*x))*0.85
        _strips(s,seg,t+x/L,w/5,spring,top,mat,0.085,n=1)
    _strips(s,seg,t,0.07,h0,h1-0.15,"trim",0.11,n=1)
    _strips(s,seg,t,w+0.26,h0-0.15,h0-0.02,"trim",0.11)
def OCC(s,seg,t,w,h):
    _strips(s,seg,t,w+0.24,h-w/2-0.1,h+w/2+0.1,"trim",0.06,n=3)
    _strips(s,seg,t,w,h-w/2,h+w/2,"accent",0.09,n=3)


def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.2)

    s.walls(-6.8,2.6,-8.8,4.8,0,7.4)
    s.roof_hip(-6.8,2.6,-8.8,4.8,7.4,10.3,3.2,over=0.4)
    s.walls(-6.8,-1.4,-9.3,-3.5,0,7.4)  # front cross-gable block (south-west)
    s.roof_gable(-6.8,-1.4,-9.3,-3.5,7.4,10.5,axis="v",over=0.35)
    s.cyl(2.7,-7.1,2.0,0,9.3,mat="wall",seg=10)  # octagonal tower, SE
    s.cone(2.7,-7.1,2.35,9.3,12.3,mat="roof",seg=10)
    s.box(2.63,2.77,-7.17,-7.03,12.3,12.75,"trim")  # finial
    s.box(-7.1,4.9,-11.35,-8.75,0,0.75,"trim")  # porch deck south
    s.box(2.55,4.9,-9.0,-1.8,0,0.75,"trim")  # porch deck east (wraparound)
    s.shed_v_step=99  # one low porch roof plane, not segmented slabs
    s.roof_shed_v(-7.1,4.95,-11.45,-8.65,3.8,4.0,over=0.05)  # low wraparound porch roof (photo)
    s.roof_shed_u(2.55,5.0,-9.05,-1.75,4.0,3.8,over=0.05)
    for u in (-6.7,-4.4,-2.1,0.2,2.5,4.55): s.column(u,-11.05,0.75,3.4,r=0.14)
    for v in (-8.6,-6.2,-3.8): s.column(4.6,v,0.75,3.4,r=0.14)
    # === STAGE2 ===
    F=((-6.8,-9.3),(-1.4,-9.3)); F2=((-1.4,-8.8),(2.6,-8.8)); E=((2.6,-8.8),(2.6,4.8)); W=((-6.8,4.8),(-6.8,-8.8)); BK=((2.6,4.8),(-6.8,4.8))
    D(s,F,0.62,1.7,0.75,3.2)  # 8-ft double front doors
    R(s,F,0.22,1.5,1.3,3.1)
    for t in (0.3,0.72): R(s,F,t,1.0,4.5,6.7)
    for t in (0.37,0.63): R(s,F,t,0.55,8.05,8.95)  # paired attic windows in fishscale cross gable (photo)
    _strips(s,F,0.5,5.0,7.55,7.85,"trim",0.1,n=8)  # gable dentil/eave trim
    for t in (0.35,0.75): R(s,F2,t,1.15,1.3,3.1); R(s,F2,t,1.05,4.5,6.7)
    for t in (0.18,0.42,0.66,0.88): R(s,E,t,1.05,4.5,6.7)
    for t in (0.55,0.82): R(s,E,t,1.1,1.3,3.1)
    D(s,E,0.32,1.05,0.75,3.0)  # east entry
    for t in (0.25,0.55,0.85): R(s,W,t,1.05,4.5,6.7); R(s,W,t,1.05,1.3,3.1)
    for t in (0.3,0.7): R(s,BK,t,1.05,4.5,6.7); R(s,BK,t,1.05,1.3,3.1)
    TF=((1.35,-8.75),(4.05,-8.75))
    for t in (0.25,0.75): R(s,TF,t,0.85,4.6,6.8); R(s,TF,t,0.8,7.9,9.0)
    s.dormer(-0.4,-7.6,"S",7.6,w=1.3,h=1.5,depth=1.6)  # front dormer in hip
    s.box(-3.6,-0.6,-11.6,-10.9,3.72,3.98,"trim")  # portico entablature
    s.roof_gable(-3.6,-0.6,-11.6,-10.85,3.98,4.62,axis="v",over=0.06,mat="roof",gable="trim")  # low pedimented portico
    s.B.g.triangle("trim",P(s.T(-3.45,-11.62),3.98),P(s.T(-0.75,-11.62),3.98),P(s.T(-2.1,-11.62),4.58))  # pediment face
    for u in (-6.7,-4.4,-2.1,0.2,2.5,4.55): s.box(u-0.24,u+0.24,-11.3,-10.8,0.75,1.55,"wall")  # porch piers under columns
    for v in (-8.6,-6.2,-3.8): s.box(4.35,4.85,v-0.24,v+0.24,0.75,1.55,"wall")
    s.rail(((-6.7,-11.05),(-3.9,-11.05)),0.75,1.65,n=9); s.rail(((-0.3,-11.05),(4.55,-11.05)),0.75,1.65,n=12)
    s.rail(((4.6,-8.6),(4.6,-2.0)),0.75,1.65,n=12)
    s.steps(((-6.8,-11.35),(2.6,-11.35)),0.46,w=2.4,top=0.75,n=4)
    s.chimney(-1.2,1.8,7.8,11.3,w=0.85,mat="accent")  # patterned masonry chimney
    # === STAGE3 ===
    s.band(-6.8,2.6,-8.8,4.8,3.85,4.12,mat="trim",off=0.08)  # story siding change
    s.band(-6.8,2.6,-8.8,4.8,7.05,7.42,mat="trim",off=0.1)  # modillion cornice read
    s.band(-6.8,2.6,-8.8,4.8,0,0.75,mat="trim",off=0.07)  # limestone foundation (pale, not blue)
    s.brackets(((-6.8,-8.95),(2.6,-8.95)),7.05,n=12)
    for seg in (((-6.8,-8.8),(2.6,-8.8)),((2.6,4.8),(-6.8,4.8))):
        for i in range(4): s.seg(seg[0],seg[1],1.15+i*0.7,1.22+i*0.7,"roof",0.025)
    for i in range(4): s.box(-1.68,-0.72,1.32,2.28,8.3+i*0.75,8.48+i*0.75,"trim")  # chimney pattern ticks
    # stage-5 fix (same-agent review vs nomination photos)
    s.box(-0.6,1.9,-9.65,-8.8,4.15,4.38,"trim")  # south second-story balcony deck
    s.rail(((-0.6,-9.6),(1.9,-9.6)),4.38,5.25,n=9)
    s.band(-6.8,-1.4,-9.3,-3.5,6.55,7.05,mat="wall",off=0.06)  # fishscale attic story (siding tone, not blue)
    for _h in (6.68,6.88): _strips(s,F,0.5,5.2,_h,_h+0.05,"trim",0.1,n=10)  # fishscale course ticks
    for seg in (((-6.8,-8.8),(2.6,-8.8)),((2.6,-8.8),(2.6,4.8))):  # narrow 2nd-story siding lines
        for i in range(3): s.seg(seg[0],seg[1],4.55+i*0.8,4.6+i*0.8,"roof",0.025)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4 m, total 12.6 m (nomination dimensions where given, else photo proportion).")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":6,"status":"held-pending-independent-rejudge","heldReason":"independent judge HELD stage 5 (see JUDGE.md); stage-6 fix applied, pending independent re-judge"}))
