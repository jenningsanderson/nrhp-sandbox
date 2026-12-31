#!/usr/bin/env python3
"""Old Main and Science Buildings (Southern Utah State College campus, Cedar City).
Evidence: Old Main (1898) and Old Science Building (1904), Southern Utah campus: both 3-story Second Renaissance Revival, stone first floor, brick upper 2, belt courses at sill levels, projecting modillion cornice, low-pitch hip roof, arched entrance with fanlight/double doors/sidelights, long narrow double-hung windows. Old Main 13x8 bays, central 3-bay 3-story pavilion (2 stone/1 brick) low hip, octagonal bell tower tent roof, date stone, west 2-story porch addition. Science 12x7 bays, asymmetrical facade, 2-bay? 3-bay 2-story pavilion flat roof balustrade, arched 2nd-floor windows, small cupola, ivy. Text Section 7 + Photos pp.1-6 viewed.
MATCH: Two named buildings: Old Main candidate 43ee6334 named 'Old Main' (666 m2, 33.9 m) anchor; Science candidate de67e886 named 'R.C. Braithwaite Liberal Arts Center' (658 m2, 8.6 m from NRHP point, c.52 m south) included as second FOOTPRINTS entry and modelled offset south. Name convergence for both.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF='84002186'; NAME='Old Main and Science Buildings'; GERS='43ee6334-cbe6-415a-9338-dcc794d107ad'
ANG=0; EAVE=11.0; TOTAL=18.35
WALL=[0.64, 0.42, 0.36, 1]; ROOF=[0.44, 0.4, 0.36, 1]; ACCENT=[0.17, 0.2, 0.23, 1]; TEXTURE='brick'
ANCHOR=(-113.06853618571428, 37.67615537857143)
FOOTPRINTS=[
 {'gersId': '43ee6334-cbe6-415a-9338-dcc794d107ad', 'version': 2, 'outline': [[-113.0686143, 37.6762542], [-113.0686872, 37.676254], [-113.068684, 37.6761195], [-113.0686828, 37.6759634], [-113.0684545, 37.675966], [-113.0684565, 37.6760826], [-113.0684392, 37.6760827], [-113.068439, 37.6761145], [-113.0684395, 37.676142], [-113.0684561, 37.6761427], [-113.0684588, 37.6762555], [-113.06854, 37.6762552], [-113.0685405, 37.6762715], [-113.0686142, 37.6762715], [-113.0686143, 37.6762542]]},
 {'gersId': 'de67e886-c49c-4dd3-9b79-fd1d9dab1465', 'version': 2, 'outline': [[-113.0686808, 37.6754972], [-113.0684481, 37.675498], [-113.0684493, 37.6756386], [-113.068453, 37.6757882], [-113.0686867, 37.6757859], [-113.068683, 37.6756416], [-113.0686808, 37.6754972]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Builder, install_panelization
# Panelised walls: single-quad walls overpaint openings in painter renders and read as blank.
install_panelization(Builder,[True,2.5])
PTS=footprint_from_wkb('0103000000010000000f0000006da23b2d64445cc02e64647f8fd64240d869ff5e65445cc004e5b67d8fd642408b70935165445cc00c5872158bd642400ef38a4c65445cc08025fcf785d64240e6b0fb8e61445cc09e9acb0d86d64240b62c5f9761445cc08432e8df89d64240ec70cf4e61445cc019f2bee089d6424057b1f84d61445cc0faec80eb8ad642404b90115061445cc0dcb930d28bd642408dadb19561445cc0eef60fd88bd64240e6c704a161445cc0bd1e4c8a8fd64240f19d98f562445cc0fedfc7878fd64240e57cb1f762445cc0c2db831090d64240a342d02c64445cc0c2db831090d642406da23b2d64445cc02e64647f8fd64240',-113.06853618571428,37.67615537857143)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)

    s.box(-13.6,8.9,-21.5,13.1,0,0.6,mat='trim')
    s.walls(-13.0,7.0,-21.0,11.0,0.6,11.0)
    s.roof_hip(-13.0,7.0,-21.0,11.0,11.0,13.2,6.0,over=0.55)
    s.walls(7.0,8.6,-8.0,-1.5,0.6,11.0)
    s.roof_hip(7.0,8.6,-8.0,-1.5,11.0,12.2,1.4,over=0.35)
    s.box(-13.6,8.9,-73.5,-41.0,0,0.6,mat='trim')
    s.walls(-13.0,7.0,-73.0,-42.0,0.6,11.0)
    s.roof_hip(-13.0,7.0,-73.0,-42.0,11.0,13.2,6.0,over=0.55)
    s.walls(7.0,8.6,-60.5,-54.0,0.6,7.6)
    s.box(6.8,8.8,-60.7,-53.8,7.6,7.9,mat='roof')
 
    for base in (0,-52):
        for h0,h1 in ((1.2,3.4),(4.6,7.2),(8.2,10.4)):
            W((7.0,-21.0+base),(7.0,11.0+base),[0.08,0.18,0.28,0.72,0.82,0.92],1.05,h0,h1)
            W((-13.0,-21.0+base),(-13.0,11.0+base),[0.15,0.35,0.55,0.75,0.9],1.05,h0,h1)
            W((-13.0,11.0+base),(7.0,11.0+base),[0.25,0.5,0.75],1.05,h0,h1)
            W((-13.0,-21.0+base),(7.0,-21.0+base),[0.25,0.5,0.75],1.05,h0,h1)
    W((8.6,-8.0),(8.6,-1.5),[0.5],1.9,0.6,3.6,'arch')
    W((8.6,-60.5),(8.6,-54.0),[0.5],1.9,0.6,3.6,'arch')
    W((8.6,-60.5),(8.6,-54.0),[0.5],1.6,4.4,7.0,'arch')
    s.box(-5.2,-0.8,-7.2,-2.8,11.8,12.7,mat='wall'); s.cyl(-3.0,-5.0,2.0,12.6,15.4,seg=8)
    W((-4.7,-5.0),(-1.3,-5.0),[0.5],1.0,13.1,14.6,'arch')
    s.cone(-3.0,-5.0,2.5,15.4,17.8,seg=8)
    s.box(-4.4,-1.6,-58.7,-55.9,12.7,14.5,mat='wall')
    s.pyramid(-3.0,-57.3,1.75,1.75,14.5,15.7)
    s.rail(((8.55,-60.4),(8.55,-54.1)),7.9,8.7,n=10)
    s.steps(((8.6,-8.0),(8.6,-1.5)),0.5,w=2.6,top=0.6,n=4)
    s.steps(((8.6,-60.5),(8.6,-54.0)),0.5,w=2.6,top=0.6,n=4)
 
    for base in (0,-52):
        s.band(-13.0,7.0,-21.0+base,11.0+base,0.6,3.7,mat='trim',off=0.07)
        s.band(-13.0,7.0,-21.0+base,11.0+base,3.7,4.05,mat='trim',off=0.11)
        s.band(-13.0,7.0,-21.0+base,11.0+base,7.55,7.9,mat='trim',off=0.11)
        s.band(-13.0,7.0,-21.0+base,11.0+base,10.55,11.02,mat='trim',off=0.14)
        s.brackets(((7.15,-21.0+base),(7.15,11.0+base)),10.5,n=18)

    # stage-5: 3-bay pavilions both buildings, arched entrances with fanlights/sidelights
    for base,top in ((0,11.0),(-52,7.6)):
        s.box(7.0,9.15,-8.2+base,-1.3+base,0.6,top,mat='wall')
        for h0,h1 in ((1.2,3.4),(4.6,7.2),(8.2,10.4)):
            if h1<=top+0.1: W((9.15,-8.2+base),(9.15,-1.3+base),[0.2,0.5,0.8],1.05,h0,h1)
        s.band(7.0,9.15,-8.2+base,-1.3+base,3.7,4.05,mat='trim',off=0.1)
        s.win(((9.15,-8.2+base),(9.15,-1.3+base)),0.5,1.0,3.75,4.55,'disc')
        W((9.15,-8.2+base),(9.15,-1.3+base),[0.18,0.82],0.7,0.6,3.4)
    s.roof_hip(7.0,9.15,-8.2,-1.3,11.0,12.35,1.5,over=0.35)
    s.box(6.85,9.3,-60.7,-52.8,7.6,7.92,mat='roof')
    s.rail(((9.1,-60.4),(9.1,-53.1)),7.92,8.72,n=12)
    # bell tower + cupola arch openings all sides; modillions + rusticated stone first floor
    for seg in (((-5.0,-5.0),(-1.0,-5.0)),((-3.0,-7.0),(-3.0,-3.0))):
        W(seg[0],seg[1],[0.5],1.05,13.2,14.9,'arch')
    W((-4.4,-57.3),(-1.6,-57.3),[0.5],0.95,13.1,14.3,'arch'); W((-3.0,-58.7),(-3.0,-55.9),[0.5],0.95,13.1,14.3,'arch')
    for base in (0,-52):
        s.brackets(((-13.15,-21.0+base),(-13.15,11.0+base)),10.5,n=18)
        s.brackets(((-13.0,11.15+base),(7.0,11.15+base)),10.5,n=12)
        for h in (1.35,2.1,2.85): s.band(-13.0,7.0,-21.0+base,11.0+base,h,h+0.1,mat='wall',off=0.09)
        W((-13.0,11.0+base),(7.0,11.0+base),[0.12,0.38,0.62,0.88],1.0,4.6,7.2)
        W((-13.0,-21.0+base),(7.0,-21.0+base),[0.12,0.38,0.62,0.88],1.0,4.6,7.2)
    s.box(9.0,9.3,-6.1,-3.4,10.15,10.85,mat='trim')
    for base,top in ((0,11.0),(-52,7.6)):
        for v in (-6.82,-4.75,-2.68):
            for h0,h1 in ((1.2,3.4),(4.6,7.2),(8.2,10.4)):
                if h1<=top+0.1: s.box(9.12,9.34,v+base-0.52,v+base+0.52,h0,h1,mat='accent')
    s.cyl(-3.0,-5.0,2.12,15.15,15.5,mat='trim',seg=8); s.cone(-3.0,-5.0,0.22,17.7,18.35,mat='trim',seg=8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 11.0/low hip ridge 13.2, Old Main bell tower 17.0, Science cupola 15.2 m from photos (3 story); Overture heights 9.0/9.8 m low.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
