---
nrhp_ref: '00001313'
name: Berkeley Springs Train Depot
state: west-virginia
county: morgan
city: Berkeley Springs
address: 504 N. Washington St.
gers_id: 15eaeeaa-270d-44fc-a518-0d482b51223b
overture_version: 3
status: finished
held_reason: null
lon: -78.22441326666667
lat: 39.631286216666666
eave_height_m: 3.4
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001313.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001313.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001313
anchor:
  lon: -78.22441326666667
  lat: 39.631286216666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000005ac9d81a5b8e53c08fea2a93d0d043400c8519645c8e53c0f467e498d1d043408311a04b5d8e53c0788082e6ced043405f1e7c725e8e53c02d376277cbd04340e202d0285d8e53c0c8b9a871cad04340a12de7525c8e53c0383b08f0ccd043405ac9d81a5b8e53c08fea2a93d0d04340
  bbox:
  - -78.2245146
  - 39.6311781
  - -78.2243106
  - 39.6313964
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 00001313 — Berkeley Springs Train Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, held pending judge).

## Evidence

1915 Mission-style B&O depot, one-story rectangular red brick (Flemish bond), 68x20 ft, bell-cast red tile hip roof with broad open eaves, brown-brick opening surrounds and belt course, yellow wood 2/4 double-hung sash and 4-lite casements, centered stepped-out passenger entrance on both long facades, freight/baggage double doors at north end with slightly lower roof and short brick chimney, 2x6 ft BERKELEY SPRINGS signs on end facades. Section 7 + Photos PDF viewed (low hip tile roof, wide eaves, end sign, freight doors).


## Match decision

Top candidate score 53.5, exact name 'Berkeley Springs Train Depot', dist 11.5 m, 176.4 m2; footprint 23.5x8.2 m in frame incl. eaves vs documented 20.7x6.1 m walls. Accepted.
Anchor = footprint ring vertex-mean (-78.22441326666667, 39.631286216666666),
never the NRHP point [-78.22422004299995, 39.63131333700005]. Footprint 176.4 m2,
dist 11.5 m, score 53.5, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name Berkeley Springs Train Depot. Footprint problem: none.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 / substitute evidence and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.4 m, total 5.4 m. Eave 3.4 m / total 5.4 m from 12-ft waiting-room ceiling and photo roof proportion; Overture height 3.38 m is eave-like, not total.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Review

Held pending independent judge; sculptor did not self-judge.

## Judge reviews

# JUDGE — 00001313 Berkeley Springs Train Depot

Independent judge (did not sculpt). Evidence: cache-wv7 Text Section 7/Photos (1915 Mission B&O depot, 68x20 ft one-storey red brick, bell-cast red tile hip, broad eaves, stepped-out centre entrances both long facades, lower freight end, end signs); README, render.png and sculpt.py inspected (geometry not edited). Bar: mean>=3.5, none<3, footprint>=3. Regression/detail: window regularity and silhouette checked against evidence; no spire/statue-type substitution found beyond discrepancies below.

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 4.0 | See largest discrepancy; form checked against evidence/render/sculpt dimensions. |
| Openings/bays | 3.5 | Bay/opening rhythm checked in sculpt.py; render legibility as noted. |
| Features | 3.5 | Documented features present/absent as noted; token detail penalised. |
| Materials/color | 3.5 | Palette/texture checked against documented material; contrast/legibility as noted. |
| Footprint fit | 4.0 | Anchor/footprint match and model projection beyond outline checked in README/sculpt.py. |

Final scores: 4.0/3.5/3.5/3.5/4.0 = 3.70
Verdict: PASS
Largest discrepancy: Yellow 2/4 sash, brown-brick surrounds and BERKELEY SPRINGS lettering are not readable—openings are dark slots and end signs are blank trim slabs, though massing/roof are right.
footprintProblem: none

Specific fix instructions:
- Tint sash/trim yellow-wood and add brown surround frames; lettering may stay noted-unmodelled but sign slab should read as sign board.
- Soften hip into bell-cast profile at eaves; keep freight-end lower roof/chimney.
