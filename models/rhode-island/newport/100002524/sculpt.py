#!/usr/bin/env python3
"""Van Rensselaer, Alexander, House (100002524), Middletown, Newport County, RI.
Evidence: 1857 Richard Upjohn Italianate/Stick, south-facing three-story three-by-three-bay wood frame, main block 'approximately 49 feet by 52 feet', T-shaped two-story north ell (separate footprint), full-width one-story arcaded porch with Corinthian columns/flat bracketed roof, clapboard 1st/2nd stories, diagonal cross-timbering 3rd, dentil band between stories, shallow hip roof deep overhang bracketed eaves, two interior brick chimneys, angled two-story bays E/W/N, central double-leaf door fanlight.
Match: Chosen 4ffae7f5 v4 score90 point-in-footprint area217.9m2; north ell is separate candidate 750a649b 1.1m away (fragmented), main block modelled.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 10 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials, stage-5 judge fixes, stage-7 re-judge fixes (candidate)."""
import json, sys
from pathlib import Path
REF="100002524"; NAME="Van Rensselaer, Alexander, House"; GERS="4ffae7f5-049e-4865-9245-dd0cd22ddacd"
ANG=10; EAVE=9.8; TOTAL=12.4
WALL=[0.93,0.91,0.85]; ROOF=[0.32,0.36,0.40]; ACCENT=[0.48,0.30,0.24]; TRIM=[0.97,0.95,0.90]; TEXTURE="clapboard"
ANCHOR=(-71.29638320, 41.50658590)
FOOTPRINTS=[
 {'gersId': '4ffae7f5-049e-4865-9245-dd0cd22ddacd', 'version': 4, 'outline': [[-71.2964639, 41.5064838], [-71.2962882, 41.5065084], [-71.296321, 41.50664], [-71.2963375, 41.5066377], [-71.2963918, 41.5066301], [-71.2964968, 41.5066154], [-71.2964639, 41.5064838]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("0103000000010000000700000075bcb843f9d251c0167a0e76d4c04440354cc862f6d251c01c936a44d5c044408e075becf6d251c0376c5b94d9c0444005c58f31f7d251c0d8351081d9c044405df34f15f8d251c0a9554f41d9c0444098d7b6cdf9d251c03253ffc5d8c0444075bcb843f9d251c0167a0e76d4c04440",-71.29638320,41.50658590)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,0.9])
def build():
    s=UVSculptor(PTS,T,_th, gable_panel_step=1.4)

    # u east, v north (facade south)
    s.walls(-7.4,7.4,-6.5,7.5,0,9.8); s.roof_hip(-7.4,7.4,-6.5,7.5,9.8,12.0,4.6)
    s.prism([(7.4,-3),(9.2,-1.6),(9.2,2.6),(7.4,4)],0,6.6,cap="roof")
    s.prism([(-7.4,-3),(-9.2,-1.6),(-9.2,2.6),(-7.4,4)],0,6.6,cap="roof")
    # documented T-shaped two-storey north ell (fragmented footprint, modelled joined)
    # documented simple ell roofs: plain gables (stem ridge N-S, cross ridge E-W)
    s.walls(-3.2,3.2,7.5,12.5,0,6.5); s.roof_gable(-3.2,3.2,7.5,12.5,6.5,7.9,axis="v",over=0.25)
    s.walls(-5.2,5.2,11.0,14.6,0,6.5); s.roof_gable(-5.2,5.2,11.0,14.6,6.5,7.9,axis="u",over=0.25)
    s.prism([(-2.2,14.6),(2.2,14.6),(1.5,16.2),(-1.5,16.2)],0,6.0,cap="roof")
    s.roof_gable(-2.2,2.2,14.6,16.2,6.0,6.85,axis="v",over=0.15)
    # ==IDENT==
    s.box(-8.4,8.4,-9.6,-6.5,0.75,1.0,mat="trim")
    for u in (-7.8,-5.2,-2.6,0,2.6,5.2,7.8):
        s.column(u,-9.3,1.0,3.95,r=0.16); s.cyl(u,-9.3,0.30,3.75,4.15,mat="trim",seg=10)  # Corinthian capital flare
        s.box(u-0.34,u+0.34,-9.64,-8.96,4.05,4.22,mat="trim")
    # open round-arch arcade: arch band only, open spandrel below/above it
    for a,b in zip((-7.8,-5.2,-2.6,0,2.6,5.2),(-5.2,-2.6,0,2.6,5.2,7.8)):
        for k in range(9):
            u=a+(b-a)*(k+0.5)/9; hh=3.02+0.92*(1-((k-4)/4.5)**2)
            s.box(u-0.17,u+0.17,-9.62,-9.30,hh,hh+0.30,mat="trim")
        s.box((a+b)/2-0.16,(a+b)/2+0.16,-9.64,-9.28,4.18,4.42,mat="trim")  # keystone
    s.box(-8.4,8.4,-9.62,-9.30,4.34,4.52,mat="trim")  # slim entablature above arches
    s.box(-8.6,8.6,-9.8,-6.4,4.22,4.58,mat="roof"); s.brackets(((-8.4,-9.7),(8.4,-9.7)),4.22,n=17)
    s.rail(((-8.3,-9.45),(-1.6,-9.45)),1.0,1.85,n=15); s.rail(((1.6,-9.45),(8.3,-9.45)),1.0,1.85,n=15)
    for u in (-4.8,0,4.8):
        for h0,h1 in ((1.6,4.0),(5.4,7.6),(8.3,9.5)):
            if not (u==0 and h0<2): s.win(((-7.4,-6.5),(7.4,-6.5)),(u+7.4)/14.8,1.25,h0,h1,mat="roof")
    s.win(((-7.4,-6.5),(7.4,-6.5)),0.5,1.7,1.0,4.0,"door",mat="roof"); s.steps(((-7.4,-9.6),(7.4,-9.6)),0.5,w=2.6,top=0.95,n=4)
    for v in (-3.5,0.5,4.5):
        for h0,h1 in ((1.6,4.0),(5.4,7.6),(8.3,9.5)):
            s.win(((7.4,-6.5),(7.4,7.5)),(v+6.5)/14,1.15,h0,h1,mat="roof")
            s.win(((-7.4,7.5),(-7.4,-6.5)),(7.5-v)/14,1.15,h0,h1,mat="roof")
            s.win(((7.4,7.5),(-7.4,7.5)),(7.4-v)/14.8,1.15,h0,h1,mat="roof")
    s.win(((9.2,-1.6),(9.2,2.6)),0.5,1.5,1.6,4.0,mat="roof"); s.win(((9.2,-1.6),(9.2,2.6)),0.5,1.5,4.6,6.2,mat="roof")
    s.win(((-9.2,2.6),(-9.2,-1.6)),0.5,1.5,1.6,4.0,mat="roof"); s.win(((-9.2,2.6),(-9.2,-1.6)),0.5,1.5,4.6,6.2,mat="roof")
    for u in (-4.5,4.5): s.chimney(u,0.5,9,12.4,w=0.9,mat="accent")
    # ==MAT==
    s.band(-7.4,7.4,-6.5,7.5,4.55,4.9,mat="trim",off=0.13)
    s.band(-7.4,7.4,-6.5,7.5,7.85,8.15,mat="trim",off=0.1); s.band(-7.4,7.4,-6.5,7.5,9.45,9.75,mat="trim",off=0.1)
    s.band(-7.4,7.4,-6.5,7.5,0,0.75,mat="roof",off=0.12)
    # diagonal cross-timbering, 3rd storey, all elevations + dentil bands
    for seg in (((-7.4,-6.5),(7.4,-6.5)),((7.4,7.5),(-7.4,7.5)),((7.4,-6.5),(7.4,7.5)),((-7.4,7.5),(-7.4,-6.5))):
        for t in (0.09,0.34,0.66,0.91):  # subtle framed cross-timber panels
            s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,1.3,[(-.5,8.28),(.5,8.28),(.5,8.38),(-.5,8.38)],"accent",0.05)
            s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,1.3,[(-.5,9.28),(.5,9.28),(.5,9.38),(-.5,9.38)],"accent",0.05)
            s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,1.18,[(-.44,8.38),(-.395,8.38),(.44,9.28),(.395,9.28)],"accent",0.055)
            s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,1.18,[(-.44,9.28),(-.395,9.28),(.44,8.38),(.395,8.38)],"accent",0.055)
    for seg in (((-7.4,-6.62),(7.4,-6.62)),((-7.52,7.5),(-7.52,-6.5)),((7.52,-6.5),(7.52,7.5))):
        s.brackets(seg,4.9,n=22); s.brackets(seg,8.15,n=22); s.brackets(seg,9.75,n=22)
    # dark shutters flanking facade/side windows; fanlight over double door
    for u in (-4.8,0,4.8):
        for h0,h1 in ((5.4,7.6),(8.3,9.5)):
            for du in (-0.95,0.95): s.box(u+du-0.26,u+du+0.26,-6.68,-6.52,h0,h1,mat="roof")
    s.win(((-7.4,-6.5),(7.4,-6.5)),0.5,1.7,4.02,4.5,"arch",mat="accent")  # fanlight
    for du in (-1.02,1.02): s.box(du-0.14,du+0.14,-6.72,-6.5,1.0,4.05,mat="trim")  # door surround
    s.box(-1.16,1.16,-6.72,-6.5,3.92,4.08,mat="trim")
    for du in (-0.42,0.42): s.box(du-0.3,du+0.3,-6.74,-6.6,1.35,3.6,mat="trim")  # double-door panels
    # north ell fenestration
    for u in (-3.6,0,3.6):
        for h0,h1 in ((1.5,3.8),(4.6,6.1)): s.win(((-5.2,14.6),(5.2,14.6)),(u+5.2)/10.4,1.1,h0,h1,mat="roof")
    for v in (9.2,12.8):
        for h0,h1 in ((1.5,3.8),(4.6,6.1)):
            s.win(((5.2,11.0),(5.2,14.6)) if v>11 else ((3.2,7.5),(3.2,12.5)),0.5,1.05,h0,h1,mat="roof")
            s.win(((-5.2,14.6),(-5.2,11.0)) if v>11 else ((-3.2,12.5),(-3.2,7.5)),0.5,1.05,h0,h1,mat="roof")

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 9.8m/total 12.4m from documented stories/form; see README.',photo_credit="NRHP nomination Text/Photos (see README)")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=7,
                    texture_from_stage=5,wall_color_from_stage=3)
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    cols={"wall":WALL,"roof":ROOF,"accent":ACCENT,"trim":TRIM}
    for m in d["materials"]:
        if m["name"] in cols:
            m["pbrMetallicRoughness"]["baseColorFactor"]=cols[m["name"]]+[1]
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
