#!/usr/bin/env python3
"""Taylor County Courthouse (81000271). 1892-93 Victorian/Richardsonian Romanesque courthouse, three stories on raised stone basement, red brick trimmed with rock-faced stone, large round-arched entrance portal with stubby engaged columns in niches below slab architrave/foliated frieze, excellently sited at end of major commercial street. Photo (north and east elevations, 1977): cross-gabled/hipped roof, paired tall arched windows in gabled projections, chimneys, central square white clock cupola with segmented dome and finial. SAH/Wikipedia corroborate twin conical turrets flanking entrance arch and large arched window above.
Match: REASSIGNED: index top candidate 6ceec373-443c-4137-b801-885d0740e44d (73x40 m, 2105 m2, south commercial block) and second 82535e6e-7ffc-48bb-b75a-cb356bf119b4 (north commercial block) are both wrong-building merged blocks flanking the NRHP point in the street; neither is a 31x22 m courthouse. Places lookup for 405 Jefferson St gives 40.668331,-94.720303, ~175 m NW of the NRHP locator point; the OSM-sourced civic-subtype footprint af2d9efb-8e1b-419d-a757-30868f6b01f0 there is 31.5x21.7 m, matching the photographed courthouse massing. Coordinator must update index.yaml GERS/version/anchor to this reassignment. footprint_problem: none for the reassigned footprint. Anchor unverified (vertex-mean, never NRHP point).
u east, v north. Anchor = footprint ring vertex-mean, unverified.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'af2d9efb-8e1b-419d-a757-30868f6b01f0', 'version': 1, 'outline': [[-94.7199364, 40.6683429], [-94.7199408, 40.6685392], [-94.7203095, 40.6685344], [-94.7203051, 40.6683381], [-94.7199364, 40.6683429]]},
]
import math, sys
from pathlib import Path
REF = "81000271"; NAME = 'Taylor County Courthouse'
GERS = "af2d9efb-8e1b-419d-a757-30868f6b01f0"
ANG = 0; EAVE = 12.5; TOTAL = 24.0
WALL = [0.52, 0.26, 0.2, 1]; ROOF = [0.3, 0.29, 0.28, 1]
ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "brick"
ANCHOR = (-94.72012295, 40.66843865)
WKB = "01030000000100000005000000cc4c1f7013ae57c0c40199428c55444097c3938213ae57c0080c48b192554440e15f048d19ae57c0202004899255444017e98f7a19ae57c0dc15551a8c554440cc4c1f7013ae57c0c40199428c554440"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
PANEL=[True,1.2]
install_panelization(Builder,PANEL)
PTS = footprint_from_wkb(WKB, *ANCHOR)
_T0, _th = uv_transform(ANG)
def T(u, v): return _T0(u, v)
def _sculptor():
    s = UVSculptor(PTS, T, _th, gable_panel_step=1.2)
    s.B.c = s.T(0, 0)
    return s

def _strips(s,seg,t,w,h0,h1,mat,off,n=4):
    # regular rectangle as vertical strips: no bowtie/X fan overdraw in render
    a,b=s.T(*seg[0]),s.T(*seg[1])
    L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
    for i in range(n):
        tt=t+((i+0.5)/n-0.5)*w/L
        s.B.poly(a,b,tt,w/n,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,off)
def win(s,seg,t,w,h0,h1,kind="rect",mat="accent"):
    if kind=="arch":
        a,b=s.T(*seg[0]),s.T(*seg[1]); r=w/2; spring=h1-r*0.55
        o=[(-.5,h0-0.05),(.5,h0-0.05),(.5,spring)]+[(0.5*math.cos(math.pi*i/8),spring+(r+0.14)*math.sin(math.pi*i/8)) for i in range(1,8)]+[(-.5,spring)]
        s.B.poly(a,b,t,w+0.3,o,"trim",0.045)
        _strips(s,seg,t,w,h0,spring,mat,0.085)
        L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
        for i in range(5):
            x=((i+0.5)/5-0.5)*w; top=spring+math.sqrt(max(0.01,r*r-x*x))*0.82
            _strips(s,seg,t+x/L,w/5,spring,top,mat,0.085,n=1)
        _strips(s,seg,t,0.07,h0,h1-0.2,"trim",0.11,n=1)
        _strips(s,seg,t,w+0.24,h0-0.14,h0-0.02,"trim",0.11)
    elif kind=="door":
        _strips(s,seg,t,w+0.22,h0-0.04,h1+0.08,"trim",0.06)
        _strips(s,seg,t,w,h0,h1,"accent",0.085)
        _strips(s,seg,t,w*0.62,h1-0.85,h1-0.18,"trim",0.11)
        if w>1.3: _strips(s,seg,t,0.08,h0,h1,"trim",0.11,n=1)
    elif kind=="disc":  # square clock face, regular strips
        _strips(s,seg,t,w+0.24,h0-0.1,h1+0.1,"trim",0.06)
        _strips(s,seg,t,w,h0,h1,"accent",0.085)
        _strips(s,seg,t,0.09,(h0+h1)/2,h1-0.15,"trim",0.11,n=1)
        _strips(s,seg,t,w*0.55,(h0+h1)/2-0.045,(h0+h1)/2+0.045,"trim",0.11)
    else:
        _strips(s,seg,t,w+0.22,h0-0.07,h1+0.07,"trim",0.06)
        _strips(s,seg,t,w,h0,h1,mat,0.085)
        _strips(s,seg,t,w,(h0+h1)/2-0.04,(h0+h1)/2+0.04,"trim",0.11)
        _strips(s,seg,t,0.07,h0,h1,"trim",0.11,n=1)

def massing(s):
    s.walls(-15.4,15.4,-10.6,10.6,0,EAVE)
    s.roof_gable(-15.4,15.4,-10.6,10.6,EAVE,16.0,axis="u")   # cross-gable, ridge E-W
    s.roof_gable(-4.5,4.5,-10.6,10.6,EAVE,16.0,axis="v")     # cross-gable, ridge N-S
    s.walls(15.4,16.6,-4.5,4.5,0,11.8)          # east entrance pavilion
    s.roof_gable(15.4,16.6,-4.5,4.5,11.8,15.4,axis="u")
    s.walls(-16.6,-15.4,-4.5,4.5,0,11.8)        # west pavilion
    s.roof_gable(-16.6,-15.4,-4.5,4.5,11.8,15.4,axis="u")
    s.walls(-4.5,4.5,10.6,11.6,0,11.8); s.roof_gable(-4.5,4.5,10.6,11.6,11.8,15.2,axis="v")
    s.walls(-4.5,4.5,-11.6,-10.6,0,11.8); s.roof_gable(-4.5,4.5,-11.6,-10.6,11.8,15.2,axis="v")
    for v in (-5.2,5.2):                         # twin entrance turrets (documented)
        s.cyl(16.2,v,1.35,0,14.2,mat="wall",seg=12); s.cone(16.2,v,1.65,14.2,17.2,seg=12)
    s.box(-1.8,1.8,-1.8,1.8,13.0,20.6,mat="trim")  # narrow tall white clock tower
    s.box(-2.05,2.05,-2.05,2.05,20.6,21.0,mat="trim")  # tower cornice
    s.cone(0,0,2.45,21.0,23.4,mat="trim",seg=8)    # light segmented dome
    s.cyl(0,0,0.14,23.4,24.0,mat="trim",seg=6)     # finial
def openings(s):
    E=((16.6,-4.5),(16.6,4.5)); W=((-16.6,4.5),(-16.6,-4.5))
    N=((-15.4,10.6),(15.4,10.6)); S=((15.4,-10.6),(-15.4,-10.6))
    Ef=((15.4,-10.6),(15.4,10.6)); Wf=((-15.4,10.6),(-15.4,-10.6))
    for seg,ts in ((N,[.08,.20,.32,.68,.80,.92]),(S,[.08,.20,.32,.68,.80,.92]),
                   (Ef,[.10,.24,.76,.90]),(Wf,[.10,.24,.76,.90])):
        for t in ts:
            for h0,h1 in ((1.6,4.2),(5.4,8.2),(9.2,11.8)): win(s,seg,t,1.25,h0,h1,"arch")
    for seg in (E,W):
        for t in (.28,.72):
            for h0,h1 in ((5.4,8.2),(9.2,11.8)): win(s,seg,t,1.3,h0,h1,"arch")
    win(s,E,0.5,3.2,0.4,5.4,"arch"); win(s,E,0.5,2.0,0.3,3.6,"door")
    for v in (-2.05,2.05): s.cyl(16.75,v,0.34,0.4,4.9,mat="trim",seg=10)  # engaged portal columns
    win(s,W,0.5,2.2,0.4,4.2,"arch"); win(s,W,0.5,1.6,0.3,3.2,"door")
    for seg in (((-4.5,11.6),(4.5,11.6)),((4.5,-11.6),(-4.5,-11.6))):
        for tt in (0.3,0.7):
            for h0,h1 in ((1.6,4.2),(5.4,8.2),(9.2,11.8)): win(s,seg,tt,1.3,h0,h1,"arch")
    for seg in (((1.8,-1.8),(1.8,1.8)),((-1.8,1.8),(-1.8,-1.8)),((-1.8,1.8),(1.8,1.8)),((1.8,-1.8),(-1.8,-1.8))):
        win(s,seg,0.5,1.9,17.7,19.6,"disc")      # legible clock faces
        win(s,seg,0.5,0.85,14.3,16.4,"arch")     # regular tower window below clock
    s.steps(E,0.5,w=3.4,top=0.7,n=4)
def refinement(s):
    s.band(-15.4,15.4,-10.6,10.6,0,1.5,mat="trim",off=0.10)   # coursed stone basement
    for h in (4.7,8.6): s.band(-15.4,15.4,-10.6,10.6,h,h+0.32,off=0.09)
    s.band(-15.4,15.4,-10.6,10.6,12.1,12.5,off=0.14)
    s.band(-1.8,1.8,-1.8,1.8,16.9,17.25,mat="wall",off=0.10); s.band(-1.8,1.8,-1.8,1.8,20.25,20.6,mat="wall",off=0.10)
    s.chimney(-10.5,0,13.6,16.4,w=1.0); s.chimney(10.5,0,13.6,16.4,w=1.0)
    s.chimney(0,7.5,13.4,16.0,w=0.9); s.chimney(0,-7.5,13.4,16.0,w=0.9)

def build():
    s = _sculptor(); massing(s); openings(s); refinement(s); return s
SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Taylor County Courthouse: eave 12.5 m, total 24.0 m; stage-5 fix, held pending re-judge; footprint_problem none.')
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 5, "status": "held-pending-re-judge"}))
