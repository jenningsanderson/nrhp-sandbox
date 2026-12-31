#!/usr/bin/env python3
"""Clambake Club of Newport (95001267), Middletown, Newport County, RI.
Evidence: Nomination: 'one-story, wood-framed building with an L-shape plan... gabled roofs enclose each leg... horizontal weathered cedar-board siding... main roofs cedar shingles punctuated by large stone chimneys... stone foundation/piers'; north elevation 'cross-gabled projecting bay forms main entrance, arched fan-light above door, sidelights, flat roof on two stone piers; east secondary cross-gabled bay with large six-part multi-light window'; south 'series of enclosed porches with large single-light windows, cross-gabled Members Room bay with projecting bay window'. Photo 1 north: long low shingled gabled range, stone chimneys, entrance canopy centre.
Match: Chosen named 'Clambake Club of Newport' 04f5e7db v2 score 61.3 name-sim 1.00, dist 3.7m, area 793.6m2, L-plan 50.4x46.0m bbox. Site also has Chef's/Guest cottages: main clubhouse only, one-of-several.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -16 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate); stage-5 fix (judge 3.1 HELD): enlarged/regularized porch + multi-light windows, legible entrance canopy on stone piers with fanlight/sidelights, six-part Long Room window, cedar-board wall vs cedar-shingle roof vs stone tones separated, panel diagonals suppressed (0.9m panels)."""
import base64, json, math, struct, sys
from pathlib import Path
REF="95001267"; NAME="Clambake Club of Newport"; GERS="04f5e7db-7492-430d-ab02-722092092c0d"
ANG=-16; EAVE=3.6; TOTAL=7.4
WALL=[0.68, 0.59, 0.46]; ROOF=[0.29, 0.24, 0.19]; ACCENT=[0.13, 0.19, 0.24]; TRIM=[0.88, 0.82, 0.70]; TEXTURE="clapboard"
EXTRA={"stone":[0.58,0.54,0.48],"cedar-roof":[0.29,0.24,0.19],"door-wood":[0.50,0.35,0.22],"cedar-light":[0.39,0.33,0.26]}
ANCHOR=(-71.27510965, 41.47993420)
FOOTPRINTS=[
 {'gersId': '04f5e7db-7492-430d-ab02-722092092c0d', 'version': 2, 'outline': [[-71.2748202, 41.47989], [-71.2748978, 41.4800037], [-71.2749401, 41.4799875], [-71.2749648, 41.4800237], [-71.2749804, 41.4800177], [-71.2750805, 41.4801643], [-71.2751044, 41.4801551], [-71.275109, 41.4801619], [-71.2751898, 41.4801309], [-71.2751481, 41.4800698], [-71.2751629, 41.4800641], [-71.2750896, 41.4799568], [-71.275216, 41.4799083], [-71.2752259, 41.4799227], [-71.275321, 41.4798863], [-71.2753008, 41.4798567], [-71.2754202, 41.4798109], [-71.2753774, 41.4797482], [-71.2752551, 41.4797951], [-71.2752456, 41.4797811], [-71.2751841, 41.4798047], [-71.2751676, 41.4797804], [-71.2750359, 41.4798309], [-71.2750586, 41.4798643], [-71.2749974, 41.4798877], [-71.2749906, 41.4798777], [-71.2749076, 41.4799095], [-71.2748789, 41.4798675], [-71.2748202, 41.47989]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder, P)
PTS=footprint_from_wkb("0103000000010000001d000000eed176a796d151c0b6d617096dbd4440832ff1ec97d151c0c0bae0c270bd4440f9765c9e98d151c0917efb3a70bd444047e3f50599d151c00767a66a71bd4440a042644799d151c02580513871bd44401cd13deb9ad151c0769a160676bd4440163f7c4f9bd151c0f9c0e9b875bd44407575c7629bd151c082a4f4f175bd444057ccadb59cd151c047a6e8ed74bd44409ec3c6069cd151c00d665ded72bd4440a424da449cd151c0e9bd8cbd72bd444010de68119bd151c014bf73396fbd444080d591239dd151c01bca9aa26dbd4440c7e0174d9dd151c0d48d661b6ebd4440bbb9f8db9ed151c033260eea6cbd444002243f879ed151c01ca2c0f16bbd444019ea0b7ca0d151c0d5e18d716abd4440aec387c89fd151c04ea8966368bd4440a92391c79dd151c0f9a303ed69bd44408c97b89f9dd151c094de927769bd44404578c59d9cd151c0ca7b8b3d6abd4440ceba90589cd151c083a1b37169bd444076ee2c309ad151c01d8e53196bbd4440f2de628f9ad151c04c8281316cbd44400bdfb18e99d151c057a0ccf56cbd4440466d2c7299d151c034cae9a16cbd444000db0b1698d151c015c5abac6dbd44401277ab9d97d151c0e674594c6cbd4440eed176a796d151c0b6d617096dbd4440",-71.27510965,41.47993420)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,0.9])  # ~0.9m panels, openings proud, diagonals suppressed

