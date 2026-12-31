---
nrhp_ref: '79000642'
name: Fenwick Island Lighthouse Station
state: delaware
county: sussex
city: Fenwick Island
address: Off DE 54
gers_id: 1c595ed0-6ff2-42af-b4ee-08858183a7e5
overture_version: 2
status: finished
lon: -75.05494918947369
lat: 38.451361626315794
eave_height_m: 22.9
total_height_m: 25.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000642.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000642.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000642
anchor:
  lon: -75.05494918947369
  lat: 38.451361626315794
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000140000005d52b5dd84c352c02a5ec026c639434039d8f6d184c352c09542c5ddc5394340fe0461b884c352c06562049ec53943406917789384c352c0adfa5c6dc5394340ce0d976684c352c07d48ae51c5394340e0055b3684c352c0958a7c4dc53943401c7dcc0784c352c089809e61c5394340755204dd83c352c0eee9ea8ec5394340bd0166be83c352c0474959d0c539434010e9b7af83c352c059e25c1ec63943409987a7b283c352c0be79bb6fc63943408d7dc9c683c352c07d1464bac63943402e8c99e983c352c0c436f3f5c639434028b5bc1784c352c0ede3b21bc73943409f5be84a84c352c0115e7127c73943404ba2a87d84c352c07066aa16c739434092ad2ea784c352c047b9eaf0c6394340aa1d0fc784c352c0bed5dfb7c6394340759483d984c352c07db83f72c63943405d52b5dd84c352c02a5ec026c6394340
  bbox:
  - -75.0549845
  - 38.4513337
  - -75.0549125
  - 38.4513902
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 4.4
  scores_massing_openings_features_materials_footprint:
  - 4.5
  - 4.0
  - 4.0
  - 4.5
  - 5.0
  footprint_fit: 5.0
  held_reason: null
  sculptor_agent: 32aa2aba-c63d-415a-9137-d496c17638be
  judge_agent: a8b2750a-467a-411f-8e49-3453b373564c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79000642 — Fenwick Island Lighthouse Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Text Sec.7: 'brick, conical-type tower 84 feet, 5 inches in height from the base of the tower to the ventilator ball'; 'about 19 feet, 7 inches in diameter at the ground'; stone base 'about 3 feet above the ground, forming a water table'; 'entrance... through a door in the south wall'; 'five windows at various levels... six-over-six... black-painted trim'; gallery and lantern 'polygonal in plan and 10-sided', painted black; tower white-painted brick. Photos 2,6 show full tower; keeper's houses in photos are separate buildings, not modelled.

Match decision: Top candidate chosen: GERS 1c595ed0-6ff2-42af-b4ee-08858183a7e5 v2, score 50.7, dist 10.9 m, area 30.2 m2, name 'Fenwick Island Lighthouse'. Station complex (2 keeper houses, barn, generator shed) has separate candidate footprints and is not modelled; matched building is the tower only. Anchor unverified.
Identity confidence: confident — exact Overture name, circular 30 m2 footprint = tower diameter in text.
NRHP point [-75.05485234899999, 38.45146370600003] (never the anchor). Anchor = footprint ring
vertex-mean (-75.05494918947369, 38.451361626315794), unverified. No Mapillary used;
NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: brick palette, trim bands, and documented
   features (see sculpt.py); lettering/signage not modelled.

Heights: eave 22.9 m, total 25.7 m. Text dimensions: 84 ft 5 in (25.73 m) base to ventilator ball; brick portion about 75 ft (22.9 m); diameter 19 ft 7 in (5.97 m) at ground. Overture height 2.69 m ignored (tower).
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring. Render checked against nomination
photos; obvious errors fixed before stage-3.

## Judge reviews

# Judge review — 79000642

Final scores: 4.5/4.0/4.0/4.5/5.0 = 4.4
Verdict: PASS
Largest discrepancy: Keeper's houses/barn of the station complex are not modelled (tower only); window spiral positions are approximate.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps). Pass bar: mean >=3.5, none <3, footprint >=3. Independent judge (did not sculpt); candidate.gltf rendered with pipeline/render_gltf_png.py and compared with nomination text/photos in cache-S2*.

Massing/roof: tapered conical white tower to documented 84'5in with 10-sided black gallery, lantern, cone roof and ventilator ball matches Photos 2/6 silhouette. Openings: south door and five windows at varied levels as text, though flat and spiral placement unverified. Features: gallery railing, stone water table and door step present. Materials: white-painted brick with black trim correct. Footprint: circular 30.2m2 outline equals documented 19'7in diameter.

Identity: confident — exact Overture name 'Fenwick Island Lighthouse', circular footprint matching text diameter; matched building is the tower, keeper houses are separate footprints.
