#!/usr/bin/env python3
"""Bank of Oberlin (94001418), 187 S. Penn, Oberlin.
Evidence: NPS nomination Section 7 + Photos viewed (1993 NW views + c.1900 streetscape). c.1886 two-story red brick Italianate, limestone base/sills painted white, pressed-tin arches/stringcourses/cornices/pediments painted white, measures 28 ft N-S x 60 ft E-W, south+east facades, main entrance at 45-degree chamfered SE corner reached by five semicircular limestone steps, double glazed door + transom, pediment/frieze above (once FIRST NATIONAL BANK), cartouche. South facade: four two-part flattened-arch windows grouped in pairs + two doors at grade, eight single arched windows grouped in pairs above, herringbone/sawtooth recessed brick panels, bulls-eyes where arches meet. East facade: one three-panel window + door to second floor, three windows above (pair+single). Cornice enlarged dentils/scalloped half-circles, brackets with antefixes. One-story garage at west end.
MATCH: Chosen GERS score 90.0 point-in-footprint but area 4892.2 m2 / bbox 41x164 m is a MERGED Microsoft-ML strip of the whole Penn Street block - explicitly not the bank alone (bank is 156 m2 by nomination dimensions). No separate bank footprint exists in candidates (next 140.5 m2 at 24.4 m is a different small building west). Identity of the merged footprint as containing the bank is confident (point inside, south end); footprint fit held/merged. Model placed at south end aligned to footprint west edge, documented size, chamfered SE corner. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east, v north (angle 0, footprint axes are cardinal). No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="94001418"; NAME="Bank of Oberlin"; GERS="bfad9078-fc3b-44cf-93bb-40eee696e1d1"
ANG=0.0; EAVE=7.6; TOTAL=8.3
WALL=[0.58, 0.3, 0.24, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.92, 0.9, 0.86, 1]; TEXTURE="brick"
ANCHOR=(-100.529522525,39.81978654375)
FOOTPRINTS=[
 {'gersId': 'bfad9078-fc3b-44cf-93bb-40eee696e1d1', 'version': 4, 'outline': [[-100.5295542, 39.8192216], [-100.5295527, 39.8191605], [-100.5291721, 39.8190631], [-100.5292066, 39.8204604], [-100.5295629, 39.8205516], [-100.5295595, 39.8204122], [-100.5296413, 39.8204111], [-100.5296397, 39.8203472], [-100.5295686, 39.8203483], [-100.5295671, 39.8202885], [-100.5296288, 39.8202876], [-100.5296271, 39.8202178], [-100.5295303, 39.8201931], [-100.5296441, 39.8199307], [-100.529644, 39.8199248], [-100.5295414, 39.8199263], [-100.5296313, 39.8197193], [-100.5294127, 39.8197926], [-100.5294104, 39.8196968], [-100.5293445, 39.8196799], [-100.5296539, 39.8196754], [-100.5296518, 39.819591], [-100.5295607, 39.8195923], [-100.5295591, 39.8195305], [-100.5296503, 39.8195292], [-100.5296481, 39.8194386], [-100.5292352, 39.8194446], [-100.5292342, 39.8194075], [-100.5295962, 39.8194023], [-100.5295949, 39.8193497], [-100.5294501, 39.8193518], [-100.529447, 39.8192231], [-100.5295542, 39.8192216]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000021000000689d4c37e42159c0a116de40dce843408b000231e42159c067d65240dae8434029dda7f4dd2159c021ee450fd7e84340f3f45b85de2159c0e0d4acd804e94340322bca5be42159c01a57b7d507e943405072874de42159c0a51e584403e9434019879fa4e52159c040e31d3b03e94340738ae99de52159c0beae152301e94340447fb273e42159c023ea4f2c01e9434067e2676de42159c07764ac36ffe8434043c13170e52159c03ca81f2fffe84340d2641069e52159c06d4c99e5fce843406e2f0ed3e32159c0d2736616fce843403d015eb0e52159c042be3a7df3e8434073a1f2afe52159c0f596bc4bf3e8434032b89c01e42159c0add05158f3e84340081cae7ae52159c034b3e08fece843409225cee5e12159c05c40c3f6eee84340638a28dce12159c0645122d3ebe8434051f4c0c7e02159c022d85d45ebe84340baac78d9e52159c0f92a9e1febe843401fd1a9d0e52159c0488c9e5be8e84340cdef8f52e42159c0d6468666e8e8434026f3d94be42159c08ac91b60e6e8434043345fcae52159c0fb0e3455e6e84340def824c1e52159c03e0a325de3e8434017f950fdde2159c020f1868fe3e843402f3b1ff9de2159c06e4c4f58e2e843407fc575e7e42159c03362b02ce2e8434038e801e2e42159c063be7273e0e843404b17ac82e22159c099751085e0e84340c87dab75e22159c05a50734ddce84340689d4c37e42159c0a116de40dce84340",-100.529522525,39.81978654375)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1 (fix round): bank shifted +18.7 m east within the merged footprint
    # so the east facade/chamfer (u=26.0) sits on the Penn Street edge (footprint
    # east edge u~27-30 at this latitude; NRHP point u=18.1 now inside the bank),
    # keeping documented 60x28 ft size. Chamfered SE corner retained.
    pts=[(7.7,-62),(23.0,-62),(26.0,-59),(26.0,-53.5),(7.7,-53.5)]
    s.prism(pts,0,EAVE,mat='wall',cap='roof')
    s.box(4.2,7.7,-61.5,-54,0,3.4,mat='wall')  # one-story west garage
    s.box(4.2,7.7,-61.5,-54,3.4,3.7,mat='roof')
    # Stage 2: openings - documented south/east rhythms
    S=((23.0,-62),(7.7,-62)); E=((26.0,-59),(26.0,-53.5)); C=((26.0,-59),(23.0,-62))
    for t in (0.18,0.34,0.62,0.78):
        s.win(S,t,1.5,0.9,3.6,'arch')
    s.win(S,0.48,1.2,0.3,3.4,'door'); s.win(S,0.93,1.2,0.3,3.4,'door')
    for i in range(4):  # eight upper south windows grouped in four documented pairs
        t=0.14+i*0.24; s.win(S,t-0.035,1.0,4.6,7.0,'arch'); s.win(S,t+0.035,1.0,4.6,7.0,'arch')
    s.win(E,0.35,1.8,0.9,3.6,'arch'); s.win(E,0.78,1.1,0.3,3.4,'door')
    for t in (0.22,0.45,0.8):
        s.win(E,t,1.0,4.6,7.0,'arch')
    s.win(C,0.5,1.7,0.5,3.9,'arch'); s.win(C,0.5,1.1,4.7,7.0,'arch')  # chamfer entrance + window above
    # Stage 3: white pressed-tin trim, cornice, steps, cartouche
    s.band(7.7,26.0,-62,-53.5,3.85,4.15,mat='accent',off=0.1)
    s.band(7.7,26.0,-62,-53.5,7.15,7.6,mat='accent',off=0.16)
    s.band(7.7,26.0,-62,-53.5,0.0,0.7,mat='accent',off=0.07)  # painted limestone base
    # Cartouche/pediment ON the chamfer facade (white pressed-tin panel above the
    # chamfer window, per detail photo), not a slab on the roof.
    s.win(C,0.5,1.9,7.05,8.25,'rect',mat='accent')
    s.steps(C,0.5,w=2.6,top=0.55,n=5)  # five limestone entrance steps
    s.brackets(S,7.15,n=6); s.brackets(E,7.15,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 8.3m; see README evidence/heights note.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
