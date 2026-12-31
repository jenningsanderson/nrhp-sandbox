#!/usr/bin/env python3
"""Emmanuel Church (96000574), Newport, Newport County, RI.
Evidence: Nomination: 'monumental, high-shouldered granite church with thrusting corner tower and attached stucco-and-half-timber parish house... oriented east-west parallel to Dearborn Street; high-ceiling flat-roof nave with tall clerestory, low shed/flat aisles; south aisle extends south for easternmost three bays to embrace corner tower, within is chapel; four-stage battlemented tower at southeast corner; battered buttresses frame bays, clasping buttresses tower; banked lancet stained glass in Tudor-arch openings; large complex stained glass east/west; seam-face random-course ashlar Weymouth granite warm ochre, limestone trim'. Photo 1 SE corner: battlemented granite tower with paired louvered lancets, chapel lancets left.
Match: Chosen named 'Emmanuel Church' ef892064 v1 score 41.7 name-sim 1.00, dist 23.3m, area 737.9m2, 40.0x25.9m complex incl. west parish house; nearer small unnamed fragments (61.9/51.5m2) rejected. Church (east portion) only modelled inset in footprint, parish house excluded, one-of-several. Margin over fragment 3.3 but name+size convergence decisive.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate); stage-5 fix (judge 3.2 HELD): nave raised/lengthened reading with tall clerestory over low aisles, stepped battered/clasping buttresses + chapel bay rhythm, tracery subdivision east/west windows, panel diagonals reduced."""
import base64, json, math, struct, sys
from pathlib import Path
REF="96000574"; NAME="Emmanuel Church"; GERS="ef892064-b5f1-4e67-9112-cd4ad1ef1e10"
ANG=0; EAVE=14.5; TOTAL=24.0
WALL=[0.58, 0.5, 0.4]; ROOF=[0.3, 0.32, 0.36]; ACCENT=[0.2, 0.26, 0.38]; TRIM=[0.82, 0.78, 0.7]; TEXTURE="ashlar"
EXTRA={"stone":[0.52,0.47,0.40],"limestone":[0.84,0.80,0.72],"slate-a":[0.36,0.39,0.44],"slate-b":[0.24,0.27,0.32]}
ANCHOR=(-71.31237017, 41.47956193)
FOOTPRINTS=[
 {'gersId': 'ef892064-b5f1-4e67-9112-cd4ad1ef1e10', 'version': 1, 'outline': [[-71.3123886, 41.4796763], [-71.3125601, 41.4796762], [-71.3126305, 41.4796762], [-71.3126305, 41.4796331], [-71.3125865, 41.4796331], [-71.3125865, 41.4795388], [-71.3124449, 41.4795388], [-71.3124448, 41.4795062], [-71.3123529, 41.4795062], [-71.3123529, 41.4794636], [-71.3123391, 41.4794636], [-71.3123391, 41.4794539], [-71.3121688, 41.4794539], [-71.3121688, 41.4794879], [-71.3121541, 41.4794879], [-71.3121541, 41.4795521], [-71.3121712, 41.4795521], [-71.3121713, 41.4796884], [-71.3123886, 41.4796883], [-71.3123886, 41.4796763]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder, P)
PTS=footprint_from_wkb("010300000001000000140000002b29c12cfed351c04995720866bd444035e213fc00d451c0b4d59b0766bd4440db4e5b2302d451c0b4d59b0766bd4440db4e5b2302d451c0204a0f9e64bd4440f3aace6a01d451c0204a0f9e64bd4440f3aace6a01d451c0e094038761bd444054d3e418ffd351c0e094038761bd444089737918ffd351c0589d8b7560bd4440e3930497fdd351c0589d8b7560bd4440e3930497fdd351c0accf30105fbd4440c6f0225dfdd351c0accf30105fbd4440c6f0225dfdd351c04738d2be5ebd444038b5d892fad351c04738d2be5ebd444038b5d892fad351c0f3a908dc5fbd4440fdb33055fad351c0f3a908dc5fbd4440fdb33055fad351c0331d95f661bd444032b0e99cfad351c0331d95f661bd4440fd0f559dfad351c0a222f36d66bd44402b29c12cfed351c00d631c6d66bd44402b29c12cfed351c04995720866bd4440",-71.31237017,41.47956193)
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

    # east +u, south v=-12; church u=-2..18, parish house west excluded
    s.walls(-2,17,-2,13,0,14.5); s.roof_gable(-2,17,-2,13,14.5,16.1,axis="u",over=0.35)  # stage-9: shallow pitched slate nave roof (documented flat/obtuse) over clerestory
    s.walls(-2,12,-6,-2,0,7.5); s.roof_shed_v(-2,12,-6.25,-2.0,6.95,7.55,mat="slate-a")  # south aisle, shallow pale shed (stage-10: no dark ledge at clerestory base)
    s.walls(-2,17,13,14,0,7.0); s.box(-2.2,17.2,12.8,14.2,7.0,7.25,mat="slate-a")  # north aisle, pale shallow roof
    s.walls(2,12,-11,-6,0,8.5); s.roof_shed_v(2,12,-11.15,-6.0,8.35,8.85,mat="slate-a")  # chapel SE, shallow pitched slate shed
    s.walls(12,18.2,-11.9,-1,0,22.5); s.box(11.7,18.5,-12.2,-0.7,22.5,23.1,mat="wall")  # four-stage tower
    # stage-2 identity/openings
    for u in (0,3.5,7,10.5,14):
        s.win(((-2,-2),(17,-2)),(u+2)/19,1.7,8.6,13.7,"gothic")  # tall clerestory south over aisle
        s.win(((17,13),(-2,13)),(17-u)/19,1.7,8.6,13.7,"gothic")
        bars(s,((-2,-2),(17,-2)),(u+2)/19,1.5,8.8,13.2,nv=2,nh=3,mat="limestone")
    for u in (0.5,4,7.5,11):
        s.win(((-2,-6),(12,-6)),(u+2)/14,1.5,2.2,6.6,"gothic")
    for u in (4.5,7,9.5): s.win(((2,-11),(12,-11)),(u-2)/10,1.6,2.0,7.4,"gothic")  # chapel south lancets
    s.win(((17,-2),(17,13)),0.5,4.4,2.8,12.6,"gothic")  # great east window, tracery stage-10
    s.win(((-2,13),(-2,-2)),0.5,3.8,2.8,11.8,"gothic")  # west window, tracery stage-10
    for du in (-1.4,1.4):
        s.win(((12,-11.9),(18.2,-11.9)),(15.1+du-12)/6.2,1.25,16.8,21.2,"gothic")  # belfry louvers south
        s.win(((18.2,-11.9),(18.2,-1)),(-6.45+du+11.9)/10.9,1.25,16.8,21.2,"gothic")
    s.win(((12,-11.9),(18.2,-11.9)),0.5,1.0,9.5,13.5,"gothic"); s.win(((12,-11.9),(18.2,-11.9)),0.5,0.8,4.0,7.0,"gothic")
    s.win(((-2,-6),(12,-6)),0.08,1.25,0.3,3.4,"gothic")  # south entrance lancet
    # stage-3 materials/refinement
    s.band(-2,17,-2,13,0,1.0,mat="stone",off=0.05)
    s.band(-2,17,-2,13,14.05,14.5,mat="limestone",off=0.05)  # clerestory cornice
    for u in (-1.2,2.6,6.4,10.2,14.0):  # clerestory buttress piers between bays
        s.box(u-0.34,u+0.34,-2.45,-1.65,7.5,14.5,mat="wall"); s.box(u-0.34,u+0.34,12.65,13.45,7.5,14.5,mat="wall")
    s.band(12,18.2,-11.9,-1,22.5,23.05,mat="wall",off=0.22)  # stage-9: parapet base, merlons above
    pass  # stage-9 merlons below (all four faces)
    for u in (-1,2.5,6,9.5,13):  # stage-10: projecting stepped battered buttresses, south aisle
        s.box(u-0.62,u+0.62,-7.45,-5.75,0,3.2,mat="wall"); s.box(u-0.52,u+0.52,-7.15,-5.8,3.2,5.6,mat="wall"); s.box(u-0.42,u+0.42,-6.85,-5.85,5.6,7.9,mat="wall")
    for u in (3.2,5.75,8.25,10.8):  # chapel bay buttresses, projecting
        s.box(u-0.50,u+0.50,-12.35,-10.8,0,3.4,mat="wall"); s.box(u-0.42,u+0.42,-12.05,-10.85,3.4,6.2,mat="wall"); s.box(u-0.34,u+0.34,-11.8,-10.9,6.2,8.8,mat="wall")
    s.band(2,12,-11,-6,7.9,8.25,mat="limestone",off=0.05)  # chapel string course
    for u,v in [(12,-11.9),(18.2,-11.9),(18.2,-1),(12,-1)]:  # projecting stepped clasping buttresses, all tower corners
        s.box(u-0.88,u+0.88,v-0.88,v+0.88,0,8.0,mat="wall"); s.box(u-0.74,u+0.74,v-0.74,v+0.74,8.0,16.0,mat="wall"); s.box(u-0.60,u+0.60,v-0.60,v+0.60,16.0,22.5,mat="wall")
    for h in (5.6,11.2,16.8): s.band(12,18.2,-11.9,-1,h,h+0.32,mat="wall",off=0.16)  # stage-9: granite stage ledges (no pale crosses)
    # stage-7: aisle/tower fenestration, buttress caps, complex tracery
    for u in (0.5,4,7.5,11,14.5):  # north aisle banked lancets + tracery bars
        s.win(((17,14),(-2,14)),(17-u)/19,1.5,2.2,6.4,"gothic")
        bars(s,((17,14),(-2,14)),(17-u)/19,1.3,2.4,6.0,nv=1,nh=3,mat="limestone")
    for u in (0.5,4,7.5,11): bars(s,((-2,-6),(12,-6)),(u+2)/14,1.3,2.4,6.2,nv=1,nh=3,mat="limestone")
    for u in (4.5,7,9.5): bars(s,((2,-11),(12,-11)),(u-2)/10,1.4,2.2,7.0,nv=1,nh=3,mat="limestone")
    s.win(((12,-11),(12,-6)),0.5,1.4,2.0,7.0,"gothic")  # chapel east lancet
    s.band(-2,12,-6,-2,6.9,7.2,mat="limestone",off=0.05)  # aisle string courses
    s.band(-2,17,13,14,6.4,6.7,mat="limestone",off=0.05)
    s.band(-2,17,-2,13,0,1.0,mat="stone",off=0.06)
    for u in (-1,2.5,6,9.5,13):  # caps on projecting buttress width only
        for hh,dd,vf in ((3.2,0.64,-7.52),(5.6,0.54,-7.22),(7.9,0.44,-6.92)):
            s.box(u-dd,u+dd,vf,vf+0.72,hh,hh+0.18,mat="limestone")
    for u in (3.2,5.75,8.25,10.8):
        for hh,dd,vf in ((3.4,0.52,-12.42),(6.2,0.44,-12.12),(8.8,0.36,-11.87)):
            s.box(u-dd,u+dd,vf,vf+0.72,hh,hh+0.18,mat="limestone")
    for h0,h1 in ((4.0,7.0),(9.5,13.5)):  # tower east/west lancets per stage
        s.win(((18.2,-11.9),(18.2,-1)),0.5,1.1,h0,h1,"gothic")
        s.win(((12,-1),(12,-11.9)),0.5,1.1,h0,h1,"gothic")
        bars(s,((18.2,-11.9),(18.2,-1)),0.5,0.95,h0+0.2,h1-0.4,nv=1,nh=3,mat="limestone")
    for du in (-1.4,1.4):  # belfry louvres over paired lancets
        louvre(s,((12,-11.9),(18.2,-11.9)),(15.1+du-12)/6.2,1.05,17.2,20.8,mat="limestone")
        louvre(s,((18.2,-11.9),(18.2,-1)),(-6.45+du+11.9)/10.9,1.05,17.2,20.8,mat="limestone")
    pass  # stage-10: grid-and-disc great-window bars removed; tracery below
    for u in (0,3.5,7,10.5,14): diag(s,((-2,-2),(17,-2)),(u+2)/19,1.5,11.4,13.4,mat="limestone")
    # stage-9: battlemented tower silhouette, stepped buttress weatherings
    # (caps only on buttress width, never crossing windows), shallow pitched
    # slate nave roof (documented flat/obtuse Perpendicular roof, slate),
    # tower stages legible with segmented limestone string courses
    for i in range(6):  # merlons, south + north tower faces, with coping
        u=12.55+i*1.02
        for vv in (-12.18,-1.32):
            s.box(u-0.34,u+0.34,vv,vv+0.50,23.0,23.95,mat="wall")
            s.box(u-0.40,u+0.40,vv-0.05,vv+0.55,23.95,24.10,mat="limestone")
    for i in range(9):  # merlons, east + west tower faces
        v=-11.35+i*1.14
        for uu in (11.85,18.05):
            s.box(uu,uu+0.50,v-0.34,v+0.34,23.0,23.95,mat="wall")
            s.box(uu-0.05,uu+0.55,v-0.40,v+0.40,23.95,24.10,mat="limestone")
    for u,v in ((12,-11.9),(18.2,-11.9),(18.2,-1),(12,-1)):  # corner piers/pinnacles
        s.box(u-0.52,u+0.52,v-0.52,v+0.52,22.5,24.28,mat="wall")
        s.box(u-0.60,u+0.60,v-0.60,v+0.60,24.28,24.45,mat="limestone")
    s.band(12,18.2,-11.9,-1,22.18,22.52,mat="limestone",off=0.20)  # parapet cornice
    for h in (5.6,11.2,16.8):  # segmented string courses, clear of centre windows
        s.box(11.82,14.25,-12.16,-11.82,h,h+0.30,mat="limestone")
        s.box(15.95,18.38,-12.16,-11.82,h,h+0.30,mat="limestone")
        s.box(18.02,18.36,-11.72,-8.15,h,h+0.30,mat="limestone")
        s.box(18.02,18.36,-4.75,-1.18,h,h+0.30,mat="limestone")
    for du in (-1.4,1.4):  # belfry limestone surrounds + sills, south/east
        s.box(15.1+du-0.82,15.1+du+0.82,-12.14,-11.86,16.55,21.45,mat="limestone")
        s.box(15.1+du-0.68,15.1+du+0.68,-12.26,-12.08,16.80,21.20,mat="accent")
        louvre(s,((12,-12.3),(18.2,-12.3)),(15.1+du-12)/6.2,1.05,17.2,20.8,mat="limestone")
        s.box(18.0,18.30,-6.45+du-0.82,-6.45+du+0.82,16.55,21.45,mat="limestone")
        s.box(18.24,18.42,-6.45+du-0.68,-6.45+du+0.68,16.80,21.20,mat="accent")
    s.box(12.9,17.3,-12.24,-11.94,16.30,16.58,mat="limestone")  # belfry sill band
    def weathering(u,vface,hh,w):  # stepped sloped cap on buttress width only
        s.box(u-w,u+w,vface-0.34,vface+0.30,hh,hh+0.20,mat="limestone")
        s.box(u-w*0.78,u+w*0.78,vface-0.20,vface+0.30,hh+0.20,hh+0.38,mat="limestone")
        s.box(u-w*0.55,u+w*0.55,vface-0.06,vface+0.30,hh+0.38,hh+0.54,mat="wall")
    for u in (-1,2.5,6,9.5,13):  # south aisle buttresses: stepped weatherings
        for hh,w,vf in ((3.2,0.62,-7.05),(5.6,0.52,-6.80),(7.9,0.42,-6.55)): weathering(u,vf,hh,w)
        s.box(u-0.70,u+0.70,-7.65,-5.70,0,1.1,mat="wall")  # battered plinth
    for u in (3.2,5.75,8.25,10.8):  # chapel buttresses
        for hh,w,vf in ((3.4,0.50,-11.95),(6.2,0.42,-11.70),(8.8,0.34,-11.45)): weathering(u,vf,hh,w)
        s.box(u-0.58,u+0.58,-12.55,-10.75,0,1.1,mat="wall")
    for u,v in ((12,-11.9),(18.2,-11.9),(18.2,-1),(12,-1)):  # clasping buttress setbacks
        for hh,w in ((5.6,0.80),(11.2,0.68),(16.8,0.56)):
            s.box(u-w-0.10,u+w+0.10,v-w-0.10,v+w+0.10,hh,hh+0.24,mat="limestone")
            s.box(u-w*0.8,u+w*0.8,v-w*0.8,v+w*0.8,hh+0.24,hh+0.48,mat="wall")
    # slate course-line relief boxes on shallow pitched nave roof slopes
    for sgn,vc in ((-1,-2),(1,13)):
        for i in range(1,6):
            f=i/6; vv=vc-sgn*(7.5*f+0.35*(1-f)); hh=14.5+1.6*f
            s.box(-2.38,17.38,vv-0.09,vv+0.09,hh-0.03,hh+0.10,mat="slate-b")
            s.box(-2.38,17.38,vv+sgn*0.62-0.06,vv+sgn*0.62+0.06,hh-0.17,hh-0.07,mat="slate-a")
    s.box(-2.4,17.4,5.28,5.72,16.02,16.24,mat="slate-b")  # ridge cap
    s.band(-2,17,-2,13,14.18,14.56,mat="limestone",off=0.22)  # eaves cornice/parapet
    for u in (0,3.5,7,10.5,14):  # clerestory bars proud (were solid panes)
        bars(s,((-2,-2.35),(17,-2.35)),(u+2)/19,1.5,8.8,13.2,nv=2,nh=3,mat="limestone")
        for du in (-0.38,0.38):  # north clerestory, explicit proud boxes
            s.box(u+du-0.04,u+du+0.04,13.20,13.36,8.8,13.2,mat="limestone")
        for hh in (9.9,11.0,12.1):
            s.box(u-0.75,u+0.75,13.20,13.36,hh-0.04,hh+0.04,mat="limestone")
    # stage-10: paired belfry louvres on the two blank tower faces (north
    # v=-1 and west u=12; south/east already paired, so all four faces now
    # carry them as in Photo 1), lower tower lancets on those faces,
    # projecting north-aisle buttresses, great-window tracery, and a pale
    # limestone clerestory sill string replacing the dark ledge read.
    def quad_uvh(mat,pts):
        s.B.g.quad(mat,*[P(s.T(u,v),h) for u,v,h in pts],u=1,v=1)
    def tri_uvh(mat,pts):
        s.B.g.triangle(mat,*[P(s.T(u,v),h) for u,v,h in pts])
    def lancet_ns(cu,vb,vf,w,h0,hs,ht,mat):  # pointed lancet prism, N/S face
        pts=[(cu-w/2,h0),(cu+w/2,h0),(cu+w/2,hs),(cu,ht),(cu-w/2,hs)]
        for i in range(1,4):
            tri_uvh(mat,[(pts[0][0],vf,pts[0][1]),(pts[i][0],vf,pts[i][1]),
                          (pts[i+1][0],vf,pts[i+1][1])])
            tri_uvh(mat,[(pts[0][0],vb,pts[0][1]),(pts[i+1][0],vb,pts[i+1][1]),
                          (pts[i][0],vb,pts[i][1])])
        for i in range(5):
            (u0,hh0),(u1,hh1)=pts[i],pts[(i+1)%5]
            quad_uvh(mat,[(u0,vb,hh0),(u1,vb,hh1),(u1,vf,hh1),(u0,vf,hh0)])
    def lancet_ew(cv,ub,uf,w,h0,hs,ht,mat):  # pointed lancet prism, E/W face
        pts=[(cv-w/2,h0),(cv+w/2,h0),(cv+w/2,hs),(cv,ht),(cv-w/2,hs)]
        for i in range(1,4):
            tri_uvh(mat,[(uf,pts[0][0],pts[0][1]),(uf,pts[i][0],pts[i][1]),
                          (uf,pts[i+1][0],pts[i+1][1])])
            tri_uvh(mat,[(ub,pts[0][0],pts[0][1]),(ub,pts[i+1][0],pts[i+1][1]),
                          (ub,pts[i][0],pts[i][1])])
        for i in range(5):
            (v0,hh0),(v1,hh1)=pts[i],pts[(i+1)%5]
            quad_uvh(mat,[(ub,v0,hh0),(ub,v1,hh1),(uf,v1,hh1),(uf,v0,hh0)])
    for cu in (13.7,16.5):  # belfry pair, north tower face
        lancet_ns(cu,-1.04,-0.80,1.64,16.55,20.55,21.50,"limestone")
        lancet_ns(cu,-0.88,-0.68,1.36,16.80,20.35,21.20,"accent")
        for i in range(8):
            hh=17.30+i*0.42
            s.box(cu-0.58,cu+0.58,-0.74,-0.62,hh-0.07,hh+0.07,mat="limestone")
    s.box(12.9,17.3,-0.94,-0.64,16.30,16.58,mat="limestone")  # belfry sill, north
    for cv in (-7.85,-5.05):  # belfry pair, west tower face
        lancet_ew(cv,12.04,11.80,1.64,16.55,20.55,21.50,"limestone")
        lancet_ew(cv,11.88,11.68,1.36,16.80,20.35,21.20,"accent")
        for i in range(8):
            hh=17.30+i*0.42
            s.box(11.62,11.74,cv-0.58,cv+0.58,hh-0.07,hh+0.07,mat="limestone")
    s.box(11.66,11.96,-8.95,-3.95,16.30,16.58,mat="limestone")  # belfry sill, west
    for cv in (-7.85,-5.05):  # explicit louvre slats, east face (paired spacing)
        for i in range(8):
            hh=17.30+i*0.42
            s.box(18.36,18.48,cv-0.58,cv+0.58,hh-0.07,hh+0.07,mat="limestone")
    for h0,hs,ht,w in ((4.0,6.4,7.1,1.25),(9.5,12.7,13.6,1.15)):  # lower lancets
        lancet_ns(15.1,-1.04,-0.82,w+0.28,h0-0.15,hs,ht+0.15,"limestone")
        lancet_ns(15.1,-0.90,-0.70,w,h0,hs,ht,"accent")
        lancet_ew(-6.45,12.04,11.82,w+0.28,h0-0.15,hs,ht+0.15,"limestone")
        lancet_ew(-6.45,11.90,11.70,w,h0,hs,ht,"accent")
    for h in (5.6,11.2,16.8):  # string courses, north + west tower faces
        s.box(11.82,14.25,-1.16,-0.84,h,h+0.30,mat="limestone")
        s.box(15.95,18.38,-1.16,-0.84,h,h+0.30,mat="limestone")
        s.box(11.84,12.16,-11.72,-8.15,h,h+0.30,mat="limestone")
        s.box(11.84,12.16,-4.75,-1.18,h,h+0.30,mat="limestone")
    for u in (-1.3,2.25,5.75,9.25,12.75):  # projecting stepped north-aisle buttresses
        s.box(u-0.55,u+0.55,13.75,15.25,0,3.2,mat="wall")
        s.box(u-0.46,u+0.46,13.80,15.00,3.2,5.6,mat="wall")
        s.box(u-0.38,u+0.38,13.85,14.75,5.6,7.3,mat="wall")
        s.box(u-0.63,u+0.63,13.70,15.45,0,1.1,mat="wall")  # battered plinth
        for hh,vf,w in ((3.2,15.32,0.57),(5.6,15.07,0.48),(7.3,14.82,0.40)):
            s.box(u-w,u+w,vf-0.62,vf,hh,hh+0.20,mat="limestone")  # weathering
            s.box(u-w*0.78,u+w*0.78,vf-0.48,vf-0.14,hh+0.20,hh+0.38,mat="limestone")
    # great-window tracery: three pointed lights under a traceried head
    # (central + side circles with spokes, arch diagonals), one transom --
    # replaces the stage-5/7 rectangular grid-and-disc bars (removed above)
    def diag_vh(face_u,v0,h0,v1,h1,w=0.075):
        dv,dh=v1-v0,h1-h0; L=math.hypot(dv,dh) or 1
        pv,ph=-dh/L*w,dv/L*w
        quad_uvh("limestone",[(face_u,v0+pv,h0+ph),(face_u,v0-pv,h0-ph),
                              (face_u,v1-pv,h1-ph),(face_u,v1+pv,h1+ph)])
    def tracery(face_u,vc,w,h0,hs,apex,ch,cr,sdv,sh,sr,top,seg):
        for dv in (-w/2,-w/6,w/6,w/2):  # jambs + main mullions (3 lights)
            s.box(face_u-0.07,face_u+0.07,vc+dv-0.10,vc+dv+0.10,h0,hs,mat="limestone")
        for lc in (vc-w/3,vc,vc+w/3):  # sub-mullion + pointed sub-arch per light
            s.box(face_u-0.06,face_u+0.06,lc-0.045,lc+0.045,h0,hs-0.9,mat="limestone")
            diag_vh(face_u,lc-w/6,hs-0.9,lc,apex)
            diag_vh(face_u,lc+w/6,hs-0.9,lc,apex)
        s.box(face_u-0.06,face_u+0.06,vc-w/2,vc+w/2,(h0+hs)/2-0.10,(h0+hs)/2+0.10,
              mat="limestone")  # single Perpendicular transom
        diag_vh(face_u,vc-w/2,hs-0.9,vc,top,0.09)  # main arch diagonals
        diag_vh(face_u,vc+w/2,hs-0.9,vc,top,0.09)
        diag_vh(face_u,vc-w/6,apex,vc,ch-cr)        # tracery spokes to centre circle
        diag_vh(face_u,vc+w/6,apex,vc,ch-cr)
        s.win(seg,(vc-seg[0][1])/(seg[1][1]-seg[0][1]),2*cr,ch-cr,ch+cr,"disc")
        for sgn in (-1,1):
            s.win(seg,(vc+sgn*sdv-seg[0][1])/(seg[1][1]-seg[0][1]),2*sr,sh-sr,sh+sr,"disc")
            diag_vh(face_u,vc+sgn*w/6,apex,vc+sgn*sdv,sh-sr,0.06)
    tracery(17.22,5.5,4.4,3.0,10.7,11.50,11.92,0.68,1.48,11.30,0.44,12.60,
            ((17,-2),(17,13)))   # great east window
    tracery(-2.22,5.5,3.8,3.0,10.0,10.75,11.12,0.58,1.28,10.58,0.38,11.80,
            ((-2,13),(-2,-2)))   # great west window
    for a,b in ((-2.2,2.2),(2.2,6.6),(6.6,11.0),(11.0,15.4)):  # clerestory sill strings
        s.box(a,b,-2.28,-1.96,8.34,8.56,mat="limestone")   # south, pale not dark ledge
        s.box(a,b,12.96,13.28,8.34,8.56,mat="limestone")   # north
    s.box(-2.3,12.3,-6.42,-6.08,6.92,7.16,mat="limestone")  # south aisle eaves coping
    for a,b in ((-2.2,1.4),(1.4,5.0),(5.0,8.6),(8.6,12.2)):  # aisle parapet masking roof edge
        s.box(a,b,-2.30,-1.98,7.48,7.84,mat="limestone")
        s.box(a,b,12.98,13.30,7.48,7.84,mat="limestone")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Clerestory nave eave 14.5m flat roof over low aisles; four-stage tower 24.0m battlements.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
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
