#!/usr/bin/env python3
"""Busiel, John W., House (94001094), 30 Church St., Laconia.
Evidence: NPS nomination Text Section 7 read + Photos PDF (see README for photo-view note). 1865 French Second Empire frame house, 30 Church St: 2-storey+mansard 3-bay main block, 2-bay side, lower 2-storey 5-bay ell east recessed from front with 3-bay piazza, 1-storey flat former shed; rusticated wood siding, simulated corner quoins, modillion/dentil cornices and window caps, 2/2 sash with dark shutters, curved-roof mansard dormers all sides (larger centre front with sidelights), 1-bay entrance porch shallow mansard roof on paired fluted pillars, double doors sidelights/transom, tripart stained-glass window above, cupola removed 1953 (not modelled). Photo 1 viewed: white walls, dark shutters/roof, ell+piazza right, stone church beyond.
MATCH: identity_held/merged: top score 90 point-in-footprint but footprint named Laconia Public Library 716.5m2 - merged polygon spanning library SW lobe and house NE lobe (u[-5.7,17.5] v[13.8,27.4] in frame, NRHP point inside NE lobe); REJECTED as library-only, modelled house portion only in NE lobe, library not modelled. GERS 2c1407a4-62dc-4418-8287-2a18d68fc9df v1 score 90.0 dist 0.0m area 716.5m2 sources ['OpenStreetMap']. Anchor=footprint ring vertex-mean, never NRHP point [-71.47056108899994, 43.530040392000046].
Frame u at -30deg. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="94001094"; NAME="Busiel, John W., House"; GERS="2c1407a4-62dc-4418-8287-2a18d68fc9df"
ANG=-30; EAVE=7.2; TOTAL=10.6
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.3, 0.29, 0.3, 1]; ACCENT=[0.16, 0.2, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-71.4706616,43.529870011111115)
FOOTPRINTS=[{'gersId': '2c1407a4-62dc-4418-8287-2a18d68fc9df', 'version': 1, 'outline': [[-71.470801, 43.529944], [-71.4708985, 43.5299109], [-71.4708639, 43.5298576], [-71.4708881, 43.5298477], [-71.4708444, 43.5297836], [-71.4708151, 43.5297407], [-71.47082, 43.5297293], [-71.4708113, 43.5297201], [-71.4707923, 43.5297222], [-71.4707857, 43.5297335], [-71.4707512, 43.5297465], [-71.4707283, 43.5297327], [-71.4706891, 43.5297353], [-71.4706646, 43.5297518], [-71.4706647, 43.5297708], [-71.4706759, 43.5297877], [-71.470621, 43.5298088], [-71.4706468, 43.529847], [-71.470599, 43.5298641], [-71.4706174, 43.52989], [-71.4706027, 43.5298955], [-71.4705702, 43.5298509], [-71.4705187, 43.5298684], [-71.4703738, 43.5299176], [-71.4704301, 43.5299944], [-71.4703969, 43.5300063], [-71.4704368, 43.5300617], [-71.4704732, 43.5300496], [-71.4704955, 43.5300779], [-71.4706145, 43.5300327], [-71.4705758, 43.5299776], [-71.4706429, 43.5299558], [-71.4706235, 43.5299272], [-71.470642, 43.5299206], [-71.4706616, 43.5299495], [-71.4707811, 43.5299104], [-71.470801, 43.529944]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000025000000247b849a21de51c0105b7a34d5c34540124f763323de51c09fa5d01ed4c345407dd756a222de51c0bec4b35fd2c34540d664d70723de51c02faea70cd2c345404ee08c5022de51c084faf1f2cfc34540a13da8d521de51c019ee128bcec34540609335ea21de51c0d29d712bcec345409505b8c521de51c055c444decdc345405aed067621de51c08b7be2efcdc345402a3b585a21de51c03d0cad4ecec345406023a4c920de51c0d255babbcec345404f73976920de51c0960ff747cec345405bc52cc51fde51c0b484c65dcec34540a3186a5e1fde51c0a2ff2fe8cec345406d78d55e1fde51c019309287cfc34540fc60cf8d1fde51c05aa95615d0c34540e4f38aa71ede51c0069156c6d0c34540e47dc1131fde51c01d71c806d2c34540f1a1444b1ede51c088693a96d2c345406d7b71981ede51c01d3d7e6fd3c34540327ac95a1ede51c01766a19dd3c3454038de78d21dde51c0caa07f27d2c34540032a77fa1cde51c088974cbad2c345404cf9b59a1ade51c093c90457d4c3454075a3d9861bde51c0158843dbd6c34540f26899fb1ade51c04496163fd7c345406fb5f3a21bde51c05b2ed10fd9c345403fe99f3b1cde51c002a150aad8c34540925a28991cde51c08b6ab697d9c345407fa1478c1ede51c0c1278c1cd8c3454080d2f5e91dde51c069ce554ed6c345400ee665031fde51c0aba97697d5c34540a94e07b21ede51c064a18ca7d4c34540f0879fff1ede51c0043d2f70d4c34540eaded4511fde51c00a849d62d5c34540cb040d4721de51c0b7e79e1ad4c34540247b849a21de51c0105b7a34d5c34540",-71.4706616,43.529870011111115)
T,_th=uv_transform(ANG)

def frustum(s,u0,u1,v0,v1,h0,h1,inset,mat='roof',cap=True):
    a=[(u0,v0),(u1,v0),(u1,v1),(u0,v1)]; b=[(u0+inset,v0+inset),(u1-inset,v0+inset),(u1-inset,v1-inset),(u0+inset,v1-inset)]
    for k in range(4): s.B.roof_quad(mat,(s.T(*a[k]),h0),(s.T(*a[(k+1)%4]),h0),(s.T(*b[(k+1)%4]),h1),(s.T(*b[k]),h1))
    if cap: s.box(u0+inset,u1-inset,v0+inset,v1-inset,h1-0.08,h1,mat=mat)
def mansard(s,u0,u1,v0,v1,h0,h1,inset):
    # steep curved (bell) mansard: shallow lower flare, steeper upper stage
    mid=h0+(h1-h0)*0.45; i1=inset*0.30
    frustum(s,u0,u1,v0,v1,h0,mid,i1,cap=False)
    frustum(s,u0+i1,u1-i1,v0+i1,v1-i1,mid,h1,inset-i1)
def shutters(s,seg,t,w,h0,h1):
    L=((seg[1][0]-seg[0][0])**2+(seg[1][1]-seg[0][1])**2)**0.5; dt=(w/2+0.30)/L
    for sg in (-1,1):
        s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t+sg*dt,0.52,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],'accent',0.08)
F=((-5,16.5),(5,16.5)); Lf=((-5,26.5),(-5,16.5)); Rt=((5,16.5),(5,26.5)); EF=((5,18.5),(16.5,18.5)); EB=((16.5,26.5),(5,26.5)); EE=((16.5,18.5),(16.5,26.5))
def build():
    s=UVSculptor(PTS,T,_th)
    # stage5: steep curved mansard (not plain hip); house in NE lobe only,
    # merged library polygon SW lobe not modelled (rematch owed, identity held)
    s.walls(-5,5,16.5,26.5,0,EAVE); mansard(s,-5.45,5.45,16.05,26.95,EAVE,TOTAL,2.5)
    s.walls(5,16.5,18.5,26.5,0,6.2); mansard(s,4.6,16.9,18.1,26.9,6.2,9.2,2.1)
    s.walls(5,16.5,16.9,18.5,0,.5); s.box(4.8,16.7,16.7,18.7,3.3,3.65,mat='trim')
    s.walls(-1.6,1.6,15.2,16.5,0,3.6); mansard(s,-1.85,1.85,14.95,16.75,3.6,4.55,0.75)  # porch shallow mansard
    for u in (-3.4,3.4):
     for h0,h1 in [(1.0,3.4),(4.2,6.6)]:
        s.win(F,(u+5)/10,1.15,h0,h1); shutters(s,F,(u+5)/10,1.15,h0,h1)
    s.win(F,.5,1.7,0,3.2,'door')
    for du in (-0.85,0,0.85): s.win(F,(du+5)/10,0.62,4.2,6.6)  # tripart stained-glass window
    for t in (.3,.7):
     for h0,h1 in [(1.0,3.4),(4.2,6.6)]:
        s.win(Lf,t,1.15,h0,h1); shutters(s,Lf,t,1.15,h0,h1)
        s.win(Rt,t,1.15,h0,h1); shutters(s,Rt,t,1.15,h0,h1)
    for u in (7,9.5,12,14.5):
     s.win(EF,(u-5)/11.5,1.05,.9,3.0); shutters(s,EF,(u-5)/11.5,1.05,.9,3.0)
     s.win(EF,(u-5)/11.5,1.05,3.9,5.9); shutters(s,EF,(u-5)/11.5,1.05,3.9,5.9)
     s.win(EB,(u-5)/11.5,1.05,.9,3.0); s.win(EB,(u-5)/11.5,1.05,3.9,5.9)
    # curved-roof dormers on ALL mansard slopes (larger centre front)
    s.dormer(0,16.25,'S',7.35,w=1.7,h=1.9,depth=1.9); s.dormer(-3.4,16.35,'S',7.35,w=1.1,h=1.6,depth=1.6); s.dormer(3.4,16.35,'S',7.35,w=1.1,h=1.6,depth=1.6)
    for u in (-3.4,0,3.4): s.dormer(u,26.75,'N',7.35,w=1.1,h=1.6,depth=1.6)
    for v in (19.5,23.5):
        s.dormer(-5.25,v,'W',7.35,w=1.1,h=1.6,depth=1.6); s.dormer(5.25,v,'E',7.35,w=1.1,h=1.6,depth=1.6)
    for u in (7.5,10.5,13.5):
        s.dormer(u,18.35,'S',6.35,w=1.1,h=1.5,depth=1.5); s.dormer(u,26.65,'N',6.35,w=1.1,h=1.5,depth=1.5)
    s.dormer(16.65,22.5,'E',6.35,w=1.1,h=1.5,depth=1.5)
    s.band(-5,5,16.5,26.5,6.75,EAVE,mat='trim',off=.18); s.band(5,16.5,18.5,26.5,5.8,6.2,mat='trim',off=.15)
    s.band(-5,16.5,16.5,26.5,0,.8,mat='trim',off=.05)
    # simulated corner quoins + modillions + rusticated siding bands (stage5)
    for (cu,cv) in ((-5,16.5),(5,16.5),(-5,26.5),(16.5,18.5),(16.5,26.5)):
        for i in range(5):
            hh=0.95+i*1.25; s.box(cu-0.30,cu+0.30,cv-0.30,cv+0.30,hh,hh+0.58,mat='trim')
    s.brackets(F,6.75,n=16); s.brackets(Lf,6.75,n=14); s.brackets(EF,5.8,n=18)
    for hh in (2.35,4.75): s.band(-5,5,16.5,26.5,hh,hh+0.09,mat='trim',off=0.04)
    for u in (-1.35,1.35): s.column(u,15.45,.4,3.6,.14)
    for u in (5.6,10.5,16.0): s.column(u,17.05,.5,3.3,.11)
    s.steps(((-1.6,15.2),(1.6,15.2)),.5,w=2.2,top=.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2m/total 10.6m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
