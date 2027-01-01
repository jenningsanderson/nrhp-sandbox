#!/usr/bin/env python3
"""St. George's Episcopal Church, Le Mars (76000797). Evidence: NPS nomination Text Section 7 read + Photos viewed (cache-first, paced fetch 2026-12-31, no 429). 1881 white 40x60ft clapboard church facing west, wood-shingle gable roof, limestone foundation, vertical-board band to bottoms of arched stained-glass windows, double door in attached west tower (narthex), steeple removed c.1900 and gable extended over tower (no steeple modelled), 1963 parish hall 48x50ft at rear (east). Photo: south side four tall lancets, tower west with cross and entrance stair. Match: Top candidate 3271eac8 (score 37.9, dist 2.1m, 538m2, 42.9x16.6m) covers church + connector + 1963 parish hall, far longer than the 60ft church: footprintProblem too-big; church modelled at documented size at west end, hall as lower secondary east volume. Anchor = footprint ring vertex-mean, never NRHP point. No arguments; writes candidate.gltf beside itself. No generator, no photo textures. Stage-5 fix per JUDGE.md (2026-12-31 HELD 3.30): enlarged dark west-tower cross proud of gable, wider double door with trim surround, wider entrance stair with cheek rails, connector narrowed/lowered as shadow gap and 1963 hall lowered in trim-beige so documented church dominates; merged footprint too-big documented, no re-match. HELD pending re-judge."""
FOOTPRINTS=[{'gersId': '3271eac8-6181-430e-8b29-a1bf589928aa', 'version': 4, 'outline': [[-96.1645788, 42.787902], [-96.164443, 42.7879027], [-96.1644444, 42.7880522], [-96.1649271, 42.7880498], [-96.1649268, 42.7880144], [-96.164966, 42.7880142], [-96.1649657, 42.7879748], [-96.1649281, 42.787975], [-96.1649277, 42.7879337], [-96.164689, 42.7879349], [-96.1646896, 42.7879979], [-96.1646424, 42.7879981], [-96.1646418, 42.7879371], [-96.1645791, 42.7879374], [-96.1645788, 42.787902]]}]
import math, sys
from pathlib import Path
REF="76000797"; NAME="St. George's Episcopal Church"; GERS="3271eac8-6181-430e-8b29-a1bf589928aa"
ANG=0; EAVE=4.6; TOTAL=8.4
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.35, 0.3, 0.26, 1]; ACCENT=[0.25, 0.3, 0.38, 1]; TEXTURE="clapboard"
ANCHOR=(-96.16473925, 42.78797316)
WKB="0103000000010000000f0000005be78475880a58c0fc3905f9d964454098c3ee3b860a58c00d77e4fed9644540a900ce41860a58c03b45fde4de644540582e652a8e0a58c0474fdbd0de644540f90e23298e0a58c07763e6a7dd644540edbc8dcd8e0a58c04de438a6dd6445408d9d4bcc8e0a58c03c09b65bdc64454040ec962e8e0a58c06688635ddc644540176de92c8e0a58c04975f002db644540b340bb438a0a58c04370010ddb644540727f3f468a0a58c089e87c1ddd6445403de24680890a58c0b3672a1fdd6445407ea3c27d890a58c00de7751fdb644540ba06c776880a58c0cb25fa21db6445405be78475880a58c0fc3905f9d9644540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

def _strips(s,seg,t,w,h0,h1,mat,off,n=4):
    a,b=s.T(*seg[0]),s.T(*seg[1]); L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
    for i in range(n):
        tt=t+((i+0.5)/n-0.5)*w/L
        s.B.poly(a,b,tt,w/n,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,off)
def R(s,seg,t,w,h0,h1,mat="accent"):
    _strips(s,seg,t,w+0.2,h0-0.06,h1+0.06,"trim",0.055); _strips(s,seg,t,w,h0,h1,mat,0.08)
    _strips(s,seg,t,w,(h0+h1)/2-0.035,(h0+h1)/2+0.035,"trim",0.105); _strips(s,seg,t,0.07,h0,h1,"trim",0.105,n=1)
def D(s,seg,t,w,h0,h1):
    _strips(s,seg,t,w+0.2,h0-0.03,h1+0.07,"trim",0.055); _strips(s,seg,t,w,h0,h1,"accent",0.08)
    _strips(s,seg,t,w*0.6,h1-0.8,h1-0.16,"trim",0.105)
    if w>1.25: _strips(s,seg,t,0.08,h0,h1,"trim",0.105,n=1)
