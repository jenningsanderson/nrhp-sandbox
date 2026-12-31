#!/usr/bin/env python3
"""White Horse Tavern (72000032), Newport, Newport County, RI.
Evidence: Large five-bay two-and-one-half-story clapboarded building capped by gambrel roof, stone foundation, corner of Farewell and Marlborough, faces east; central Farewell entrance and Marlborough side entrance each six-panel door with transom, flat pilasters, entablature and pediment; 12/8 sash with moulded sills/caps; two-story shingled salt-box ell at rear north-west; large pilastered brick central chimney. Exterior red-painted clapboard (current tavern appearance).
Match: Top fragment b8fdfa85 19.3/20.7m area30m2 rejected as fragment. Reassigned c78eab47 v2 (stored 14.6/25.4m, area213m2): published coordinates 41.491389,-71.31375 fall inside it, corner plan and substantial five-bay size match; fragment b8fd is separate north/ell piece not in chosen footprint, flagged too-small/provisional.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 108 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import json, sys
from pathlib import Path
REF="72000032"; NAME="White Horse Tavern"; GERS="c78eab47-4f05-436b-8c8b-2ac838cf39c4"
ANG=108; EAVE=6.4; TOTAL=10.0
WALL=[0.52, 0.22, 0.16]; ROOF=[0.50, 0.38, 0.30]; ACCENT=[0.32, 0.35, 0.38]; TRIM=[0.92, 0.89, 0.82]; TEXTURE="clapboard"  # accent = weathered grey shingle/sash
ANCHOR=(-71.31378871, 41.49138177)
FOOTPRINTS=[
 {'gersId': 'c78eab47-4f05-436b-8c8b-2ac838cf39c4', 'version': 2, 'outline': [[-71.3137948, 41.4913463], [-71.3137718, 41.4912938], [-71.3136567, 41.4913222], [-71.3137084, 41.4914398], [-71.3137565, 41.4914279], [-71.3137732, 41.4914658], [-71.313908, 41.4914325], [-71.3138792, 41.4913672], [-71.3138275, 41.4913799], [-71.313811, 41.4913423], [-71.3137948, 41.4913463]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform, P,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("0103000000010000000b000000e9e9c83615d451c05bc1806fe4be44400dda50d614d451c021dd19b7e2be4440f62a8df312d451c03e6656a5e3be4440c09e65cc13d451c0f579d67fe7be4440139a249614d451c0c56b031ce7be44401f1730dc14d451c01e0df159e8be4440fa7c941117d451c084d89942e7be444042b9c89816d451c0de29d31ee5be44407845f0bf15d451c0b4345c89e5be44400188bb7a15d451c01ad2f24de4be4440e9e9c83615d451c05bc1806fe4be4440",-71.31378871,41.49138177)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,1.2])
def build():
    s=UVSculptor(PTS,T,_th)
    s.gable_panel_step=1.2

    s.walls(-8,8,-5,5,0,6.4)
    # strong gambrel: steep lower slope to break at v=+-3.6/8.6, shallow upper to ridge 10.0
    for i in range(14):
        a=-8+16*i/14; b=-8+16*(i+1)/14
        s.B.roof_quad("roof",(s.T(a,-5.35),6.35),(s.T(b,-5.35),6.35),(s.T(b,-3.6),8.6),(s.T(a,-3.6),8.6))
        s.B.roof_quad("roof",(s.T(b,5.35),6.35),(s.T(a,5.35),6.35),(s.T(a,3.6),8.6),(s.T(b,3.6),8.6))
    s.roof_gable(-8,8,-3.6,3.6,8.6,10.0,axis="u",over=0.05)
    for u in (-8,8):  # gambrel end profile walls (no shards/gaps)
        prof=[(-5,6.4),(-3.6,8.6),(0,10.0),(3.6,8.6),(5,6.4)]
        for i in range(1,len(prof)-1):
            s.B.g.triangle("wall",P(s.T(u,prof[0][0]),prof[0][1]),P(s.T(u,prof[i][0]),prof[i][1]),P(s.T(u,prof[i+1][0]),prof[i+1][1]))
    # Rear two-storey SHINGLED SALT-BOX ell (stage-7): dark weathered-shingle
    # accent walls (distinct from brown roof and red clapboard), asymmetric
    # profile -- short steep front slope to an offset ridge at v=3.9, long
    # rear slope down to v=7.5. NOT a symmetric gable. The ell stands beyond
    # the chosen (too-small) footprint; see README label, GERS unchanged.
    s.walls(4.5,10,2.5,7.5,0,5.4,mat="accent")
    for i in range(10):  # panelized salt-box slopes along u
        a=4.3+5.9*i/10; b=4.3+5.9*(i+1)/10
        s.B.roof_quad("roof",(s.T(a,2.25),5.35),(s.T(b,2.25),5.35),(s.T(b,3.9),7.45),(s.T(a,3.9),7.45))
        s.B.roof_quad("roof",(s.T(b,7.75),5.35),(s.T(a,7.75),5.35),(s.T(a,3.9),7.45),(s.T(b,3.9),7.45))
    for u in (4.5,10):  # salt-box end profiles in shingle mat
        prof=[(2.5,5.4),(3.9,7.45),(7.5,5.4)]
        s.B.g.triangle("accent",P(s.T(u,prof[0][0]),prof[0][1]),P(s.T(u,prof[1][0]),prof[1][1]),P(s.T(u,prof[2][0]),prof[2][1]))
    for h in (1.0,1.9,2.8,3.7,4.6):  # shingle-course shadow lines, proud
        s.band(4.5,10,2.5,7.5,h,h+0.07,mat="roof",off=0.045)
    s.band(4.5,10,2.5,7.5,0,0.5,mat="trim",off=0.1)
    s.band(4.5,10,2.5,7.5,5.15,5.45,mat="trim",off=0.1)
    for cu,cv in ((4.5,2.5),(4.5,7.5),(10,2.5),(10,7.5)):  # corner boards
        s.box(cu-0.11,cu+0.11,cv-0.11,cv+0.11,0.5,5.4,mat="trim")
    # --- identity/openings ---
    for u in (-6.2,-3.1,3.1,6.2):
        s.win(((-8,-5),(8,-5)),(u+8)/16,1.1,1.15,3.25)
        s.win(((-8,-5),(8,-5)),(u+8)/16,1.1,3.95,5.95)
    s.win(((-8,-5),(8,-5)),0.5,1.2,0.2,3.0,"door",mat="trim")
    s.box(-1.25,1.25,-5.5,-5.05,3.15,3.45,mat="trim")
    s.pyramid(0,-5.28,1.35,0.3,3.45,4.0,mat="trim")
    for v in (-2.5,0.5,3.2):
        s.win(((-8,5),(-8,-5)),(5-v)/10,1.05,1.15,3.25)
        s.win(((-8,5),(-8,-5)),(5-v)/10,1.05,3.95,5.95)
    s.win(((-8,5),(-8,-5)),0.5,1.15,0.2,3.0,"door",mat="trim")
    s.box(-8.5,-8.05,-1.25,1.25,3.15,3.45,mat="trim")
    for u in (-6,-3,0,3,6):
        s.win(((8,5),(-8,5)),(8-u)/16,1.05,1.15,3.25)
        s.win(((8,5),(-8,5)),(8-u)/16,1.05,3.95,5.95)
    for u in (5.8,7.4,9.0):
        s.win(((4.5,7.5),(10,7.5)),(u-4.5)/5.5,0.8,1.2,2.9)
        s.win(((4.5,7.5),(10,7.5)),(u-4.5)/5.5,0.8,3.7,5.0)
        s.win(((10,2.5),(4.5,2.5)),(10-u)/5.5,0.8,1.2,2.9)
        s.win(((10,2.5),(4.5,2.5)),(10-u)/5.5,0.8,3.7,5.0)
    for v in (3.8,6.2):
        s.win(((10,2.5),(10,7.5)),(v-2.5)/5,0.8,1.2,2.9)
        s.win(((10,2.5),(10,7.5)),(v-2.5)/5,0.8,3.7,5.0)
    s.box(9.98,10.14,3.48,4.32,5.68,6.82,mat="trim")  # ell attic frame, proud
    s.win(((10,2.5),(10,7.5)),(3.9-2.5)/5,0.7,5.75,6.75)  # ell attic, under offset ridge
    s.win(((10,2.5),(10,7.5)),0.5,1.1,0.2,2.9,"door",mat="trim")
    for v in (-3.2,-0.6,1.8):  # north end fenestration (not blank rear)
        s.win(((8,-5),(8,5)),(v+5)/10,1.0,1.15,3.25)
        s.win(((8,-5),(8,5)),(v+5)/10,1.0,3.95,5.95)
    for v in (-2.5,2.5):  # gambrel end attic windows
        s.win(((-8,-5),(-8,5)),(v+5)/10,0.85,7.0,8.6)
        s.win(((8,5),(8,-5)),(5-v)/10,0.85,7.0,8.6)
    # --- materials/refinement ---
    s.band(-8,8,-5,5,0,0.5,mat="trim",off=0.1)
    s.band(-8,8,-5,5,6.15,6.45,mat="trim",off=0.12)
    s.chimney(0,0,8.8,10.55,w=1.5,mat="wall")  # pilastered RED BRICK stack, distinct from roof/ell
    for du in (-0.85,0.85):
        s.box(du-0.16,du+0.16,-0.82,0.82,9.2,10.45,mat="wall")
        s.box(-0.82,0.82,du-0.16,du+0.16,9.2,10.45,mat="wall")
    s.box(-0.9,0.9,-0.9,0.9,10.5,10.68,mat="trim")  # proper thin cap, no invented dormers
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4m/total 9.8m from documented storeys/form in nomination Section 7 and photos.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=7,
                    texture_from_stage=3,wall_color_from_stage=3)
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    cols={"wall":WALL,"roof":ROOF,"accent":ACCENT,"trim":TRIM}
    for m in d["materials"]:
        if m["name"] in cols:
            m["pbrMetallicRoughness"]["baseColorFactor"]=cols[m["name"]]+[1]
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
