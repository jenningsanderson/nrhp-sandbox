#!/usr/bin/env python3
"""MANUAL bespoke Stearns Hall 95000382. Read S7 + Photos pp1,3,5,7,9 (captions 2,4,6,8,10).
S7: 1911 1.5-story balloon-frame barn, E-W, main facade east, rectangular gambrel, box cornice, cut wood shingle roof, narrow lap siding, stone/concrete foundation raised water table; east central panel door +2 symmetric boarded upper windows, porch replaced cement pad; south originally 3 high fixed 3-pane, 2 visible, asphalt shingles over siding; west secondary door SW + cement stoop, offset upper window, boarded lower; north 1-story shed addition full length, NW entrance, 3 tall boarded windows; 2 chimneys (rear roof + north addition wall), stovepipe near ridge; outhouse west separate (not modeled, flagged).
Photos p3 north addition/3 windows/chimney, p5 SE gambrel/east door+upper windows/south dark wall 2 high windows, p7 west gambrel/chimney/offset window/north addition, p9 outhouse.
Footprint ML rotated rect 18.8x13.6 incl north addition; main 18.8x9.6 + addition depth3.8. Eave3.4 total7.19 manifest retained."""

import math,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from manual_lib import Builder,footprint,write_model,P

REF,GERS="95000382","69134957-3429-43f3-a42c-2f32e69a35c0"
EU=(0.910,0.415);EV=(-0.415,0.910);O=(-5.58,-10.3)
def T(u,v):return [O[0]+u*EU[0]+v*EV[0],O[1]+u*EU[1]+v*EV[1]]
def S(a,b,c,d):return T(a,b),T(c,d)
def build():
 pts,_=footprint(GERS);B=Builder(pts);g=B.g;E,R=3.4,7.19;L,W=18.8,9.6
 faces={"south":S(0,0,L,0),"east":S(L,0,L,W),"west":S(0,W,0,0)}
 for seg in faces.values():
  B.wall(seg[0],seg[1],E,"wall");B.strip(seg[0],seg[1],0,0.45,"roof",0.08);B.strip(seg[0],seg[1],E-0.28,E,"trim",0.14) # water table/box cornice
 # south asphalt-shingle overlay
 s=faces["south"];B.strip(s[0],s[1],0.45,3.15,"roof",0.045)
 # gambrel roof: lower steep + upper shallow, both slopes
 for sgn in (0,1):
  v0= -0.3 if sgn==0 else W+0.3; v1=1.8 if sgn==0 else W-1.8; v2=W/2
  B.roof_quad("roof",(T(-0.3,v0),E),(T(L+0.3,v0),E),(T(L+0.3,v1),5.9),(T(-0.3,v1),5.9))
  B.roof_quad("roof",(T(-0.3,v1),5.9),(T(L+0.3,v1),5.9),(T(L+0.3,v2),R),(T(-0.3,v2),R))
 # gambrel gable-end profiles east/west
 prof=[(0,E),(1.8,5.9),(W/2,R),(W-1.8,5.9),(W,E)]
 for u in (0,L):
  pp=[P(T(u,v),h) for v,h in prof];cen=P(T(u,W/2),5.0)
  for i in range(len(pp)-1):g.triangle("wall",cen,pp[i],pp[i+1])
 # east facade door + 2 boarded upper + cement pad
 e=faces["east"];B.rect(e[0],e[1],0.5,1.05,0.25,2.45,mat="roof",mullions=0)
 for t in (0.32,0.68):B.rect(e[0],e[1],t,0.85,4.15,5.35,mat="accent",mullions=0)
 B.steps(e[0],e[1],0.5,w=3.2,top=0.25,n=1)
 # south 2 visible high 3-pane + boarded third outline
 for u in (5.5,11.5):B.rect(s[0],s[1],u/L,1.15,2.15,2.95,mat="accent",mullions=2)
 B.rect(s[0],s[1],16.5/L,1.15,2.15,2.95,mat="wall",mullions=0)
 # west door SW, offset upper, boarded lower
 w=faces["west"];B.rect(w[0],w[1],0.90,1.0,0.2,2.35,mat="roof",mullions=0) # t from north: SW=v small
 B.rect(w[0],w[1],0.42,0.85,4.3,5.4,mat="accent",mullions=0)
 B.rect(w[0],w[1],0.68,0.9,1.0,2.1,mat="accent",mullions=0)
 B.steps(w[0],w[1],0.90,w=1.6,top=0.25,n=1)
 # north shed addition v W..13.4 full length
 af={"north":S(0,13.4,L,13.4),"east":S(L,W,L,13.4),"west":S(0,13.4,0,W)}
 for seg in af.values():
  B.wall(seg[0],seg[1],2.65,"wall");B.strip(seg[0],seg[1],0,0.4,"roof",0.07)
 B.roof_quad("roof",(T(-0.25,13.65),2.65),(T(L+0.25,13.65),2.65),(T(L+0.25,W-0.1),3.75),(T(-0.25,W-0.1),3.75))
 n=af["north"]
 for u in (5.0,9.6,14.2):B.rect(n[0],n[1],u/L,1.0,0.95,2.45,mat="accent",mullions=0) # tall boarded
 B.rect(n[0],n[1],0.9/L,1.0,0.15,2.3,mat="roof",mullions=0) # NW entrance
 # corner boards
 for seg,t in [(faces["east"],0.02),(faces["east"],0.98),(faces["west"],0.02),(faces["west"],0.98)]:
  B.rect(seg[0],seg[1],t,0.22,0.45,E,mat="trim",trim=False,mullions=0)
 # chimneys: rear/west roof, north addition wall; stovepipe ridge
 for u,v,h0,h1 in [(3.2,W/2,6.2,8.05),(4.5,13.15,2.4,4.6)]:
  c=T(u,v);yaw=math.atan2(-EU[1],EU[0]);g.box("wall",[c[0],(h0+h1)/2,-c[1]],[0.65,h1-h0,0.65],yaw=yaw)
  g.box("trim",[c[0],h1-0.08,-c[1]],[0.82,0.16,0.82],yaw=yaw)
 c=T(10.5,W/2);g.cylinder("roof",[c[0],6.9,-c[1]],0.11,1.1,segments=8)
 return B
if __name__=="__main__":
 write_model(REF,"Stearns Hall",GERS,build(),[0.62,0.55,0.45,1],[0.30,0.26,0.22,1],[0.22,0.20,0.18,1],3.4,7.19,"Manual bespoke S7+Photos pp1,3,5,7,9 viewed. Weathered lap-siding gambrel barn hall, east door+2 boarded upper windows, south asphalt-shingle wall 2 high 3-pane windows, full-length north shed addition 3 tall boarded windows, 2 chimneys+stovepipe. Outhouse west not modeled. No generator/photo textures.",texture="clapboard")