def A(s,seg,t,w,h0,h1):
    a,b=s.T(*seg[0]),s.T(*seg[1]); r=w/2; spring=h1-r*0.9
    o=[(-.5,h0-0.05),(.5,h0-0.05),(.5,spring)]+[(0.5*math.cos(math.pi*i/8),spring+(r+0.16)*math.sin(math.pi*i/8)) for i in range(1,8)]+[(-.5,spring)]
    s.B.poly(a,b,t,w+0.26,o,"trim",0.04); _strips(s,seg,t,w,h0,spring,"accent",0.08)
    L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
    for i in range(5):
        x=((i+0.5)/5-0.5)*w; top=spring+math.sqrt(max(0.01,r*r-x*x))*0.92
        _strips(s,seg,t+x/L,w/5,spring,top,"accent",0.08,n=1)
    _strips(s,seg,t,0.07,h0,h1-0.15,"trim",0.105,n=1)

def massing(s):
    s.walls(-15.3,2.7,-4.4,8.5,0,4.6)                 # nave 18.0x12.9m = 60x40ft documented
    s.roof_gable(-15.3,2.7,-4.4,8.5,4.6,8.4,axis="u",over=0.35)
    s.walls(-18.5,-15.3,0.2,4.5,0,5.4)                # attached west tower/narthex
    s.roof_gable(-18.5,-15.3,0.2,4.5,5.4,7.6,axis="u",over=0.25)  # gable extended over tower, steeple removed
    s.walls(2.7,13.1,-2.4,1.6,0,2.6,mat="trim")       # connector: narrowed/lowered shadow gap (stage 5)
    s.roof_shed_v(2.7,13.1,-2.4,1.6,2.9,2.6,over=0.15)
    s.walls(13.1,24.2,-7.9,8.7,0,3.1,mat="trim")      # 1963 parish hall: lower, beige vs white church
    s.roof_gable(13.1,24.2,-7.9,8.7,3.1,4.6,axis="u",over=0.3)

def openings(s):
    S=((-15.3,-4.4),(2.7,-4.4)); N=((2.7,8.5),(-15.3,8.5)); W=((-18.5,4.5),(-18.5,0.2))
    for t in (0.16,0.39,0.62,0.85): A(s,S,t,1.0,1.5,4.2); A(s,N,t,1.0,1.5,4.2)  # four lancets each side (photo south)
    A(s,((-15.3,-4.4),(-15.3,0.2)),0.5,0.9,1.6,4.0)
    D(s,W,0.5,1.9,0.55,3.25)                          # front double door in tower, enlarged (stage 5)
    A(s,W,0.5,1.0,3.65,5.25)                          # tower lancet above door
    s.steps(W,0.5,w=3.3,top=0.6,n=5)                  # entrance stair, widened (stage 5)
    for t in (0.25,0.5,0.75):
        R(s,((13.1,-7.9),(24.2,-7.9)),t,1.4,1.1,2.7); R(s,((24.2,8.7),(13.1,8.7)),t,1.4,1.1,2.7)
    D(s,((24.2,-7.9),(24.2,8.7)),0.5,1.2,0.1,2.4)

def refinement(s):
    s.band(-15.3,2.7,-4.4,8.5,0,0.7,mat="trim",off=0.09)   # limestone foundation
    s.band(-15.3,2.7,-4.4,8.5,0.7,1.45,mat="trim",off=0.05) # vertical-board band to window bottoms
    s.band(-18.5,-15.3,0.2,4.5,0,0.7,mat="trim",off=0.09)
    # stage 5: large dark cross proud of west gable (was thin trim, illegible on white wall)
    s.box(-19.05,-18.68,2.16,2.54,5.15,8.05,"accent"); s.box(-19.05,-18.68,1.5,3.2,6.72,7.1,"accent")
    for v in (1.28,3.42): s.box(-18.72,-18.42,v-0.16,v+0.16,0.55,3.45,"trim")  # door surround pilasters
    s.box(-18.72,-18.42,1.12,3.58,3.32,3.58,"trim")   # door lintel
    for v in (0.72,3.98): s.box(-20.15,-18.55,v-0.11,v+0.11,0.0,0.95,"trim")  # stair cheek rails
    for x in (-14.5,-8.0,-1.5,2.0): s.box(x-0.14,x+0.14,-4.58,-4.4,0.7,4.6,"trim")  # corner/buttress boards south

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1881 white 40x60ft clapboard church facing west, wood-shingle gable roof, limestone foundation, vertical-board band to bottoms of arched stained-glass windows, double door in attac')
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":5,"status":"held-pending-re-judge","footprintProblem":"too-big"}))
