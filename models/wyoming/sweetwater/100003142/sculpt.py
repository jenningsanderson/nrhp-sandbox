#!/usr/bin/env python3
"""Outlaw Inn, 1630 Elk St., Rock Springs (100003142).
Evidence: 1965-66 Whitaker & Hall, 100 rooms, triangular 3 wings around covered atrium/skylights, rear NE 287x46ft, NW/SE 176/168x46ft, entry SW, 2-story shed roofs 2:12 eaves 8ft, brown lomastone rubble, aluminum glass, massive gable porte-cochere on 5 stone piers/trusses, glass entry central stone pier, drive-up door+full glass rooms, south kitchen/liquor projection. Text photos/figures viewed; Photos PDF not digitized.
Match: aa55c2c6 v2 named BEST WESTERN Outlaw Inn, point-in, overlap 1.00, 4760m2 triangle vs 3080m2 building. footprintProblem: merged/oversize incl porte-cochere/shelters; Overture height 5.85 understates peak; anchor unverified. Laundry/garage excluded/unmodelled.
u at 0deg from east, metres rel primary ring vertex-mean anchor. No args, writes candidate.gltf. No generator/textures. STAGE5 judge-fix round (HELD stage3, pending-rejudge); see README."""
FOOTPRINTS=[{'gersId': 'aa55c2c6-0253-4e20-82de-75968e031086', 'version': 2, 'outline': [[-109.2290485, 41.6123177], [-109.2297861, 41.6129173], [-109.2299095, 41.6128371], [-109.2301268, 41.612799], [-109.2299819, 41.6123357], [-109.2300758, 41.6122555], [-109.2299685, 41.6121673], [-109.229872, 41.6122254], [-109.2297781, 41.6122054], [-109.2297432, 41.6121232], [-109.2296574, 41.6121552], [-109.2292738, 41.612075], [-109.2291987, 41.6122094], [-109.2290485, 41.6123177]]}]
import math, sys
from pathlib import Path
REF="100003142"; NAME='Outlaw Inn'; GERS="aa55c2c6-0253-4e20-82de-75968e031086"
ANG=0; EAVE=4.9; TOTAL=9.5
WALL=[0.48, 0.34, 0.24, 1]; ROOF=[0.70, 0.56, 0.40, 1]; ACCENT=[0.16, 0.20, 0.25, 1]; TEXTURE="stone"
ANCHOR=(-109.22967634285715, 41.612352921428574); WKB="0103000000010000000e000000aa2c0abba84e5bc08721286d60ce4440d324c2d0b44e5bc08953f71274ce44408be255d6b64e5bc04323337271ce4440b8fbc165ba4e5bc0c102983270ce444001cb0006b84e5bc02ed6260461ce44407726d98fb94e5bc0e8a562635ece44400da7cccdb74e5bc01f97827f5bce444008910c39b64e5bc0e863e3665dce4440923534afb44e5bc0a1b71dbf5cce44409e9ed21cb44e5bc0ba8f920d5ace44403392f3b4b24e5bc0c509021a5bce44401935046cac4e5bc07fd93d7958ce444049320631ab4e5bc0e2a6abe05cce4440aa2c0abba84e5bc08721286d60ce4440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR); T,_th=uv_transform(ANG)
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.4m total 9.5m; see README.')
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    # Documented wings inside oversize outline: 46ft (14m) deep strips, low outer
    # eave 2.7m (8ft) shed-roofing 2:12 up to 4.9m courtside; two-level inner face.
    def wing(a,b,rooms=True,solid_from=None):
        ax,ay=a; bx,by=b; dx,dy=bx-ax,by-ay; L=math.hypot(dx,dy)
        nx,ny=-dy/L,dx/L
        if (0-(ax+bx)/2)*nx+(8-(ay+by)/2)*ny<0: nx,ny=-nx,-ny
        a2=(ax+14*nx,ay+14*ny); b2=(bx+14*nx,by+14*ny)
        s.seg(a,b,0,2.7,"wall"); s.seg(b2,a2,0,4.9,"wall")
        s.seg(b,b2,0,4.9,"wall"); s.seg(a2,a,0,4.9,"wall")
        # shed roof plane with extended eave, pale tar-and-gravel
        s.B.roof_quad("roof",((ax-1.2*nx,ay-1.2*ny),2.75),((bx-1.2*nx,by-1.2*ny),2.75),
                      ((bx+14.4*nx,by+14.4*ny),5.05),((ax+14.4*nx,ay+14.4*ny),5.05))
        # exposed beam ends under outer eave
        n=max(4,int(L/3.7))
        for i in range(n+1):
            t=i/n; x,y=ax+dx*t,ay+dy*t
            s.box(x-0.14,x+0.14,y-0.14,y+0.14,2.42,2.72,"accent")
        if rooms:
            for i in range(n):
                t=(i+0.5)/n
                if solid_from is not None and t>solid_from: continue
                # drive-up room: full-height glass + door, regular rhythm
                s.win((a,b),t,2.5,0.15,2.45,"rect","accent")
        # courtside two levels of aluminium/glass room fronts
        for i in range(n):
            t=(i+0.5)/n
            s.win((b2,a2),t,2.4,0.2,2.3,"rect","accent")
            s.win((b2,a2),t,2.4,2.75,4.65,"rect","accent")
        return a2,b2
    rear=wing((52.3,-3.9),(-9.1,62.4))          # rear NE 287x46ft
    nw=wing((-37.5,49.3),(-25.4,-1.9))          # NW 176x46ft
    south=wing((39.8,-16.3),(1.6,-21.9),solid_from=0.45)  # SE 168ft; kitchen/liquor solid stone stretch
    wing((-9.1,62.4),(-37.5,49.3),rooms=False)  # north junction
    wing((-25.4,-1.9),(-33.2,-10.8))            # west-facing drive-up wing to entry
    wing((1.6,-21.9),(-24.3,-20.5),solid_from=0.35)  # south kitchen/liquor projection to entry
    # Atrium: three slopes to central point, two skylight rows per slope
    inner=[rear[0],rear[1],nw[0],nw[1],south[1],south[0]]
    cx,cy,cz=2.0,11.0,7.6
    for i in range(len(inner)):
        p,q=inner[i],inner[(i+1)%len(inner)]
        s.B.g.triangle("roof",P(p,5.0),P(q,5.0),P((cx,cy),cz))
        for f in (0.38,0.68):
            for t in (0.25,0.5,0.75):
                x=(p[0]+(q[0]-p[0])*t)*(1-f)+cx*f; y=(p[1]+(q[1]-p[1])*t)*(1-f)+cy*f
                s.box(x-1.1,x+1.1,y-0.5,y+0.5,5.0+(cz-5.0)*f+0.06,5.0+(cz-5.0)*f+0.22,"accent")
    s.B.g.triangle("roof",P(south[1],5.0),P(nw[1],5.0),P((-28.8,-15.6),5.2))
    # Glazed SW entry with central stone pier, between NW and south wings
    s.win(((-33.2,-10.8),(-24.3,-20.5)),0.28,4.6,0.15,4.6,"rect","accent")
    s.win(((-33.2,-10.8),(-24.3,-20.5)),0.72,4.6,0.15,4.6,"rect","accent")
    s.box(-30.1,-27.5,-17.4,-14.8,0,5.4,"wall")
    s.B.g.triangle("accent",P((-33.2,-10.8),4.6),P((-24.3,-20.5),4.6),P((-28.8,-15.6),6.6))
    # Massive gabled porte-cochere SW of entry: 5 stone piers, exposed trusses
    C=(-28.8,-15.6); d=(-0.707,-0.707); pp=(0.707,-0.707)
    def pt(out,side): return (C[0]+d[0]*out+pp[0]*side,C[1]+d[1]*out+pp[1]*side)
    for out,side in ((13,-9),(13,9),(4,-9),(4,9),(13,0)):
        x,y=pt(out,side); s.box(x-0.85,x+0.85,y-0.85,y+0.85,0,6.3,"wall")
        s.box(x-1.05,x+1.05,y-1.05,y+1.05,0,0.7,"wall")
    # gable roof planes (ridge along entry axis)
    s.B.roof_quad("roof",(pt(15.5,-10.5),6.4),(pt(-1,-10.5),6.4),(pt(-1,0),9.3),(pt(15.5,0),9.3))
    s.B.roof_quad("roof",(pt(-1,10.5),6.4),(pt(15.5,10.5),6.4),(pt(15.5,0),9.3),(pt(-1,0),9.3))
    s.B.g.triangle("accent",P(pt(15.5,-10.5),6.4),P(pt(15.5,10.5),6.4),P(pt(15.5,0),9.3))
    for out in (3,8,13):  # truss ties + king posts, dark timber
        x,y=pt(out,0)
        s.B.g.box("accent",[x,6.15,-y],[19.5,0.38,0.38],yaw=math.radians(45))
        s.box(x-0.2,x+0.2,y-0.2,y+0.2,6.3,9.1,"accent")
    return s

if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=3,wall_color=[1,1,1,1],extras={"held":True,"stage":5,"status":"pending-rejudge","heldReason":"HELD stage3 mean 2.20; stage5 fix pending independent re-judge; footprintProblem: too-big; see README"}))
