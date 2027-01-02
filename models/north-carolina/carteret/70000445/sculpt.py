#!/usr/bin/env python3
"""Fort Macon (70000445), Bogue Point, on Fort Macon Rd., 4 mi. E of Atlantic Beach, Atlantic Beach.
Evidence: 1834 Third System coastal fort: irregular pentagon of locally manufactured brick/stone, 26 vaulted casemates around central parade ground, outer walls average 4.5 ft thick and ~24 ft (7.3 m) high, perimeter ditch/moat with bridges NE/SE, terreplein/roof over casemates reached by two stone stairways, designed for 51 seacoast cannon, sunken profile. NPS PDFs not digitized; SAH Archipedia + NCpedia/state-park text extracts used (cited); no photos viewed. COMPLEX: footprint is the whole fort citadel (2,556 m2), modelled as outer+inner casemate ring with open parade; ditch/covertway/earthwork outside footprint not modelled.
MATCH: score 61.2, dist 3.8 m, name-sim 1.00 'Fort Macon', area 2556.3 m2 irregular pentagon; Coastal Education Center (2167 m2, 140 m) rejected by name. Identity certain; complexity flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg, W=64.1m D=92.6m.
No procedural generator; explicit dimensions from evidence above; heights inferred from storey count/form unless noted."""
import math, struct, sys
from pathlib import Path
REF="70000445"; NAME='Fort Macon'; GERS="64c4a622-55c8-4e1e-a062-327a436b9764"
ANG=0; EAVE=7.3; TOTAL=7.3; W=64.1; D=92.6
WALL=[0.55, 0.36, 0.3, 1]; ROOF=[0.45, 0.42, 0.38, 1]; ACCENT=[0.3, 0.28, 0.26, 1]; TEXTURE="brick"
ANCHOR=(-76.67881868,34.69620597)
FOOTPRINTS=[
 {'gersId': '64c4a622-55c8-4e1e-a062-327a436b9764', 'version': 2, 'outline': [[-76.6785949, 34.6964035], [-76.6786242, 34.6964307], [-76.6787775, 34.6965002], [-76.6788266, 34.6965121], [-76.6788274, 34.6965209], [-76.6789688, 34.6965804], [-76.6792371, 34.6961597], [-76.6792531, 34.6960953], [-76.6792214, 34.69603], [-76.6788332, 34.6957428], [-76.678727, 34.6958375], [-76.6786937, 34.6958685], [-76.6785656, 34.6959878], [-76.6785531, 34.6960468], [-76.6785766, 34.6963734], [-76.6785949, 34.6964035]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
WKB="01030000000200000010000000dfae4d196e2b53c0f4a8f8bf235941408c5132946e2b53c0173724a424594140aef02e17712b53c0285426eb26594140e9a91fe5712b53c05762f94e275941403da87ae8712b53c0813dcb982759414048c08d39742b53c06e84ea8b29594140b6aee29e782b53c08725d4c21b594140398dfee1782b53c01d339aa61959414093ef085d782b53c07784d38217594140195cce00722b53c0b7369e190e59414061fa5e43702b53c04bea0434115941401460b3b76f2b53c086e8103812594140330c699e6d2b53c01eb5d320165941405d46fb696d2b53c0233ec10f185941402d358ccc6d2b53c0f46679c322594140dfae4d196e2b53c0f4a8f8bf2359414009000000d39e37ba6f2b53c0717fe48c17594140610b30e2712b53c0676d09af13594140174dc2e0752b53c0a6ba8097195941401d80c3fa752b53c075d487e41a5941405a5fc9fa722b53c053697a3f2459414002c41330702b53c0d70b4ff921594140d3cc49de6f2b53c031cd19f620594140205388916f2b53c0118b187618594140d39e37ba6f2b53c0717fe48c17594140"
PTS=footprint_from_wkb(WKB,-76.67881868,34.69620597)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def _rings(wkb_hex, lon0, lat0):
    """Both footprint rings (outer, courtyard hole) in metres about anchor.
    footprint_from_wkb returns only the last ring, so parse the embedded
    WKB here to root the inner casemate ring in the actual hole geometry."""
    raw = bytes.fromhex(wkb_hex); off = 5
    nr = struct.unpack_from("<I", raw, off)[0]; off += 4; rings = []
    for _ in range(nr):
        n = struct.unpack_from("<I", raw, off)[0]; off += 4
        rings.append([struct.unpack_from("<dd", raw, off + i * 16) for i in range(n)])
        off += n * 16
    kx = 111320 * math.cos(math.radians(lat0))
    return [[(round((lon - lon0) * kx, 2), round((lat - lat0) * 110540, 2))
             for lon, lat in ring[:-1]] for ring in rings]

def _resample(ring, n):
    """n points evenly by arc length from the ring's northernmost vertex,
    normalised to counter-clockwise so outer/hole samples correspond."""
    area = sum(ring[i][0] * ring[(i + 1) % len(ring)][1]
               - ring[(i + 1) % len(ring)][0] * ring[i][1] for i in range(len(ring)))
    if area < 0: ring = ring[::-1]
    k = max(range(len(ring)), key=lambda i: ring[i][1])
    ring = ring[k:] + ring[:k]
    seg = [math.hypot(ring[(i + 1) % len(ring)][0] - ring[i][0],
                      ring[(i + 1) % len(ring)][1] - ring[i][1]) for i in range(len(ring))]
    total = sum(seg); out = []; d = 0.0; i = 0
    for j in range(n):
        target = total * j / n
        while d + seg[i] < target:
            d += seg[i]; i = (i + 1) % len(ring)
        t = (target - d) / seg[i] if seg[i] else 0.0
        a, b = ring[i], ring[(i + 1) % len(ring)]
        out.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t))
    return out

def build():
    s = UVSculptor(PTS, T, _th)
    # Outer pentagon wall from footprint outer ring; inner casemate ring is
    # the footprint's actual courtyard hole (not a scaled copy). Inner wall
    # offset 0.2 m into the casemate mass so the arches sit on its parade face.
    outer, inner = _rings(WKB, ANCHOR[0], ANCHOR[1])
    for i in range(len(outer)):
        s.seg(outer[i], outer[(i + 1) % len(outer)], 0, 7.3, mat='wall')
    for i in range(len(inner)):
        s.seg(inner[(i + 1) % len(inner)], inner[i], 0, 7.3, mat='wall', off=0.2)
    # Exactly the documented 26 vaulted casemates, distributed over the five
    # long hole edges in proportion to their lengths (chamfer edges get none):
    # 17.8/29.9/35.7/17.4/28.7 m -> 4/6/7/3/6 = 26.
    counts = [4, 6, 0, 7, 3, 0, 6, 0]
    assert sum(counts) == 26
    for i in range(len(inner)):
        a, b = inner[i], inner[(i + 1) % len(inner)]
        for k in range(counts[i]):
            s.win((b, a), (k + 0.5) / counts[i], 1.7, 0.2, 3.6, 'arch')
    # Flat terreplein ring cap between outer wall and hole at parapet height
    # 7.3 m (= total height; no flagpole or gun blocks above the parapet --
    # neither is in the cited evidence, and the fort profile is sunken/low).
    ro, ri = _resample(outer, 72), _resample(inner, 72)
    for i in range(72):
        s.B.roof_quad('roof', (list(ro[i]), 7.3), (list(ro[(i + 1) % 72]), 7.3),
                      (list(ri[(i + 1) % 72]), 7.3), (list(ri[i]), 7.3))
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.3m/total 7.3m inferred from documented storey count and form; Overture height None not directly used.",photo_credit="see README evidence")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
