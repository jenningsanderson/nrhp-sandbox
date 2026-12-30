#!/usr/bin/env python3
"""MANUAL bespoke: Meadowbrook Stock Farm (91001938) - MATCHED BUILDING ONLY.
Read S7 (10 contributing buildings + 5 structures) + Photos pp.1,3,5,7,9,11
residence, 21,23,33 Big Horse Barn, 25-51 outbuildings (captions viewed).
FOOTPRINT IDENTIFICATION (major flag): GERS/ML polygon is 12.3x29.8m N-S
plus 3.6x6.9m south-west extension - that is the Big Horse Barn (gambrel
ends N/S, side facades W/E, lean-to attached to south entrance, S7 #2/#13),
NOT the 2-story cast-stone residence (NW of complex, manifest synthesis).
Model is therefore the barn at its footprint; residence + sheep barn,
granaries, ice house, coal shed, garage, chicken barn, outhouse, lean-tos,
corrals are contributing but NOT modeled (single-model-per-ref limit).
Evidence (barn): 3-story gambrel (continuous-arch) wooden barn c.1910,
concrete foundation, narrow weatherboard, wood-shingle roof, large sliding
cross-reinforced doors main/rear/side + 3rd-floor main facade, gambrel ends
symmetrical 9-pane fixed windows 1st+3rd floors, side rows 12 west / 13
east, two ventilators w/ sheet-metal caps on ridge (panels, no lettering).
Heights by photo proportion vs 12.3m width: eave 4.4m, gambrel break 8.4m,
ridge 11.7m, ventilators 13.1m. No Overture height.
Plan: x east, y north. Barn x -5.89..6.40, y -13.68..16.16;
lean-to x -5.51..-1.87, y -20.54..-13.68.
"""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import math, sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_lib import Builder, footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'25202282-837c-4618-8901-d6e10ed407d7','version':4,
  'outline':[[-109.849798,47.026245],[-109.849799,47.026306],[-109.849689,47.026307],[-109.849693,47.026577],[-109.849851,47.026576],[-109.849846,47.026245],[-109.849798,47.026245]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "91001938", "25202282-837c-4618-8901-d6e10ed407d7"
X0,X1,Y0,Y1 = -5.89,6.40,-13.68,16.16
EAVE, BREAK, RIDGE = 4.4, 8.4, 11.7
def build():
    pts,b = footprint(GERS); B=Builder(pts); g=B.g
    cx=(X0+X1)/2
    west=([X0,Y0],[X0,Y1]); east=([X1,Y1],[X1,Y0])
    south=([X1,Y0],[X0,Y0]); north=([X0,Y1],[X1,Y1])
    for seg in (west,east):
        B.wall(seg[0],seg[1],EAVE,"wall")
        B.strip(seg[0],seg[1],0,0.5,"trim",0.06)       # concrete foundation
    # gambrel roof slopes (lower steep, upper shallow), overhang ends
    for sgn in (-1,1):
        xe = cx+sgn*(X1-X0)/2; xb = cx+sgn*3.35
        B.roof_quad("roof",([xe+sgn*0.3,Y0-0.35],EAVE-0.15),([xe+sgn*0.3,Y1+0.35],EAVE-0.15),
                    ([xb,Y1+0.35],BREAK),([xb,Y0-0.35],BREAK)) if sgn<0 else \
        B.roof_quad("roof",([xe+sgn*0.3,Y1+0.35],EAVE-0.15),([xe+sgn*0.3,Y0-0.35],EAVE-0.15),
                    ([xb,Y0-0.35],BREAK),([xb,Y1+0.35],BREAK))
        if sgn<0:
            B.roof_quad("roof",([xb,Y0-0.35],BREAK),([xb,Y1+0.35],BREAK),([cx,Y1+0.35],RIDGE),([cx,Y0-0.35],RIDGE))
        else:
            B.roof_quad("roof",([xb,Y1+0.35],BREAK),([xb,Y0-0.35],BREAK),([cx,Y0-0.35],RIDGE),([cx,Y1+0.35],RIDGE))
    # gambrel end walls (profile polygon, fan triangles)
    prof=[(X0,0),(X1,0),(X1,EAVE),(cx+3.35,BREAK),(cx,RIDGE),(cx-3.35,BREAK),(X0,EAVE)]
    for y in (Y0,Y1):
        cen=[cx,4.6,-y]
        for i in range(len(prof)):
            a,c=prof[i],prof[(i+1)%len(prof)]
            g.triangle("wall",cen,[a[0],a[1],-y],[c[0],c[1],-y])
        B.strip([X0,y],[X1,y],0,0.5,"trim",0.06)
    def xbrace(seg,t,w,h0,h1,mat="trim"):
        """Sliding door panel + X brace strips on a face."""
        B.rect(seg[0],seg[1],t,w,h0,h1,mat="wall",trim=True,mullions=0)
        n,L=B.outward(seg[0],seg[1]); d=[(seg[1][0]-seg[0][0])/L,(seg[1][1]-seg[0][1])/L]
        cc=[seg[0][0]+(seg[1][0]-seg[0][0])*t+n[0]*0.11, seg[0][1]+(seg[1][1]-seg[0][1])*t+n[1]*0.11]
        for s in (1,-1):
            p1=[cc[0]-d[0]*w/2, h0, -(cc[1]-d[1]*w/2)]; p2=[cc[0]+d[0]*w/2, h0+s*(h1-h0) if s>0 else h1, -(cc[1]+d[1]*w/2)]
            if s<0: p1=[cc[0]-d[0]*w/2,h1,-(cc[1]-d[1]*w/2)]; p2=[cc[0]+d[0]*w/2,h0,-(cc[1]+d[1]*w/2)]
            # thin quad perpendicular offset in plan
            off=[-d[1]*0.0,0.09,0]
            g.quad(mat,p1,p2,[p2[0],p2[1]+0.26,p2[2]],[p1[0],p1[1]+0.26,p1[2]],u=1,v=1)
    def ts(x): return (X1-x)/(X1-X0)
    def tn(x): return (x-X0)/(X1-X0)
    # south gambrel end (main facade, photo p.21): loft X door, ground sliding
    # door, pedestrian door, flanking 9-pane windows low + high
    xbrace(south,ts(cx),3.1,5.6,10.6)
    xbrace(south,ts(cx-0.6),3.4,0.15,3.9)
    B.door(south[0],south[1],ts(X0+1.5),w=1.05,h0=0.1,h1=2.5,transom=False)
    for x in (X0+2.0,X1-2.0):
        B.rect(south[0],south[1],ts(x),1.0,1.5,2.6,mullions=2)
        B.rect(south[0],south[1],ts(x),1.0,7.3,8.4,mullions=2)
    # north end: loft door + ground door + windows
    xbrace(north,tn(cx),3.0,5.6,10.4)
    xbrace(north,tn(cx),3.4,0.15,3.9)
    for x in (X0+2.0,X1-2.0):
        B.rect(north[0],north[1],tn(x),1.0,1.5,2.6,mullions=2)
        B.rect(north[0],north[1],tn(x),1.0,7.3,8.4,mullions=2)
    # side window rows: 12 west, 13 east (9-pane), + sliding side doors
    def tw(y): return (y-Y0)/(Y1-Y0)
    def te(y): return (Y1-y)/(Y1-Y0)
    for i in range(12):
        y=Y0+2.2+i*(Y1-Y0-4.4)/11
        if abs(y-1.0)>1.9: B.rect(west[0],west[1],tw(y),0.95,1.55,2.65,mullions=2)
    for i in range(13):
        y=Y0+2.0+i*(Y1-Y0-4.0)/12
        if abs(y-6.0)>1.9: B.rect(east[0],east[1],te(y),0.95,1.55,2.65,mullions=2)
    xbrace(west,tw(1.0),3.2,0.15,3.9)
    xbrace(east,te(6.0),3.2,0.15,3.9)
    for y in (-8,10):  # small upper side windows in gambrel slope base
        B.rect(west[0],west[1],tw(y),0.8,3.35,4.25,mullions=1)
        B.rect(east[0],east[1],te(y),0.8,3.35,4.25,mullions=1)
    # two ridge ventilators with caps (panel boards, no lettering)
    for y in (-8.5,10.5):
        g.box("trim",[cx,RIDGE+0.45,-y],[1.15,1.15,1.15])
        g.box("accent",[cx,RIDGE+1.12,-y],[1.45,0.28,1.45])
        g.cylinder("accent",[cx,RIDGE+1.22,-y],0.6,0.45,segments=4)
        g.cylinder("accent",[cx,RIDGE+1.25,-y],0.09,0.55,segments=6)
    # south lean-to (footprint extension): shed roof, open south front, posts
    lx0,lx1,ly0=-5.51,-1.87,-20.54
    B.wall([lx0,ly0],[lx0,Y0],2.75,"wall"); B.wall([lx1,Y0],[lx1,ly0],2.75,"wall")
    B.wall([lx1,ly0],[lx0,ly0],2.75,"wall")
    B.rect([lx1,ly0],[lx0,ly0],0.5,3.0,0.1,2.45,mat="accent",trim=False,mullions=0)
    B.roof_quad("roof",([lx0-0.25,ly0-0.25],2.9),([lx1+0.25,ly0-0.25],2.9),
                ([lx1+0.25,Y0+0.1],3.75),([lx0-0.25,Y0+0.1],3.75))
    for x in (lx0+0.25,lx1-0.25):
        g.box("trim",[x,1.35,-(ly0+0.15)],[0.16,2.7,0.16])
    return B
if __name__=="__main__":
    B=build()
    write_model(REF,"Meadowbrook Stock Farm",GERS,B,
      [0.62,0.55,0.46,1],[0.36,0.33,0.30,1],[0.18,0.20,0.22,1],EAVE,13.5,
      "Manual bespoke MATCHED BUILDING = Big Horse Barn: S7 #2/#13 + Photos pp.21,23,33 viewed. 3-story gambrel weatherboard barn 12.3x29.8m, eave 4.4m/ridge 11.7m/ventilators 13.5m, X-braced sliding+loft doors, 12W/13E 9-pane side windows, south lean-to. MAJOR FLAG: footprint is barn, not cast-stone residence; residence+9 other contributing buildings/5 structures not modeled. No generator, no photo textures.",
      texture="clapboard")