def _L(seg): return ((seg[1][0]-seg[0][0])**2+(seg[1][1]-seg[0][1])**2)**0.5 or 1
def bars(s,seg,t,w,h0,h1,nv=2,nh=3,mat="trim"):
    a,b=s.T(*seg[0]),s.T(*seg[1]); L=_L(seg)
    for i in range(nv):
        tt=t+((i+1)/(nv+1)-0.5)*w/L
        s.B.poly(a,b,tt,0.055,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,0.10)
    for i in range(nh):
        hh=h0+(h1-h0)*(i+1)/(nh+1)
        s.B.poly(a,b,t,w,[(-.5,hh-.03),(.5,hh-.03),(.5,hh+.03),(-.5,hh+.03)],mat,0.10)
def panel_seg(s,seg,t,w,h0,h1,mat,off=0.06):
    s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,off)
def tri_seg(s,seg,t,w,h0,h1,mat,off=0.07):
    s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,[(-.5,h0),(.5,h0),(0,h1)],mat,off)
def diag(s,seg,t,w,h0,h1,mat="trim"):
    a,b=s.T(*seg[0]),s.T(*seg[1])
    s.B.poly(a,b,t,w,[(-.5,h0),(-.38,h0),(.5,h1),(.38,h1)],mat,0.07)
    s.B.poly(a,b,t,w,[(-.5,h1),(-.38,h1),(.5,h0),(.38,h0)],mat,0.07)
def shut(s,seg,t,w,h0,h1,mat="shutter"):
    L=_L(seg)
    for sg in (-1,1):
        panel_seg(s,seg,t+sg*(w/2+0.24)/L,0.42,h0,h1,mat,0.055)
def louvre(s,seg,t,w,h0,h1,mat="trim"):
    n=max(3,int((h1-h0)/0.22))
    for i in range(n):
        hh=h0+(h1-h0)*(i+0.5)/n
        panel_seg(s,seg,t,w,hh-0.045,hh+0.045,mat,0.10)
