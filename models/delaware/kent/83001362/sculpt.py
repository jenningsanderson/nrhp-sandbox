#!/usr/bin/env python3
"""J. F. Betz House (DE 6, Kenton).
Evidence: Text K-1324: north side Route 6; '3-bay, double-pile, 2-story frame', gable roof pierced by central cross gable, heavy box cornice partial returns dentils brackets, cross-gable narrow 1/1 round-arch window, corner boards as pilasters, 2/2 windows wide architrave/cornice heads, one-bay entrance porch, wide double door five-light transom sidelights, rear wing low hipped roof 6/6 windows. Photos: south facade cross gable+porch, SE view rear wing east with side porch, end chimneys.
MATCH: REASSIGNED to named OSM candidate: top ML 6409938f 227.9m2 score58.9 dist11.1m and neighbours 233e4503/b370ed7f sit in farm complex north of NRHP polygon point; house is on north side of Route 6 with outbuildings behind (north), named 'J. F. Betz House' polygon 181m south toward road, complex outline = main block+center porch+rear wing, fits form. Identity high (name+form+road position).
Frame u at 28 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83001362"; NAME="J. F. Betz House"; GERS="891bdc1a-364d-41e1-bbad-44294b6f0872"
ANG=28; EAVE=6.3; TOTAL=9.9
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.18, 0.2, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-75.67496615454546, 39.28242810909091)
FOOTPRINTS=[
 {'gersId': '891bdc1a-364d-41e1-bbad-44294b6f0872', 'version': 1, 'outline': [[-75.6748815, 39.2824216], [-75.6749627, 39.2825444], [-75.6750485, 39.2825091], [-75.675013, 39.2824486], [-75.6750559, 39.2824319], [-75.675013, 39.28238], [-75.6749808, 39.2823883], [-75.6749674, 39.2823697], [-75.6749063, 39.2823887], [-75.6749171, 39.2824053], [-75.6748815, 39.2824216]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b0000003acb2c4231eb52c08dd7176426a4434045a1c09632eb52c07fd5366a2aa44340b0ad9ffe33eb52c044a9184229a44340fed7b96933eb52c087e6954627a44340335ea91d34eb52c06fec7eba26a44340fed7b96933eb52c0b285200725a44340635babe232eb52c0f3a2c04c25a443406f3777aa32eb52c0cf70b9b024a44340529731aa31eb52c046a11b5025a44340b7007ed731eb52c0c9db5bdb25a443403acb2c4231eb52c08dd7176426a44340",-75.67496615454546,39.28242810909091)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-6.3,6.3,-2.8,4.2,0,0.35,mat='trim')
    s.walls(-6.1,6.1,-2.6,4.0,0,6.3); s.roof_gable(-6.1,6.1,-2.6,4.0,6.3,9.1,axis="u",over=0.4)
    s.walls(-2.5,6.2,4.0,11.1,0,5.4); s.roof_hip(-2.5,6.2,4.0,11.1,5.4,7.6,3.0,over=0.35)
    s.box(-2.6,2.5,-6.2,-2.6,0,0.35,mat='trim')
    # flat entablature porch roof (photo), not a pitched shed: deep dentil
    # frieze slab + thin cap, top just below the second-floor sills
    s.box(-2.8,2.7,-6.4,-2.5,3.45,3.82,mat='trim'); s.box(-2.9,2.8,-6.5,-2.45,3.82,3.94,mat='roof')
def openings(s):
    W=lambda p,q,ts,w,h0,h1,k="rect": [s.win((p,q),t,w,h0,h1,k) for t in ts]
    for cu in (-4.15,4.15): W((cu+1.0,-2.6),(cu-1.0,-2.6),[0.5],1.0,0.9,3.0); W((cu+1.0,-2.6),(cu-1.0,-2.6),[0.5],1.0,3.9,5.9)
    W((0.75,-2.6),(-1.25,-2.6),[0.5],1.0,3.9,5.9)
    W((6.1,-2.6),(-6.1,-2.6),[0.52],1.7,0.35,3.0,"door")
    W((6.1,-2.6),(6.1,11.1),[0.18,0.45,0.72,0.92],0.9,0.9,2.8); W((6.1,-2.6),(6.1,11.1),[0.18,0.45,0.72],0.9,3.9,5.7)
    W((-6.1,4.0),(-6.1,-2.6),[0.3,0.7],0.9,0.9,2.8); W((-6.1,4.0),(-6.1,-2.6),[0.3,0.7],0.9,3.9,5.9)
    W((-2.5,11.1),(6.2,11.1),[0.3,0.7],0.9,0.9,2.7); W((-2.5,11.1),(-2.5,4.0),[0.4,0.75],0.85,0.9,2.7)
def refine(s):
    s.band(-6.1,6.1,-2.6,4.0,5.95,6.3,mat='trim',off=0.1); s.band(-2.5,6.2,4.0,11.1,5.1,5.4,mat='trim',off=0.09)
    s.brackets(((6.1,-2.65),(-6.1,-2.65)),5.95,n=12)
    # true ridge-piercing central cross gable (photo/text), flush with the
    # south facade: triangular gable wall at v=-2.6, roof planes rising to a
    # ridge at u=-0.25 running back through the main ridge (v=0.7)
    s.B.g.triangle('wall',P(s.T(-2.25,-2.62),6.3),P(s.T(1.75,-2.62),6.3),P(s.T(-0.25,-2.62),9.3))
    s.B.roof_quad('roof',(s.T(-2.45,-2.95),6.25),(s.T(-2.45,0.95),6.25),(s.T(-0.25,0.95),9.35),(s.T(-0.25,-2.95),9.35))
    s.B.roof_quad('roof',(s.T(1.95,0.95),6.25),(s.T(1.95,-2.95),6.25),(s.T(-0.25,-2.95),9.35),(s.T(-0.25,0.95),9.35))
    s.win(((0.55,-2.68),(-1.05,-2.68)),0.5,0.6,7.15,8.2,"arch")
    s.brackets(((2.5,-6.38),(-2.6,-6.38)),3.45,n=11)  # porch dentils
    for u in (-2.6,-1.2,0.7,2.5): s.column(u,-6.0,0.35,3.45,0.09)
    s.steps(((6.1,-6.2),(-6.1,-6.2)),0.52,w=2.0,top=0.35,n=2)
    s.chimney(-5.2,-0.1,7.8,9.9,w=0.85,mat='wall'); s.chimney(5.2,-0.1,7.8,9.9,w=0.85,mat='wall')
    s.chimney(4.6,9.6,6.4,8.3,w=0.7,mat='wall')
    for u in (-6.1,6.1): s.box(u-0.14,u+0.14,-2.74,-2.46,0,6.3,mat='trim')

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.3/ridge 9.1m, chimneys 9.9m from Photos proportions (2-story+cross gable); no Overture height on named candidate.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
