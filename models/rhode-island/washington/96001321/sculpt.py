#!/usr/bin/env python3
"""Willow Dell (96001321), South Kingstown, Washington County, RI.
Evidence: Willow Dell/Weeden Farm 1752: 1.5-story flaring gambrel main block faces east, large brick center chimney corbelled cap, 5-bay facade center entrance 5-light transom plain pilasters fluted caps, natural wood shingles painted trim, 12/12 and 6/6 sash, three dormers (SAH/photo), 19c 2-story 3-by-2 rear west ell, 1945 1.5-story gambrel south ell shed porch set back from facade, granite/stone foundation asphalt roof. Photo1 view NW facade: long shingled facade, dormers, south ell/arch. Stable east, garage west, cow barn/barn-garage SW (not modelled).
Match: Chosen 91d66f1f v2 score14.7 dist25.3m area158m2 N-S long footprint = main+south ell merged, east facade convergent. Nearest 09c77fc9 (E-W, score25.7 dist14.3) rejected as west ell/stable-or-outbuilding ambiguous, not main east-facing block; 44a6d906 The Barn SW rejected. West ell not modelled. Identity held/provisional.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 80 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials; stage-5 judge fix;
stage-7 second fix: south ell separated as its own lower, set-back volume (candidate)."""
import json, sys
from pathlib import Path
REF="96001321"; NAME="Willow Dell"; GERS="91d66f1f-efbb-4df1-ad7e-2fda31b66d50"
ANG=80; EAVE=4.6; TOTAL=8.2
WALL=[0.72, 0.64, 0.52]; ROOF=[0.32, 0.31, 0.30]; ACCENT=[0.34, 0.22, 0.17]; TRIM=[0.95, 0.93, 0.88]; TEXTURE="shingle"
ANCHOR=(-71.55029711, 41.39668215)
FOOTPRINTS=[
 {'gersId': '91d66f1f-efbb-4df1-ad7e-2fda31b66d50', 'version': 2, 'outline': [[-71.550337, 41.3967453], [-71.550355, 41.3966306], [-71.550375, 41.3966324], [-71.5503809, 41.3965949], [-71.5502782, 41.3965858], [-71.5502723, 41.3966233], [-71.5502535, 41.3966217], [-71.5502355, 41.3967364], [-71.5502432, 41.396737], [-71.5502387, 41.3967656], [-71.5502958, 41.3967707], [-71.5503002, 41.3967421], [-71.550337, 41.3967453]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder, P)
PTS=footprint_from_wkb("0103000000010000000d000000d731aeb838e351c0bd2bcc8cc8b244402a8c2d0439e351c0e3cb9fcac4b244404e62105839e351c05a44b9d9c4b24440f475cf7039e351c054a1269fc3b24440e92c0ec237e351c06c87d052c3b2444043194fa937e351c0722a638dc4b244409cc0745a37e351c02431f77fc4b244404966f50e37e351c0ff902342c8b244402b36412f37e351c07c0e2c47c8b24440965f611c37e351c0c3161637c9b244401308e00b38e351c06941de61c9b24440dd7e541e38e351c02239f471c8b24440d731aeb838e351c0bd2bcc8cc8b24440",-71.55029711,41.39668215)
T,_th=uv_transform(ANG)
# stage-5: segment long walls (~0.9 m panels) and offset opening
# planes proud of walls so openings survive painter triangulation
install_panelization(Builder,[True,0.9])
def build():
    s=UVSculptor(PTS,T,_th)
    # u south(-) to north(+), v west(-) to east facade(+). Stage-5 judge fix.
    def gambrel(u0,u1,v0,v1,eave,mid,ridge,inset,uo0=0.3,uo1=0.3):
        # true flaring gambrel: steep lower pitch with eave flare, shallow upper pitch
        # uo0/uo1: roof overhang past each gable end (stage-7: near-flush at the
        # main/ell junction so neither roof plane runs over the other volume)
        vm=(v0+v1)/2
        prof=[(v0-0.38,eave-0.28),(v0+inset,mid),(vm,ridge),(v1-inset,mid),(v1+0.38,eave-0.28)]
        n=max(1,int((u1-u0)/1.5))
        for i in range(n):
            a=u0-uo0+(u1-u0+uo0+uo1)*i/n; b=u0-uo0+(u1-u0+uo0+uo1)*(i+1)/n
            for (va,ha),(vb,hb) in zip(prof,prof[1:]):
                s.B.roof_quad("roof",(s.T(a,va),ha),(s.T(b,va),ha),(s.T(b,vb),hb),(s.T(a,vb),hb))
        end=[(v0,eave),(v0+inset,mid),(vm,ridge),(v1-inset,mid),(v1,eave)]
        for u in (u0,u1):
            for i in range(1,len(end)-1):
                s.B.g.triangle("wall",P(s.T(u,end[0][0]),end[0][1]),
                               P(s.T(u,end[i][0]),end[i][1]),P(s.T(u,end[i+1][0]),end[i+1][1]))
    s.walls(-1.0,9.5,-4.2,4.2,0,4.6); gambrel(-1.0,9.5,-4.2,4.2,4.6,6.6,8.2,1.7,uo0=0.05)
    # Stage-7: 1945 south ell as a clearly separate volume -- eave lowered
    # 4.2->3.9, gambrel break 5.9->5.45, ridge 7.4->6.85 (1.35 m below main
    # ridge), facade set back 0.8->1.15 m behind the main facade plane
    # (v 3.4->3.05; rear wall unchanged), roof near-flush at the junction
    # (uo1=0.05) so the main block's gambrel end wall stands exposed above
    # the ell roof as a visible step. Footprint/GERS/anchor unchanged; the
    # ell stays inside the same merged outline, just read as two volumes.
    s.walls(-9.8,-1.0,-3.6,3.05,0,3.9); gambrel(-9.8,-1.0,-3.6,3.05,3.9,5.45,6.85,1.5,uo1=0.05)
    # junction reveal: dark shadow gap + trim corner boards where ell meets main
    s.box(-1.16,-1.0,2.92,3.18,0,3.9,mat="accent")
    s.box(-1.02,-0.82,4.14,4.34,0,4.6,mat="trim")   # main facade corner board
    s.box(-9.92,-9.72,2.92,3.12,0,3.9,mat="trim")   # ell far corner board
    # west rear ell NOT added: chosen footprint is main+south ell only (see README)
    # 5-bay east facade, centre door with pilasters/fluted caps + 5-light transom
    for u in (0.05,2.15,6.35,8.45):
        s.win(((-1.0,4.2),(9.5,4.2)),(u+1)/10.5,0.95,1.1,3.3)
    s.win(((-1.0,4.2),(9.5,4.2)),(4.25+1)/10.5,1.1,0.3,2.7)
    s.win(((-1.0,4.2),(9.5,4.2)),(4.25+1)/10.5,1.3,2.8,3.25)
    for u in (3.5,5.0):
        s.box(u-0.13,u+0.13,4.2,4.46,0.3,3.3,mat="trim")
        s.box(u-0.2,u+0.2,4.2,4.52,3.05,3.32,mat="trim")
    s.box(3.35,5.15,4.2,4.55,3.32,3.52,mat="trim")
    s.steps(((-1.0,4.2),(9.5,4.2)),(4.25+1)/10.5,w=1.7,top=0.3,n=2)
    # three dormers on east gambrel slope, aligned with facade bays
    for u in (2.15,4.25,6.35):
        s.dormer(u,3.35,"N",4.85,w=1.15,h=1.3,depth=1.35)
    # south ell facade (set-back plane v=3.05): arched opening under shed
    # porch, flanking sash; porch front stays shy of the main facade plane
    s.win(((-9.8,3.05),(-1.0,3.05)),(-5.6+9.8)/8.8,1.5,0.15,2.75,"arch")
    for u in (-8.5,-2.9):
        s.win(((-9.8,3.05),(-1.0,3.05)),(u+9.8)/8.8,0.95,1.1,3.2)
    s.box(-7.7,-3.5,3.05,4.2,2.85,3.06,mat="roof")
    for u in (-7.4,-3.8): s.column(u,4.07,0.3,2.85,r=0.1)
    s.dormer(-5.6,2.3,"N",4.15,w=1.05,h=1.15,depth=1.2)
    # gable ends, rear elevations: regular sash, no blank walls
    for v in (-2.0,1.8):
        s.win(((9.5,-4.2),(9.5,4.2)),(v+4.2)/8.4,0.95,1.1,3.3)
    s.win(((9.5,-4.2),(9.5,4.2)),0.5,0.85,5.0,6.35)
    for v in (-1.8,1.6):
        s.win(((-9.8,3.05),(-9.8,-3.6)),(3.05-v)/6.65,0.95,1.1,3.2)
    s.win(((-9.8,3.05),(-9.8,-3.6)),0.5,0.8,4.55,5.7)
    for u in (0.05,2.15,6.35,8.45):
        s.win(((9.5,-4.2),(-1.0,-4.2)),(9.5-u)/10.5,0.95,1.1,3.3)
    for u in (-8.2,-5.6,-3.0):
        s.win(((-1.0,-3.6),(-9.8,-3.6)),(-1.0-u)/8.8,0.95,1.1,3.2)
    # large centre chimney on ridge, corbelled cap (stepped brick)
    s.chimney(4.25,0,6.6,9.35,w=1.35,mat="accent")
    s.box(3.42,5.08,-0.83,0.83,9.05,9.32,mat="accent")
    s.box(3.55,4.95,-0.7,0.7,9.32,9.52,mat="accent")
    # painted trim cornice; granite/stone foundation (roof-grey)
    s.band(-1.0,9.5,-4.2,4.2,4.32,4.62,mat="trim",off=0.1)
    s.band(-9.8,-1.0,-3.6,3.05,3.62,3.92,mat="trim",off=0.1)  # ell cornice, stepped below main
    s.band(-1.0,9.5,-4.2,4.2,0,0.5,mat="roof",off=0.07)
    s.band(-9.8,-1.0,-3.6,3.05,0,0.45,mat="roof",off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.6m/gambrel top 8.2m 1.5-story gambrel photo; Overture h5.0 rejected as total.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # stage-5: explicit base colours in glTF (wall texture near-white pattern
    # multiplied by WALL factor; trim/accent/roof factors set verbatim)
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=7,
                    texture_from_stage=5,wall_color_from_stage=5)
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    cols={"wall":WALL,"roof":ROOF,"accent":ACCENT,"trim":TRIM}
    for m in d["materials"]:
        if m["name"] in cols:
            m["pbrMetallicRoughness"]["baseColorFactor"]=cols[m["name"]]+[1]
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
