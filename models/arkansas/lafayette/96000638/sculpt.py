#!/usr/bin/env python3
"""Triplett Company Building (96000638), 2nd St. west of Spruce St., Lewisville.
Evidence: NPS nomination Text PDF Section 7 read; Photos PDF not digitized, no Mapillary panoramas within 400m. c.1915 two-storey panel-brick commercial building, rectangular plan, south front: 4 upper 6/1 bays, 2 large storefronts (4 panes + 8 transom panes) flanking paired single-leaf entrances, modern metal awning across front, raised parapet with panelled cornice, east blank below/4 above, west 2 upper flanking 2nd-storey door with wooden exterior staircase, north 4 upper/2 central lower/west door/filled east door, two short brick flues at northern parapet ends, tar roof. Associated rear metal storage building not modelled.
MATCH: assumptive nearest <=25m with matching road, identity_held: score 32.3, dist 7.7m, area 170.3 m2, 9.98x17.07m fits 4-bay south front/deep plan, margin 24.5. Anchor = footprint ring vertex-mean.
Frame: u east at -1.4deg, v north; front south. No procedural generator."""
import sys
from pathlib import Path
REF="96000638"; NAME="Triplett Company Building"; GERS="27eb5321-5079-4c46-8006-48b20810b3d8"
ANG=-1.4; EAVE=7.2; TOTAL=8.2
WALL=[0.52, 0.32, 0.25, 1]; ROOF=[0.23, 0.22, 0.21, 1]; ACCENT=[0.40, 0.26, 0.15, 1]; TEXTURE="brick"  # accent=wood brown (stair/doors); glazing+awning dark roof mat
ANCHOR=(-93.58023692,33.35661290)
FOOTPRINTS=[{'gersId': '27eb5321-5079-4c46-8006-48b20810b3d8', 'version': 4, 'outline': [[-93.580181, 33.356689], [-93.5802883, 33.3566912], [-93.5802928, 33.3565368], [-93.5801856, 33.3565346], [-93.580181, 33.356689]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000ad307daf216557c0e6eb32fca7ad404018b08971236557c0b062a70ea8ad4040ac866984236557c006e973ffa2ad40400c67c8c2216557c03c72ffeca2ad4040ad307daf216557c0e6eb32fca7ad4040",-93.58023692,33.35661290)
T,_th=uv_transform(ANG)
def make(): return UVSculptor(PTS,T,_th)

# Footprint uv (u=east along -1.4deg, v=north): 9.98 wide x 17.07 deep.
# Front (south, 2nd St) face v=-8.54; rear (north) v=+8.54.
U=4.99; V=8.54
def massing(s):
    s.walls(-U,U,-V,V,0,7.6)
    s.box(-U+0.25,U-0.25,-V+0.25,V-0.25,7.25,7.42,mat='roof')  # built-up tar roof
    s.band(-U,U,-V,V,7.32,7.6,mat='wall',off=0.06)             # raised brick parapet
def pane(s,seg,t,w,h0,h1):
    # one glazed pane with trim frame, hand-placed (no mid-rail)
    a,b=s.T(*seg[0]),s.T(*seg[1])
    s.B.poly(a,b,t,w+0.14,[(-.5,h0-0.05),(.5,h0-0.05),(.5,h1+0.05),(-.5,h1+0.05)],"trim",0.055)
    s.B.poly(a,b,t,w,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],"roof",0.075)
def bar(s,seg,t,w,h0,h1):
    a,b=s.T(*seg[0]),s.T(*seg[1])
    s.B.poly(a,b,t,w,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],"trim",0.09)
def sash61(s,seg,t):
    # documented 6/1 sash: 6-light upper sash (3x2) over 1-light lower
    pane(s,seg,t,1.05,4.35,6.55)
    for dt in (-0.175,0.175): bar(s,seg,t+dt/9.98,0.06,5.5,6.55)  # upper verticals
    bar(s,seg,t,1.05,5.98,6.04)                                    # upper horizontal
    bar(s,seg,t,1.05,5.44,5.52)                                    # meeting rail
def openings(s):
    F=((-U,-V),(U,-V))                     # south front
    for t in (0.125,0.375,0.625,0.875): sash61(s,F,t)  # 4 upper 6/1 bays
    for t in (0.16,0.84):                  # storefronts: 4 stationary + 8 transom panes
        for off in (-0.8625,-0.2875,0.2875,0.8625):
            pane(s,F,t+off/9.98,0.50,0.55,2.85)        # 4 stationary panes
            pane(s,F,t+off/9.98,0.50,2.95,3.22)        # transom row 1 (4)
            pane(s,F,t+off/9.98,0.50,3.28,3.55)        # transom row 2 (4) = 8
    for t in (0.42,0.58): s.win(F,t,1.05,0.2,3.0,'door')  # paired single-leaf entrances
    E=((U,-V),(U,V))                       # east: blank below, 4 above
    for t in (0.16,0.39,0.61,0.84): s.win(E,t,1.0,4.35,6.55,mat='roof')
    W=((-U,V),(-U,-V))                     # west: 2 upper flanking 2nd-storey door
    s.win(W,0.30,1.0,4.35,6.55,mat='roof'); s.win(W,0.70,1.0,4.35,6.55,mat='roof')
    s.win(W,0.5,1.05,3.75,6.0,'door')
    N=((U,V),(-U,V))                       # north: 4 upper, 2 central lower
    for t in (0.125,0.375,0.625,0.875): s.win(N,t,1.0,4.35,6.55,mat='roof')
    s.win(N,0.42,1.0,1.3,3.2,mat='roof'); s.win(N,0.58,1.0,1.3,3.2,mat='roof')
    s.win(N,0.84,1.05,0.2,2.7,'door')      # west rear entrance (t from east)
    s.win(N,0.16,1.05,0.2,2.7,mat='wall')  # filled east rear entrance
def refinement(s):
    # Stage-5 fix (judge largest discrepancy): sloped metal awning, open-tread
    # wooden stair in wood colour, storefront/sash pane divisions (openings).
    s.roof_shed_v(-U,U,-V-1.55,-V+0.05,3.55,3.95,over=0.02,mat='roof')  # sloped metal awning across south front
    s.box(-U,U,-V-1.60,-V-1.52,3.38,3.56,mat='roof')  # awning fascia
    s.brackets(((-U,-V-1.45),(U,-V-1.45)),3.5,n=6)
    # panelled brick cornice below parapet: front elevation only, per text
    s.seg((-U,-V),(U,-V),6.85,7.32,mat='trim',off=0.07)
    for cx in (-3.75,-1.25,1.25,3.75):     # recessed brick panels over front bays
        s.box(cx-0.85,cx+0.85,-V-0.10,-V+0.02,6.9,7.27,mat='wall')
    # wooden exterior staircase to west 2nd-storey door: open treads on
    # sawtooth stringers with support posts, wood-brown accent mat
    for i in range(9):
        v=-4.6+i*0.52; h=0.42*(i+1)
        s.box(-U-1.05,-U-0.05,v,v+0.54,h-0.07,h,mat='accent')          # tread only
        s.box(-U-1.05,-U-0.94,v,v+0.52,h-0.38,h-0.07,mat='accent')     # outer stringer tooth
        s.box(-U-0.16,-U-0.05,v,v+0.52,h-0.38,h-0.07,mat='accent')     # inner stringer tooth
        if i%3==1: s.box(-U-1.03,-U-0.91,v+0.18,v+0.30,0,h-0.07,mat='accent')  # support post
    s.box(-U-1.05,-U-0.05,-0.05,1.15,3.62,3.75,mat='accent')  # landing deck
    s.box(-U-1.03,-U-0.91,0.95,1.07,0,3.62,mat='accent')      # landing post
    s.rail(((-U-1.0,-4.6),(-U-1.0,0.9)),1.2,4.55,n=8)
    # two short brick flues near northern parapet ends (slimmer caps)
    s.chimney(-4.15,7.75,7.3,8.2,0.5); s.chimney(4.15,7.75,7.3,8.2,0.5)

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Parapet 7.6m, flues to 8.2m, inferred from two-storey commercial form in Section 7 (Overture height 6.38m); brick colour inferred, not stated. Rear metal storage building (2nd contributing resource) not modelled: matched building only.',photo_credit="NRHP nomination Text PDF Section 7 (Photos PDF not digitized; no Mapillary panoramas found)")
def build():
    s=make(); massing(s); openings(s); refinement(s); return s
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
