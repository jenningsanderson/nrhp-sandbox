#!/usr/bin/env python3
"""Roseau Memorial Arena (100011014), 321 2nd Avenue NW, Roseau.
Evidence: 1949 hockey arena (1955 warming-house addition east, 1989 west extension): rink block rectangular 123ft wide, 216ft originally / 256ft now, single-story barrel vault on 35ft-high pine glulam arches with pine purlin decking, concrete buttress foundations 8ft apart, 5ft concrete curtain wall, steel-panel end walls (west end: double door south, rollup door centre, single door north, two vents), north/south elevations with two double-entry doors each and brown rusticated-block knee wall; warming house roughly 50x100ft, two stories, painted concrete block with rusticated knee wall, wood-framed steel-clad front-gabled roof (mid-1980s), ventilation opening and 'Roseau Memorial Arena' metal-letter signage in gable, four glass-block windows second floor, paired metal entry doors via concrete steps with shallow gabled portico, two square glass-block windows south. NPS PDFs not digitized (placeholder PNG); Minnesota SHPO nomination form read via mn.gov.
MATCH: Score 110.0 point-in-footprint, name 'Memorial Arena', area 3233.6m2. Not merged with the North Rink: that is the separate candidate immediately north (3256.8m2, score 7.9). Main rectangle 77.4x38.9m matches the documented 256x123ft (78x37.5m) rink block; the northeast tab (14.1x14.4m) is modelled as the two-story warming-house/entrance block, though the nomination gives the warming house as 50x100ft on the east side, so the tab likely also absorbs the 1965 north lobby/connectors - footprint-shape flag. Anchor = footprint ring vertex-mean, never the NRHP point.
Frame: u at 0deg from east, bounds u -64.8..26.7, v -31.1..17.8 (m about anchor).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100011014"; NAME="Roseau Memorial Arena"; GERS="72ddd75b-7d79-48e2-beda-8de05a06535e"
ANG=0; EAVE=1.5; TOTAL=10.7; U0,U1,V0,V1=-64.8,26.7,-31.1,17.8
WALL=[0.62, 0.6, 0.56, 1]; ROOF=[0.45, 0.46, 0.48, 1]; ACCENT=[0.3, 0.28, 0.26, 1]; TEXTURE="stucco"
ANCHOR=(-95.7641862,48.8491194)
FOOTPRINTS=[
 {'gersId': '72ddd75b-7d79-48e2-beda-8de05a06535e', 'version': 1, 'outline': [[-95.7638223, 48.8491505], [-95.7638214, 48.8492802], [-95.7640212, 48.8492808], [-95.7640219, 48.8491891], [-95.7650686, 48.8491922], [-95.7650711, 48.8488416], [-95.7640144, 48.8488383], [-95.7640122, 48.8491511], [-95.7638223, 48.8491505]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000279ded76e2f057c0e770adf6b06c4840093f2773e2f057c0f711ae36b56c4840d8dc2cb9e5f057c0748fb63bb56c4840617b1cbce5f057c0514f7a3ab26c4840940c4ae2f6f057c057827b54b26c48405867c6ecf6f057c0febd6fd7a66c4840136ba79ce5f057c0ce0bc1bba66c4840ae2f6d93e5f057c064eeb5fbb06c4840279ded76e2f057c0e770adf6b06c4840",-95.7641862,48.8491194)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-64.8,12.6,-31.1,8.1,0,1.5)  # rink knee/curtain walls
    import math as _m
    for i in range(16):  # segmented barrel vault across the 39.2m span, 35ft crown
        v0=-31.1+39.2*i/16; v1=-31.1+39.2*(i+1)/16
        h=lambda v: 1.5+9.2*_m.sqrt(max(0.0,1-((v+11.5)/19.6)**2))
        s.B.roof_quad('roof',(s.T(-64.8,v0),h(v0)),(s.T(12.6,v0),h(v0)),(s.T(12.6,v1),h(v1)),(s.T(-64.8,v1),h(v1)))
    for i in range(13):  # stepped arched end walls, west and east
        v0=-31.1+39.2*i/13; v1=-31.1+39.2*(i+1)/13; vc=(v0+v1)/2
        hh=1.5+9.2*_m.sqrt(max(0.0,1-((vc+11.5)/19.6)**2))
        s.box(-65.0,-64.6,v0,v1,0,hh,mat='wall'); s.box(12.4,12.8,v0,v1,0,hh,mat='wall')
    s.walls(12.6,26.7,3.4,17.8,0,6.5)  # warming-house/entrance block (NE tab)
    s.roof_gable(12.6,26.7,3.4,17.8,6.5,8.6,axis='u',over=0.3,gable='accent')

    SF=((12.6,-31.1),(-64.8,-31.1)); NF=((-64.8,8.1),(12.6,8.1))
    for seg in (SF,NF):
        for t in (0.35,0.65): s.win(seg,t,2.2,0.1,2.6,'door')  # double-entry doors
    WF=((-64.8,8.1),(-64.8,-31.1))
    s.win(WF,0.18,2.2,0.1,2.6,'door'); s.win(WF,0.5,3.6,0.1,3.4,'door'); s.win(WF,0.82,1.1,0.1,2.4,'door')
    for t in (0.35,0.68): s.win(WF,t,1.6,4.6,6.0)  # west vents
    EF=((26.7,3.4),(26.7,17.8))
    for t in (0.22,0.42,0.62,0.82): s.win(EF,t,1.3,4.4,5.9)  # glass-block windows
    s.win(EF,0.5,2.0,0.5,3.0,'door')  # paired entry doors
    s.win(EF,0.5,1.2,7.0,8.0)  # gable ventilation opening
    S2=((26.7,3.4),(12.6,3.4))
    for t in (0.35,0.7): s.win(S2,t,1.3,4.2,5.7)  # south glass-block windows
    s.win(S2,0.88,1.1,0.1,2.4,'door')

    s.band(-64.8,12.6,-31.1,8.1,0,0.95,mat='accent',off=0.1)  # rusticated knee wall
    s.band(12.6,26.7,3.4,17.8,0,0.95,mat='accent',off=0.1)
    s.box(26.7,27.9,8.2,13.0,3.25,3.5,mat='accent')  # entrance portico slab
    s.box(26.62,26.85,5.2,16.0,6.05,6.55,mat='accent')  # arena sign band, lettering not modelled
    s.steps(((26.7,3.4),(26.7,17.8)),0.5,w=3.0,top=0.5,n=3)
    for i in range(10):  # buttress rhythm on south curtain wall
        u=-60+i*7.6; s.box(u-0.35,u+0.35,-31.55,-31.05,0,1.6,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 1.5m/total 10.7m from nomination form, documented dimensions and photo proportion.",photo_credit="Minnesota SHPO nomination form (mn.gov)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
