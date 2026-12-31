#!/usr/bin/env python3
"""William B. Spencer House (08000716), West Warwick, Kent County, RI.
Evidence: 1869-70 Italianate/Italian Villa, wood-frame clapboard, 2.5 storeys, high granite-block foundation, cross-gable roof crowned with octagonal cupola (Section 7).
Evidence: Asymmetrical L: front (east) projecting end-gable block, large side wing on north with 1-storey porch sheltering main entrance (double-leaf doors, elliptical transom, paired square posts, bracketed cornice, arched spandrels), telescoping gable-roofed extensions west, small 1-storey flat-roofed south wing with own entry.
Evidence: Front gable: tripartite round-head windows under elaborate hoods 1st/2nd storeys, smaller pair 3rd, balcony with heavy balustrade; corner quoining, deep eaves with paired brackets/modillions raked in gables, 2/2 and 1/1 sash with heavy cornices; 3-sided bay north end of north wing.
Match: Chosen 03e0e9ea score 26.5 dist 13.5m area 299.2m2, nearest footprint <=25m flagged assumptive; irregular L outline (27.8x21.1m) fits documented L plan with west extensions + south wing. Rejected 1534074c (22.9m, north neighbour) and 72067abe (29.6m east across Fairview Ave). Identity: assumptive but convergent.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials,
stage-5 judge fixes (candidate; stage-4 was the judge gate)."""
import sys
from pathlib import Path
REF="08000716"; NAME="William B. Spencer House"; GERS="03e0e9ea-9efe-432b-a805-86f699c81e48"
ANG=0; EAVE=8.6; TOTAL=14.4
WALL=[0.88, 0.82, 0.68]; ROOF=[0.32, 0.3, 0.28]; ACCENT=[0.25, 0.22, 0.18]; TEXTURE="clapboard"
ANCHOR=(-71.53300583571429, 41.71973847857142)
FOOTPRINTS=[
 {'gersId': '03e0e9ea-9efe-432b-a805-86f699c81e48', 'version': 4, 'outline': [[-71.5331906, 41.7196997], [-71.5331066, 41.7197142], [-71.5330948, 41.7196761], [-71.5329828, 41.7196954], [-71.5329722, 41.7196612], [-71.532906, 41.7196726], [-71.5329177, 41.7197107], [-71.5328719, 41.7197185], [-71.5328925, 41.7197851], [-71.5329256, 41.7197794], [-71.5329479, 41.7198516], [-71.5330407, 41.7198356], [-71.5330251, 41.719785], [-71.5332073, 41.7197536], [-71.5331906, 41.7196997]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f000000376277cb1fe251c07338a91e1fdc44400812256b1ee251c0c0bb4b981fdc4440bbeaa6391ee251c03e9bb0581edc444027d5e3631ce251c0730a97fa1edc4440572b6e371ce251c09d19b3db1ddc4440e675c4211be251c0e569543b1edc4440693dd7521be251c0678aef7a1fdc444046ddbd921ae251c0c0e95dbc1fdc444028f224e91ae251c0f5520ceb21dc4440e0ccf9731be251c0d1aa3bbb21dc4440333e82d11be251c094fce31824dc4440f77bbd561de251c08f3fac9223dc44409e1c4f151de251c0609335ea21dc444043df821120e251c0d196cee220dc4440376277cb1fe251c07338a91e1fdc4440",-71.53300583571429,41.71973847857142)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(1.5,10.6,-3.2,5.4,0,8.6); s.roof_gable(1.5,10.6,-3.2,5.4,8.6,11.4,axis="u")
    s.walls(-2.5,6.2,5.4,12.2,0,8.2); s.roof_gable(-2.5,6.2,5.4,12.2,8.2,10.6,axis="v")
    s.walls(-8.5,1.5,-5.5,5.4,0,7.8); s.roof_gable(-8.5,1.5,-5.5,5.4,7.8,10.2,axis="u")
    s.walls(-16.2,-8.5,-4.5,2.0,0,6.4); s.roof_gable(-16.2,-8.5,-4.5,2.0,6.4,8.4,axis="u")
    s.walls(2.8,8.2,-8.3,-3.2,0,3.6); s.box(2.6,8.4,-8.5,-3.0,3.6,3.85,mat="roof")
    for h0,h1 in ((1.2,3.6),(4.6,7.2)):  # tripartite round-head: tall centre + narrow side lights
        s.win(((10.6,-3.2),(10.6,5.4)),0.5,1.15,h0,h1,"arch")
        s.win(((10.6,-3.2),(10.6,5.4)),0.5-1.05/8.6,0.62,h0+0.25,h1-0.35,"arch")
        s.win(((10.6,-3.2),(10.6,5.4)),0.5+1.05/8.6,0.62,h0+0.25,h1-0.35,"arch")
        s.box(10.55,10.92,-0.15,2.35,h1+0.12,h1+0.42,mat="trim")  # elaborate hood
        s.brackets(((10.8,-0.05),(10.8,2.25)),h1+0.12,n=5)
    s.win(((10.6,-3.2),(10.6,5.4)),0.38,0.9,8.9,10.3); s.win(((10.6,-3.2),(10.6,5.4)),0.62,0.9,8.9,10.3)
    s.box(10.6,11.5,-0.6,2.8,3.55,3.8,mat="trim"); s.rail(((11.45,-0.55),(11.45,2.75)),3.8,4.55,n=7)
    for u in (-1.2,1.6,4.4):
        s.win(((-2.5,12.2),(6.2,12.2)),(u+2.5)/8.7,1.1,1.3,3.5); s.win(((-2.5,12.2),(6.2,12.2)),(u+2.5)/8.7,1.1,4.7,7.1)
    s.win(((6.2,5.4),(6.2,12.2)),0.5,1.6,1.2,3.6,"arch"); s.win(((6.2,5.4),(6.2,12.2)),0.5,1.4,4.7,7.1)
    for x in (-6,-3,0):
        s.win(((-8.5,-5.5),(1.5,-5.5)),(x+8.5)/10,1.05,1.3,3.4); s.win(((-8.5,-5.5),(1.5,-5.5)),(x+8.5)/10,1.05,4.6,6.9)
    for x in (-14,-11):
        s.win(((-16.2,-4.5),(-8.5,-4.5)),(x+16.2)/7.7,0.95,1.2,3.1); s.win(((-16.2,-4.5),(-8.5,-4.5)),(x+16.2)/7.7,0.95,4.2,6.0)
    s.win(((2.8,-8.3),(8.2,-8.3)),0.5,1.5,0.15,2.9,"door")
    for u in (3.8,6.8): s.win(((2.8,-8.3),(8.2,-8.3)),(u-2.8)/5.4,1.0,1.2,3.0)
    # north-wing porch along east face of north wing, main entrance
    for v in (6.2,8.2,10.2,12.0):
        s.column(7.18,v,0,3.4,r=0.11); s.column(7.42,v,0,3.4,r=0.11)  # paired square posts
    for v in (7.2,9.2,11.1): s.win(((7.3,v-0.85),(7.3,v+0.85)),0.5,1.55,2.45,3.38,"arch",mat="trim")  # arched spandrels
    s.box(6.1,7.6,5.6,12.4,3.4,3.7,mat="trim"); s.rail(((7.55,5.7),(7.55,12.3)),0.15,0.95,n=13)
    s.win(((6.2,5.4),(6.2,12.2)),0.22,1.7,0.15,3.1,"door")
    s.steps(((6.2,5.4),(6.2,12.2)),0.22,w=2.0,top=0.5,n=3)
    # 3-sided bay, north end of north wing (documented; projects past footprint edge)
    bay=[(0.1,12.15),(3.6,12.15),(2.95,13.55),(0.75,13.55)]
    s.prism(bay,0,8.2); s.pyramid(1.85,12.75,1.95,0.95,8.2,9.3)
    for h0,h1 in ((1.3,3.5),(4.7,7.1)):
        s.win(((0.75,13.55),(2.95,13.55)),0.5,1.15,h0,h1)
        s.win(((0.1,12.15),(0.75,13.55)),0.55,0.7,h0,h1); s.win(((3.6,12.15),(2.95,13.55)),0.45,0.7,h0,h1)
    # octagonal cupola at cross-gable crossing, enlarged/raised so it crowns the roof
    s.box(2.2,5.8,-0.7,2.9,10.7,11.35,mat="wall"); s.cyl(4.0,1.1,1.6,11.35,13.0,seg=8); s.cone(4.0,1.1,1.95,13.0,14.4,seg=8)
    s.cyl(4.0,1.1,1.72,12.82,13.02,mat="trim",seg=8)
    for a,b in [((3.0,-0.38),(5.0,-0.38)),((3.0,2.58),(5.0,2.58)),((2.52,0.1),(2.52,2.1)),((5.48,0.1),(5.48,2.1))]:
        s.win((a,b),0.5,0.8,11.6,12.7,"arch")
    s.chimney(-4.5,0,9.6,11.6,w=0.8,mat="accent"); s.chimney(7.5,1.1,10.8,12.4,w=0.8,mat="accent")
    # high granite-block foundation (documented) + water table, all main blocks
    for (a,b,c,d) in [(1.5,10.6,-3.2,5.4),(-2.5,6.2,5.4,12.2),(-8.5,1.5,-5.5,5.4),(-16.2,-8.5,-4.5,2.0)]:
        s.band(a,b,c,d,0,1.6,mat="accent",off=0.1); s.band(a,b,c,d,1.6,1.82,mat="trim",off=0.13)
    s.band(1.5,10.6,-3.2,5.4,8.15,8.6,mat="trim",off=0.14); s.band(-2.5,6.2,5.4,12.2,7.8,8.2,mat="trim",off=0.12)
    s.brackets(((10.75,-3.0),(10.75,5.2)),8.15,n=11); s.brackets(((6.35,5.6),(6.35,12.0)),7.8,n=9)
    for v in (-3.2,5.4): s.box(10.42,10.78,v-0.18,v+0.18,1.1,8.15,mat="trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.6m/ridge 11.4m/cupola 14.4m (stage-5 enlarged) from 2.5 storeys + octagonal cupola in nomination/photos; Overture ML height 6.41m is an under-read for 2.5 storeys.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
