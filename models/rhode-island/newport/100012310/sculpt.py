#!/usr/bin/env python3
"""John Bliss House (100012310), Newport, Newport County, RI.
Evidence: ca.1680-1715 stone-ender, 2.5-story four-bay-wide two-bay-deep, '29 feet (north to south) by 30 feet (east to west)', side-gambrel asphalt roof, painted clapboard west facade, unpainted shingles south/east, north stone-end chimney mass with beehive oven, large T-shaped brick stack above gambrel peak, raised fieldstone foundation, main entrance northernmost west bay with Doric pilasters/segmental pediment/5-light transom, 12-over-12 sash, small east rear addition.
Match: Chosen e85d4a6e v2 score90 point-in-footprint area83.0m2; documented 8.8x9.1m plan inset in footprint.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 8 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials, stage-5 judge fixes, stage-7 re-judge fixes (candidate)."""
import json, sys
from pathlib import Path
REF="100012310"; NAME="John Bliss House"; GERS="e85d4a6e-b4bf-4b9c-a6be-9beb188350fe"
ANG=8; EAVE=5.4; TOTAL=8.6
WALL=[0.92,0.90,0.84]; ROOF=[0.21,0.20,0.19]; ACCENT=[0.48,0.29,0.23]; TRIM=[0.64,0.59,0.50]; TEXTURE="clapboard"
ANCHOR=(-71.30200183, 41.49974383)
FOOTPRINTS=[
 {'gersId': 'e85d4a6e-b4bf-4b9c-a6be-9beb188350fe', 'version': 2, 'outline': [[-71.3019493, 41.4997844], [-71.3020887, 41.4997701], [-71.3020743, 41.4996916], [-71.3019721, 41.4997021], [-71.3019819, 41.4997555], [-71.3019447, 41.4997593], [-71.3019493, 41.4997844]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform, P,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("010300000001000000070000003523282353d351c087866aeff8bf44406fbfd76b55d351c063827577f8bf444093dd712f55d351c0ff0af4e4f5bf44407c73c98253d351c00b9f083df6bf4440f91ee4ab53d351c0813ffcfcf7bf4440d6ecdc0f53d351c099afdc1cf8bf44403523282353d351c087866aeff8bf4440",-71.30200183,41.49974383)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,0.9])
def build():
    s=UVSculptor(PTS,T,_th, gable_panel_step=1.4)

    # u east (rear), v north (stone end)
    # white clapboard west, weathered shingle south/east, stone north end
    s.seg((-4.6,4.4),(-4.6,-4.4),0.5,5.4,"wall"); s.seg((4.6,-4.4),(4.6,4.4),0.5,5.4,"trim")
    s.seg((-4.6,-4.4),(4.6,-4.4),0.5,5.4,"trim"); s.seg((4.6,4.4),(-4.6,4.4),0.5,5.4,"trim")
    # single side-gambrel prism, panelized along ridge (v)
    _prof=[(-4.9,5.35),(-3.0,7.3),(0,8.55),(3.0,7.3),(4.9,5.35)]
    for i in range(len(_prof)-1):
        (u0,h0),(u1,h1)=_prof[i],_prof[i+1]
        for k in range(7):
            va=-4.58+9.16*k/7; vb=-4.58+9.16*(k+1)/7
            s.B.roof_quad("roof",(s.T(u0,va),h0),(s.T(u0,vb),h0),(s.T(u1,vb),h1),(s.T(u1,va),h1))
    for vv,mm in ((-4.42,"trim"),(4.42,"trim")):  # true gambrel end profiles + bargeboards
        _ep=[(-4.6,5.4),(-3.0,7.3),(0,8.55),(3.0,7.3),(4.6,5.4)]
        for i in range(len(_ep)-1):
            s.B.g.triangle(mm,P(s.T(0,vv),5.4),P(s.T(_ep[i][0],vv),_ep[i][1]),P(s.T(_ep[i+1][0],vv),_ep[i+1][1]))
            (ua,ha),(ub,hb)=_ep[i],_ep[i+1]; vo=vv+(0.1 if vv>0 else -0.1)
            s.B.g.quad("wall",P(s.T(ua,vo),ha-0.14),P(s.T(ub,vo),hb-0.14),P(s.T(ub,vo),hb+0.05),P(s.T(ua,vo),ha+0.05),u=3,v=1)
    s.walls(4.6,7.0,1.2,4.2,0.4,2.9,mat="trim"); s.roof_gable(4.6,7.0,1.2,4.2,2.9,4.0,axis="u",over=0.2)
    # ==IDENT==
    # stone end narrower than house, shingle flanks proud either side
    s.box(-3.15,3.15,3.4,4.78,0,6.4,mat="trim"); s.box(-2.5,2.5,3.4,4.84,6.4,7.35,mat="trim")
    for uu in (-3.95,3.95):  # shingle flank panels + corner boards
        s.box(uu-0.68,uu+0.68,4.38,4.62,0.5,5.4,mat="trim")
        s.box(uu-0.72,uu-0.52,4.55,4.72,0.5,5.4,mat="wall"); s.box(uu+0.52,uu+0.72,4.55,4.72,0.5,5.4,mat="wall")
    for hh in (1.1,2.2,3.3,4.4,5.5):  # stone coursing across chimney mass
        s.box(-3.18,3.18,4.72,4.84,hh,hh+0.08,mat="accent")
    for uu in (-3.15,3.15):
        for k in range(4): s.box(uu-0.3,uu+0.3,4.6,4.9,0.7+k*1.45,1.35+k*1.45,mat="wall")  # quoins
    s.cyl(2.8,5.0,1.05,0.3,2.1,mat="trim",seg=12); s.cone(2.8,5.0,1.1,2.1,2.9,mat="trim",seg=12)
    s.win(((1.9,5.55),(3.7,5.55)),0.5,0.8,0.6,1.7,"arch",mat="roof")
    for v in (-3.3,-1.1,1.1):
        s.win(((-4.6,4.4),(-4.6,-4.4)),(4.4-v)/8.8,0.95,1.5,3.2,mat="roof")
        s.win(((-4.6,4.4),(-4.6,-4.4)),(4.4-v)/8.8,0.95,3.9,5.25,mat="roof")
    s.win(((-4.6,4.4),(-4.6,-4.4)),(4.4-3.3)/8.8,0.95,3.9,5.25,mat="roof")
    s.win(((-4.6,4.4),(-4.6,-4.4)),(4.4-3.3)/8.8,1.15,0.7,3.2,"door",mat="roof")
    for vv in (2.62,3.98): s.box(-4.85,-4.55,vv-0.14,vv+0.14,0.65,3.3,mat="wall")  # Doric pilasters
    for k in range(7):
        vv=2.55+1.5*(k+0.5)/7; hh=3.55+0.38*(1-((k-3)/3.5)**2); s.box(-4.9,-4.55,vv-0.13,vv+0.13,hh,hh+0.22,mat="wall")
    s.win(((-4.6,4.4),(-4.6,-4.4)),(4.4-3.3)/8.8,1.25,3.28,3.62,mat="roof")  # 5-light transom
    s.steps(((-4.6,4.4),(-4.6,-4.4)),(4.4-3.3)/8.8,w=1.6,top=0.7,n=3)
    for u in (-2.3,2.3):
        s.win(((-4.6,-4.4),(4.6,-4.4)),(u+4.6)/9.2,0.95,1.5,3.2,mat="roof")
        s.win(((4.6,4.4),(-4.6,4.4)),(4.6-u)/9.2,0.8,3.9,5.1,mat="roof")
    for v in (-2.2,0.2):
        s.win(((4.6,-4.4),(4.6,4.4)),(v+4.4)/8.8,0.95,1.5,3.2,mat="roof")
        s.win(((4.6,-4.4),(4.6,4.4)),(v+4.4)/8.8,0.95,3.9,5.25,mat="roof")
    # large T-plan brick stack at documented scale, cap proud of peak
    s.box(-0.88,0.88,2.35,4.35,6.5,8.78,mat="accent"); s.box(-1.4,1.4,3.05,3.95,7.3,8.78,mat="accent")
    s.box(-1.5,1.5,2.95,4.05,8.62,8.86,mat="trim")
    s.win(((7.0,1.2),(7.0,4.2)),0.5,0.85,1.1,2.5,mat="roof")  # east addition fenestrated
    s.win(((4.6,1.2),(7.0,1.2)),0.5,0.85,1.1,2.5,mat="roof")
    # ==MAT==
    s.band(-4.6,4.6,-4.4,4.4,0,0.55,mat="trim",off=0.15)
    s.band(-4.6,4.6,-4.4,4.4,5.2,5.45,mat="wall",off=0.12)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.4m/total 8.6m from documented stories/form; see README.',photo_credit="NRHP nomination Text/Photos (see README)")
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