def arcwin(s,cu,cv,r,deg,h0,h1,w=0.95):
    d=math.radians(deg); out=(math.sin(d),-math.cos(d)); tan=(math.cos(d),math.sin(d))
    px,py=cu+r*out[0],cv+r*out[1]
    seg=((px-tan[0]*w/2,py-tan[1]*w/2),(px+tan[0]*w/2,py+tan[1]*w/2))
    s.win(seg,0.5,w,h0,h1)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.2)
    # stage-1 massing

    # u east along E-W leg, v north; L: EW leg v=-16..-5, NS leg u=4..17 v=-5..20
    s.walls(-24,18,-16,-5,0,3.6); s.roof_gable(-24,18,-16,-5,3.6,7.2,axis="u")
    s.walls(4,17,-5,20,0,3.6); s.roof_gable(4,17,-5,20,3.6,7.4,axis="v")
    s.walls(-4,2,-5,-1.5,0,3.6); s.roof_gable(-4,2,-5,-1.5,3.6,6.2,axis="v")  # entrance cross-gable bay north
    s.walls(17,19.6,-1,5,0,3.6); s.roof_gable(17,19.6,-1,5,3.6,6.0,axis="u")  # Long Room cross-gable bay protruding east (stage-7: was inside NS leg, invisible)
    s.walls(-14,-7,-19,-16,0,3.2); s.roof_shed_v(-14,-7,-19.2,-15.8,3.0,3.9)  # south enclosed porch, cedar walls
    s.walls(10,18,-19,-16,0,3.2); s.roof_shed_v(10,18,-19.2,-15.8,3.0,3.9)
    s.walls(-2,4,-19.6,-16,0,3.3); s.roof_gable(-2,4,-19.6,-16,3.3,5.6,axis="v")  # Members Room cross-gabled bay, projecting bay window south
    # stage-2 identity/openings
    s.box(-4,2,-1.62,-1.38,0,3.6,mat="wall"); s.box(19.48,19.72,-1,5,0,3.6,mat="wall"); s.box(-24,18,-5.12,-4.88,0,3.6,mat="wall")  # north facade slabs (proud glazing)
    # stage-9: entrance door/fanlight/sidelights as proud boxes below
    # (segment panels here flip outward and bury/cover the glazing)
    s.box(-4.35,2.35,-0.5,1.1,2.32,2.50,mat="cedar-roof")  # stage-10: flat canopy, clear below fanlight
    s.box(-4.35,2.35,1.02,1.16,2.28,2.54,mat="trim")  # canopy fascia
    for du in (-3.75,1.75):  # stone piers moved out, clear of both sidelights
        s.box(du-0.36,du+0.36,-0.3,0.75,0,2.32,mat="stone")
        s.box(du-0.46,du+0.46,-0.4,0.85,2.16,2.32,mat="stone")  # pier cap
    for du in (-2.25,-1.35,-0.45,0.45,1.35,2.25):
        s.win(((19.6,-1),(19.6,5)),(2+du+1)/6,0.82,0.8,3.15)  # six-part multi-light window, east bay face
        panel_seg(s,((19.6,-1),(19.6,5)),(2+du+1)/6,0.68,0.9,3.05,"accent",0.06)  # proud glazing over trim
    for u in (-21,-17.5,-13,-9,3.5,15.5):
        s.win(((-24,-4.37),(18,-4.37)),(u+24)/42,1.55,0.95,3.1)  # north multi-light windows, enlarged, proud of slab
        bars(s,((-24,-3.85),(18,-3.85)),(u+24)/42,1.55,0.95,3.1,nv=3,nh=3)
        panel_seg(s,((-24,-4.05),(18,-4.05)),(u+24)/42,1.35,1.05,3.0,"accent",0.06)  # proud glazing over trim
    for u in (-21.5,-18,-5.5,6.5,19-14.5):
        s.win(((18,-16),(-24,-16)),(18-u)/42,2.0,0.65,3.1)  # south large single-light porch windows
    for u in (-12.3,-8.7,12,16): s.win(((-14,-19),(-7,-19)) if u<0 else ((10,-19),(18,-19)),0.26 if u in (-12.3,12) else 0.74,2.3,0.55,3.05)
    for u in (-0.6,1.0,2.6): s.win(((-2,-19.6),(4,-19.6)),(u+2)/6,1.35,0.6,3.0)  # Members Room bay window
    for v in (0,6,12,17):
        s.win(((17,-5),(17,20)),(v+5)/25,1.05,1.15,2.9); s.win(((3.68,20),(3.68,-5)),(20-v)/25,1.05,1.15,2.9)
    s.win(((4,20),(17,20)),0.5,1.15,0.25,2.6,"door")
    # stage-3 materials/refinement
    s.band(-24,18,-16,-5,0,0.65,mat="stone",off=0.05)  # stone foundation/piers tone
    s.band(4,17,-5,20,0,0.65,mat="stone",off=0.05)
    for u,v in [(-18,-10.5),(-4,-10.5),(10.5,2),(10.5,14),(15,-10.5)]:
        s.chimney(u,v,6.2,8.9,w=1.25,mat="stone")  # large stone chimneys
    # stage-7: legible entrance fanlight/sidelights + six-part Long Room window,
    # pale trim surrounds proud of weathered cedar boards, dark cedar-shingle roof
    # (stage-7 entrance panels removed stage-9: outward flip covered glazing)
    panel_seg(s,((19.6,-1),(19.6,5)),0.5,5.9,0.62,3.32,"trim",0.045)  # Long Room surround, east face
    for du in (-2.25,-1.35,-0.45,0.45,1.35,2.25):
        panel_seg(s,((19.6,-1),(19.6,5)),(2+du+1)/6,0.74,0.82,3.12,"accent",0.075)
        bars(s,((19.6,-1),(19.6,5)),(2+du+1)/6,0.74,0.82,3.12,nv=1,nh=3)
    panel_seg(s,((19.6,-1),(19.6,5)),0.5,6.0,3.32,3.5,"trim",0.08)  # Long Room head trim
    panel_seg(s,((19.6,-1),(19.6,5)),0.5,6.0,0.45,0.62,"trim",0.08)  # sill
    for u in (-21,-17.5,-13,-9,3.5,15.5):  # north window trim heads
        panel_seg(s,((-24,-4.37),(18,-4.37)),(u+24)/42,1.75,3.1,3.28,"trim",0.08)
    # stage-9: entrance fanlight/sidelights + porch glazing at documented
    # scale, subdivided lights, pale trim surrounds proud of cedar boards
    # explicit proud boxes on north face (v=-1.5): segment panels flip
    # outward toward footprint centroid here and bury the glazing
    # stage-10: documented entrance form (Photo 1) -- semicircular arched
    # fanlight in the cross-gable, wholly above/clear of the flat canopy;
    # symmetric sidelights clear of the (moved-out) stone piers; solid
    # panelled wood double door under the canopy. Explicit proud geometry.
    def quad_uvh(mat,pts):
        s.B.g.quad(mat,*[P(s.T(u,v),h) for u,v,h in pts],u=1,v=1)
    def tri_uvh(mat,pts):
        s.B.g.triangle(mat,*[P(s.T(u,v),h) for u,v,h in pts])
    def arch_prism(cu,vb,vf,r,hs,mat,seg=16):  # semicircular fanlight, extruded
        pts=[(cu-r*math.cos(math.pi*i/seg),hs+r*math.sin(math.pi*i/seg))
             for i in range(seg+1)]
        for i in range(seg):
            (u0,h0),(u1,h1)=pts[i],pts[i+1]
            tri_uvh(mat,[(cu,vf,hs),(u0,vf,h0),(u1,vf,h1)])
            tri_uvh(mat,[(cu,vb,hs),(u1,vb,h1),(u0,vb,h0)])
            quad_uvh(mat,[(u0,vb,h0),(u1,vb,h1),(u1,vf,h1),(u0,vf,h0)])
        quad_uvh(mat,[(cu-r,vb,hs),(cu+r,vb,hs),(cu+r,vf,hs),(cu-r,vf,hs)])
    arch_prism(-1.0,-1.58,-1.34,1.54,2.62,"trim")    # arched trim surround
    arch_prism(-1.0,-1.36,-1.20,1.38,2.62,"accent")  # arched fanlight glazing
    for adeg in (25,50,75,90,105,130,155):  # radial fan bars
        a=math.radians(adeg); du,dh=math.cos(a),math.sin(a)
        pu,ph=-dh*0.04,du*0.04
        quad_uvh("trim",[(-1+pu,-1.14,2.62+ph),(-1-pu,-1.14,2.62-ph),
                         (-1+1.38*du-pu,-1.14,2.62+1.38*dh-ph),
                         (-1+1.38*du+pu,-1.14,2.62+1.38*dh+ph)])
    s.box(-2.62,0.62,-1.30,-1.12,2.52,2.66,mat="trim")  # springing bar, above canopy
    for uu in (-2.55,0.55):  # symmetric sidelights, clear of stone piers, under canopy
        s.box(uu-0.53,uu+0.53,-1.70,-1.36,0.36,2.30,mat="trim")
        s.box(uu-0.43,uu+0.43,-1.42,-1.24,0.46,2.20,mat="accent")
        s.box(uu-0.035,uu+0.035,-1.30,-1.18,0.46,2.20,mat="trim")
        for hh in (0.92,1.36,1.80):
            s.box(uu-0.43,uu+0.43,-1.30,-1.18,hh-0.03,hh+0.03,mat="trim")
    s.box(-2.02,0.02,-1.70,-1.36,0.08,2.32,mat="trim")  # door surround
    s.box(-1.86,-0.14,-1.44,-1.24,0.16,2.24,mat="door-wood")  # panelled wood door
    s.box(-1.045,-0.955,-1.30,-1.18,0.16,2.24,mat="trim")  # centre stile
    for lc in (-1.43,-0.57):  # raised panels: pale moulding frame + wood field
        for h0,h1 in ((0.34,1.02),(1.22,2.06)):
            s.box(lc-0.30,lc+0.30,-1.30,-1.18,h0,h1,mat="trim")
            s.box(lc-0.22,lc+0.22,-1.24,-1.12,h0+0.08,h1-0.08,mat="cedar-light")
    for uu in (-1.12,-0.88):  # door handles
        s.box(uu-0.035,uu+0.035,-1.24,-1.10,1.00,1.14,mat="trim")
    def porch_light(cu,vface,w,h0=0.45,h1=3.05):  # south porch light, proud boxes
        s.box(cu-w/2-0.09,cu+w/2+0.09,vface-0.16,vface+0.02,h0-0.09,h1+0.09,mat="trim")
        s.box(cu-w/2,cu+w/2,vface-0.24,vface-0.12,h0,h1,mat="accent")
        s.box(cu-0.04,cu+0.04,vface-0.30,vface-0.20,h0,h1,mat="trim")
        for hh in ((h0+h1)/2,):
            s.box(cu-w/2,cu+w/2,vface-0.30,vface-0.20,hh-0.035,hh+0.035,mat="trim")
        s.box(cu-w/2-0.14,cu+w/2+0.14,vface-0.28,vface-0.04,h0-0.20,h0-0.08,mat="trim")  # sill
    for cu in (-12.55,-10.5,-8.45): porch_light(cu,-19,1.75)   # west enclosed porch
    for cu in (11.35,13.65,15.95): porch_light(cu,-19,1.95)    # east enclosed porch
    for cu in (-0.95,1.0,2.95): porch_light(cu,-19.6,1.60,0.40,3.12)  # Members Room bay
    for cu in (-20.5,-16.5,-5.8,6.8): porch_light(cu,-16,2.15,0.55,3.12)  # south wall large lights
    for vv in (-13.6,-10.5,-7.4):  # west glass-enclosed porch end
        s.box(-24.18,-24.0,vv-1.0,vv+1.0,0.36,3.14,mat="trim")
        s.box(-24.30,-24.14,vv-0.88,vv+0.88,0.48,3.02,mat="accent")
        s.box(-24.36,-24.26,vv-0.04,vv+0.04,0.48,3.02,mat="trim")
        s.box(-24.36,-24.26,vv-0.88,vv+0.88,1.68,1.76,mat="trim")
    for vv in (-3.2,0.2):  # east sliding glass doors to porch (NS leg east)
        s.box(16.98,17.16,vv-1.05,vv+1.05,0.36,3.14,mat="trim")
        s.box(17.12,17.28,vv-0.92,vv+0.92,0.48,3.02,mat="accent")
        s.box(17.24,17.34,vv-0.04,vv+0.04,0.48,3.02,mat="trim")
    for vv in (0,6,12,17):  # NS-leg west windows: proud glazing boxes
        s.box(3.78,3.99,vv-0.64,vv+0.64,1.03,3.02,mat="trim")
        s.box(3.64,3.80,vv-0.52,vv+0.52,1.15,2.90,mat="accent")
        s.box(3.58,3.68,vv-0.035,vv+0.035,1.15,2.90,mat="trim")
        s.box(3.58,3.68,vv-0.52,vv+0.52,1.98,2.06,mat="trim")
    for u in (-21,-17.5,-13,-9,3.5,15.5):  # north windows: pale surrounds + sills
        panel_seg(s,((-24,-4.37),(18,-4.37)),(u+24)/42,1.78,0.82,3.24,"trim",0.055)
        panel_seg(s,((-24,-4.37),(18,-4.37)),(u+24)/42,1.55,0.95,3.10,"accent",0.085)
        bars(s,((-24,-4.37),(18,-4.37)),(u+24)/42,1.55,0.95,3.10,nv=3,nh=3)
    # stage-10: cedar-shingle roof course relief + gable-end board relief
    def roof_courses_u(u0,u1,ve,he,vr,hr):
        sgn=1 if vr>ve else -1; dh=abs(hr-he)/abs(vr-ve)*0.11
        for i in range(1,8):
            f=i/8; vv=ve+(vr-ve)*f; hh=he+(hr-he)*f
            n=max(1,int((u1-u0)/1.8))
            for j in range(n):
                a=u0+(u1-u0)*j/n; b=u0+(u1-u0)*(j+1)/n
                quad_uvh("cedar-light",[(a,vv-sgn*0.11,hh-dh+0.03),
                    (b,vv-sgn*0.11,hh-dh+0.03),(b,vv+sgn*0.11,hh+dh+0.03),
                    (a,vv+sgn*0.11,hh+dh+0.03)])
    def roof_courses_v(v0,v1,ue,he,ur,hr):
        sgn=1 if ur>ue else -1; dh=abs(hr-he)/abs(ur-ue)*0.11
        for i in range(1,8):
            f=i/8; uu=ue+(ur-ue)*f; hh=he+(hr-he)*f
            n=max(1,int((v1-v0)/1.8))
            for j in range(n):
                a=v0+(v1-v0)*j/n; b=v0+(v1-v0)*(j+1)/n
                quad_uvh("cedar-light",[(uu-sgn*0.11,a,hh-dh+0.03),
                    (uu-sgn*0.11,b,hh-dh+0.03),(uu+sgn*0.11,b,hh+dh+0.03),
                    (uu+sgn*0.11,a,hh+dh+0.03)])
    roof_courses_u(-24.2,18.2,-16.3,3.6,-10.5,7.2)   # EW leg, south slope
    roof_courses_u(-24.2,18.2,-4.7,3.6,-10.5,7.2)    # EW leg, north slope
    roof_courses_v(-5.2,20.2,3.7,3.6,10.5,7.4)       # NS leg, west slope
    roof_courses_v(-5.2,20.2,17.3,3.6,10.5,7.4)      # NS leg, east slope
    roof_courses_v(-5.2,-1.3,-4.3,3.6,-1.0,6.2)      # entrance cross-gable
    roof_courses_v(-5.2,-1.3,2.3,3.6,-1.0,6.2)
    roof_courses_u(16.9,19.9,-1.3,3.6,2.0,6.0)       # Long Room bay
    roof_courses_u(16.9,19.9,5.3,3.6,2.0,6.0)
    roof_courses_v(-19.9,-15.8,-2.3,3.3,1.0,5.6)     # Members Room bay
    roof_courses_v(-19.9,-15.8,4.3,3.3,1.0,5.6)
    def gable_lines_u(uface,vc,half,eave,ridge,out,hmin=None):
        hh=hmin or eave+0.55
        lo,hi=sorted((uface-0.02,uface+out*0.12))
        while hh<ridge-0.35:
            w=half*(ridge-hh)/(ridge-eave)
            n=max(1,int(2*w/1.8))
            for j in range(n):
                a=vc-w+2*w*j/n; b=vc-w+2*w*(j+1)/n
                s.box(lo,hi,a,b,hh-0.035,hh+0.035,mat="cedar-roof")
            hh+=0.55
        f=uface+out*0.09  # bargeboard trim along both gable slopes
        for sgn in (-1,1):
            quad_uvh("trim",[(f,vc+sgn*half,eave-0.04),(f,vc,ridge+0.03),
                             (f,vc,ridge-0.24),(f,vc+sgn*half,eave-0.30)])
    def gable_lines_v(vface,uc,half,eave,ridge,out,hmin=None):
        hh=hmin or eave+0.55
        lo,hi=sorted((vface-0.02,vface+out*0.12))
        while hh<ridge-0.35:
            w=half*(ridge-hh)/(ridge-eave)
            n=max(1,int(2*w/1.8))
            for j in range(n):
                a=uc-w+2*w*j/n; b=uc-w+2*w*(j+1)/n
                s.box(a,b,lo,hi,hh-0.035,hh+0.035,mat="cedar-roof")
            hh+=0.55
        f=vface+out*0.09
        for sgn in (-1,1):
            quad_uvh("trim",[(uc+sgn*half,f,eave-0.04),(uc,f,ridge+0.03),
                             (uc,f,ridge-0.24),(uc+sgn*half,f,eave-0.30)])
    gable_lines_u(-24.0,-10.5,5.5,3.6,7.2,-1)        # west gable end
    gable_lines_v(20.0,10.5,6.5,3.6,7.4,1)           # NS-leg north gable
    gable_lines_v(-1.5,-1.0,3.0,3.6,6.2,1,hmin=4.40) # entrance gable, above fanlight
    gable_lines_u(19.6,2.0,3.0,3.6,6.0,1)            # Long Room east gable
    gable_lines_v(-19.6,1.0,3.0,3.3,5.6,-1)          # Members Room south gable
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'One storey eave 3.6m, main gable ridges 7.4m, stone chimneys above.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def write_candidate():
    geom=build().B.g
    extra={k:geom.materials.pop(k) for k in list(geom.materials)
           if k not in ("wall","roof","trim","accent")}
    r=write_model(SPEC,geom,HERE,"candidate",stage=10,texture_from_stage=5,
                  wall_color_from_stage=3)
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    cols={"wall":WALL,"roof":ROOF,"accent":ACCENT,"trim":TRIM}
    for m in d["materials"]:
        if m["name"] in cols:
            m["pbrMetallicRoughness"]["baseColorFactor"]=cols[m["name"]][:3]+[1]
    if extra:  # append explicit documented-material primitives
        buf=bytearray(base64.b64decode(d["buffers"][0]["uri"].split(",",1)[1]))
        def add_view(data,target=None):
            while len(buf)%4: buf.append(0)
            off=len(buf); buf.extend(data)
            v={"buffer":0,"byteOffset":off,"byteLength":len(data)}
            if target: v["target"]=target
            d["bufferViews"].append(v); return len(d["bufferViews"])-1
        for name,bucket in extra.items():
            pos,norm,uv,idx=(bucket["positions"],bucket["normals"],bucket["uvs"],bucket["indices"])
            pv=add_view(struct.pack(f"<{len(pos)}f",*pos),34962)
            nv=add_view(struct.pack(f"<{len(norm)}f",*norm),34962)
            tv=add_view(struct.pack(f"<{len(uv)}f",*uv),34962)
            iv=add_view(struct.pack(f"<{len(idx)}I",*idx),34963)
            xs,ys,zs=pos[0::3],pos[1::3],pos[2::3]; base=len(d["accessors"])
            d["accessors"].extend([
                {"bufferView":pv,"componentType":5126,"count":len(xs),"type":"VEC3",
                 "min":[min(xs),min(ys),min(zs)],"max":[max(xs),max(ys),max(zs)]},
                {"bufferView":nv,"componentType":5126,"count":len(xs),"type":"VEC3"},
                {"bufferView":tv,"componentType":5126,"count":len(xs),"type":"VEC2"},
                {"bufferView":iv,"componentType":5125,"count":len(idx),"type":"SCALAR"}])
            d["materials"].append({"name":name,"doubleSided":True,
                "pbrMetallicRoughness":{"baseColorFactor":EXTRA[name][:3]+[1],
                "roughnessFactor":0.9,"metallicFactor":0}})
            d["meshes"][0]["primitives"].append({
                "attributes":{"POSITION":base,"NORMAL":base+1,"TEXCOORD_0":base+2},
                "indices":base+3,"material":len(d["materials"])-1})
        d["buffers"][0]={"byteLength":len(buf),
            "uri":"data:application/octet-stream;base64,"+base64.b64encode(bytes(buf)).decode()}
    p.write_text(json.dumps(d,separators=(",",":")))
    return r
def main():
    print(REF,write_candidate())
if __name__=="__main__":
    main()
