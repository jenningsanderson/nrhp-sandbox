#!/usr/bin/env python3
"""Elven C. Smith House (210 Little Oak St., Williamson).
Evidence: 1938 Neoclassical/Georgian Revival double-pile brick house (common-bond red brick, wood trim, asphalt shingle hip roof with dormers), main facade south with 3-bay classical symmetry, centered entrance with sidelights and segmental fanlight, large 26-pane picture windows flanking, paired 6/6 sash above with louvered shutters, full-height two-story center-bay portico with paired fluted columns, flat roof and Roman balustrade, gabled dormer above portico; west carport wing and east one-story porch wing with square columns and balustrade/balcony, exterior brick chimney on east elevation, 5-bay rear with shed dormer. Photos viewed: front portico over monumental stone retaining walls/stair (contributing structure, not modelled as building), east porch/garage below. Ceilings 8-10 ft.
MATCH: Score 35.6, dist 4.4 m, area 160.1 m2, 14.3x11.3 m L/notched double-pile plan consistent with house; margin over next candidate (28.9). Accepted, anchor unverified (no point-in-footprint).
Frame u at -61.1 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Status held pending independent judge."""
import math, sys
from pathlib import Path
REF="02000899"; NAME='Elven C. Smith House'; GERS="2e69bf91-32af-4209-bc5c-8dddcb4a6f18"
ANG=-61.1; EAVE=6.9; TOTAL=9.15
WALL=[0.55, 0.26, 0.2, 1]; ROOF=[0.32, 0.3, 0.29, 1]; ACCENT=[0.07, 0.10, 0.13, 1]; TEXTURE="brick"
ANCHOR=(-82.2772419875, 37.6769556625)
FOOTPRINTS=[
 {'gersId': '2e69bf91-32af-4209-bc5c-8dddcb4a6f18', 'version': 2, 'outline': [[-82.2772787, 37.676977], [-82.2773183, 37.6769598], [-82.2772402, 37.6768469], [-82.2771278, 37.6768956], [-82.2771969, 37.6769957], [-82.2772354, 37.676979], [-82.2772521, 37.6770031], [-82.2772865, 37.6769882], [-82.2772787, 37.676977]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000009000000271829efbe9154c07592ad2ea7d6424045454195bf9154c075da649ea6d64240bc08ae4dbe9154c012f351eba2d64240ff733d76bc9154c03567d883a4d642405e031198bd9154c02d848bcba7d64240c8128c39be9154c0168a743fa7d64240d48f977fbe9154c033e59e09a8d64240d447e00fbf9154c09263a18ca7d64240271829efbe9154c07592ad2ea7d64240",-82.2772419875,37.6769556625)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])  # <=2.2 m panels: bay rhythm, no single-quad mis-sort
def _W(s):
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    return W

def _xrail(s,a,b,h0,h1):
    # X-cross balcony railing (Photo 11) between plan points a,b, plus rails
    for (p,q) in [(a,b),(b,a)]:
        s.B.g.quad('trim',P(s.T(*p),h0),P(s.T(*q),h1),P(s.T(*q),h1-0.09),P(s.T(*p),h0+0.09))
    s.B.g.quad('trim',P(s.T(*a),h1-0.07),P(s.T(*b),h1-0.07),P(s.T(*b),h1),P(s.T(*a),h1))
    s.B.g.quad('trim',P(s.T(*a),h0),P(s.T(*b),h0),P(s.T(*b),h0+0.07),P(s.T(*a),h0+0.07))
def massing(s):
    s.box(-3.85,10.85,-5.87,5.82,0,0.5,mat='trim')  # concrete foundation plinth
    s.walls(-3.65,10.65,-5.67,5.62,0.5,6.9)  # two-story double-pile brick main block
    s.roof_hip(-3.65,10.65,-5.67,5.62,6.9,9.15,inset=4.2,over=0.35)  # lowered hip (stage-5, Photo 09)
    s.box(1.5,5.5,-7.35,-5.6,6.55,6.9,mat='trim')  # flat two-story portico roof, center bay
    for u in (1.85,2.25,4.75,5.15): s.column(u,-7.05,0.5,6.55,r=0.17)  # paired fluted columns
    for u in (1.65,5.35): s.box(u-0.18,u+0.18,-5.85,-5.55,0.5,6.55,mat='trim')  # engaged pilasters
    # West carport wing, scale/balustrade matching east porch (Section 7)
    s.box(-6.8,-3.45,-3.55,3.55,3.05,3.32,mat='trim')  # carport roof / balcony floor
    for (u,v) in [(-6.35,-3.1),(-6.35,0),(-6.35,3.1),(-5.0,-3.1),(-5.0,3.1)]:
        s.box(u-0.22,u+0.22,v-0.22,v+0.22,0,3.05,mat='wall')  # square brick posts
    for a,b in [((-6.7,-3.4),(-6.7,0)),((-6.7,0),(-6.7,3.4)),((-6.7,-3.4),(-5.0,-3.4)),((-5.0,-3.4),(-3.6,-3.4)),((-6.7,3.4),(-5.0,3.4)),((-5.0,3.4),(-3.6,3.4))]:
        _xrail(s,a,b,3.32,4.05)
    # East one-story porch: deep projection, closed raised brick base, balcony above
    s.walls(10.6,13.6,-3.4,3.4,0,0.95,mat='wall',sides='NSW')  # closed brick base
    s.seg((13.6,-3.4),(13.6,-0.7),0,0.95,'wall'); s.seg((13.6,0.7),(13.6,3.4),0,0.95,'wall')  # step opening
    s.box(10.55,13.7,-3.5,3.5,0.95,1.08,mat='trim')  # porch deck
    s.steps(((13.6,-3.4),(13.6,3.4)),0.5,w=1.4,top=0.95,n=4)  # four brick steps, east side
    cols=[(13.35,v) for v in (-3.1,-1.86,-0.62,0.62,1.86,3.1)]+[(11.5,-3.1),(12.45,-3.1),(11.5,3.1),(12.45,3.1)]
    for (u,v) in cols: s.box(u-0.12,u+0.12,v-0.12,v+0.12,1.08,3.05,mat='trim')  # ten square wooden columns
    for v in (-3.1,3.1): s.box(10.6,10.86,v-0.14,v+0.14,1.08,3.05,mat='trim')  # two engaged pilasters
    s.box(10.55,13.75,-3.55,3.55,3.05,3.32,mat='trim')  # porch roof / balcony floor
    for a,b in [((13.6,-3.4),(13.6,-1.13)),((13.6,-1.13),(13.6,1.13)),((13.6,1.13),(13.6,3.4)),((13.6,-3.4),(12.0,-3.4)),((12.0,-3.4),(10.7,-3.4)),((13.6,3.4),(12.0,3.4)),((12.0,3.4),(10.7,3.4))]:
        _xrail(s,a,b,3.32,4.08)  # X-cross railing per Photo 11 (text says Roman: disagreement noted)
    s.chimney(10.85,0.9,0,8.9,w=0.95)  # exterior brick chimney, east elevation
    s.box(2.7,4.3,5.58,5.66,4.0,6.3,mat='wall')  # raised brick panel, rear middle bay
    s.box(2.6,4.4,5.58,5.72,3.88,4.02,mat='wall')  # corbeled bottom edge
    s.dormer(3.5,-4.55,'S',7.1,w=1.25,h=1.2,depth=1.5)  # gabled front dormer above portico
    s.box(1.25,5.75,3.9,5.35,7.0,8.1,mat='trim')  # wide clapboard shed dormer, rear
    s.roof_shed_v(1.15,5.85,3.8,5.45,8.32,8.08,over=0.12)
    for t in (0.22,0.5,0.78): s.win(((1.5,5.36),(5.5,5.36)),t,0.8,7.25,7.9)
    s.dormer(-2.75,0,'W',7.1,w=1.15,h=1.2,depth=1.4)  # west gabled dormer


def openings(s):
    W=_W(s)
    F=((-3.65,-5.67),(10.65,-5.67)); R=((10.65,5.62),(-3.65,5.62))
    E=((10.65,-5.67),(10.65,5.62)); Wd=((-3.65,5.62),(-3.65,-5.67))
    W(F,[0.269,0.731],2.25,1.0,3.25)  # 26-pane picture windows
    W(F,[0.234,0.304,0.696,0.766],0.85,4.05,6.25)  # paired 6/6 sash above
    W(F,[0.5],1.0,4.05,6.25)
    W(F,[0.5],2.0,2.55,3.6,'arch')  # segmental fanlight (drawn first)
    W(F,[0.434,0.566],0.45,0.7,2.9)  # six-pane sidelights
    W(F,[0.5],1.1,0.5,2.9,'door')  # paneled door over fanlight lower edge
    W(R,[0.1,0.3,0.7,0.9],0.95,1.0,3.1); W(R,[0.1,0.3,0.5,0.7,0.9],0.95,4.05,6.25)  # 5-bay rear
    W(R,[0.465,0.535],0.55,1.5,2.5)  # small 4/4 pair centered below raised brick panel
    W(E,[0.14,0.86],0.9,1.2,3.0); W(E,[0.14,0.86],0.9,4.05,6.25)
    W(E,[0.34,0.66],1.0,1.08,3.0,'door'); W(E,[0.34,0.66],1.0,3.35,5.7,'door')  # porch/balcony doors x2
    W(Wd,[0.3,0.5,0.7],0.95,1.0,3.1); W(Wd,[0.3,0.5,0.7],0.95,4.05,6.25)  # west 3 bays grouped


def materials(s):
    s.band(-3.65,10.65,-5.67,5.62,6.55,6.9,mat='trim',off=0.09)  # cornice
    s.band(-3.65,10.65,-5.67,5.62,3.45,3.62,mat='trim',off=0.05)
    for u in (-1.28,1.68,5.32,8.28):  # louvered shutters, gray-brown vs dark glazing
        s.box(u-0.26,u+0.26,-5.84,-5.64,1.0,3.25,mat='roof')
    for u in (-1.08,1.48,5.52,8.08):
        s.box(u-0.24,u+0.24,-5.84,-5.64,4.05,6.25,mat='roof')
    s.rail(((1.55,-7.3),(5.45,-7.3)),6.9,7.55,n=13); s.rail(((1.55,-7.3),(1.55,-5.65)),6.9,7.55,n=6); s.rail(((5.45,-5.65),(5.45,-7.3)),6.9,7.55,n=6)  # Roman balustrade, portico roof
    s.steps(((-3.65,-5.67),(10.65,-5.67)),0.5,w=2.4,top=0.5,n=3)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    massing(s); openings(s); materials(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.9 m / total 9.15 m (stage-5 lowered hip pitch) from two stories with 8-10 ft ceilings + hip roof/photo proportion; Overture height 4.96 m not used as eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
