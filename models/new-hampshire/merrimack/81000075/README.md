---
nrhp_ref: 81000075
name: White Farm
state: new-hampshire
county: merrimack
city: Concord
address: 144 Clinton St.
gers_id: c39bb7ff-2e84-4df4-81b2-dbf180628420
overture_version: 2
status: held
lon: -71.55908941999999
lat: 43.18693506
eave_height_m: 6.4
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000075.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000075.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000075
sculpt: sculpt.py
anchor:
  lon: -71.55908941999999
  lat: 43.18693506
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000f5ac5a88c4e351c0d3f71a82e3974540f6b52e35c2e351c09c340d8ae6974540d65cc9e9c6e351c0f71e2e39ee974540d0d03fc1c5e351c0fc1de5bbef974540f9b94670c8e351c0b9ee9c1cf4974540e63114c1c9e351c0a889e365f2974540ec7882b3cae351c07d04fef0f39745409169c8d3cde351c0d3cc49deef974540fecf0605cae351c083e6cea7e99745406feaa80fc9e351c0704793e6ea974540f5ac5a88c4e351c0d3f71a82e3974540
  bbox:
  - -71.5594377
  - 43.1866305
  - -71.5587285
  - 43.1871372
publishable: false
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity_held (merrimack-2 complex merged outline barn only):
  only barn modelled from merged complex footprint, 1846 residence and other contributing
  buildings omitted, footprint fit 2 (JUDGE stage-5 re-judge)'
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality
    noted, iteration continues; identity_held (merrimack-2 complex merged outline
    barn only): only barn modelled from merged complex footprint, 1846 residence and
    other contributing buildings omitted, footprint fit 2 (JUDGE stage-5 re-judge)'
  sculptor_agent: c2fc7c91-0eed-4a44-ac20-2f3e8b979c73
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 81000075 — White Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

White Farm complex (9 contributing buildings): modelled building is the named matched footprint, the original timber-framed barn 57x195ft with sheet-metal roof, Eastlake cupola with wood-slat ventilators, intersecting transverse gables, finial and silo, behind the 1846 Greek Revival residence (144 Clinton St, 2.5-storey gable-front, inset porch, longitudinal+transverse ells; Photo 1 residence viewed, residence/garages/manager houses in complex not modelled).

## Match decision

confident for barn footprint, complex flagged: score 55.0, name 'White Farm', polygon-overlap 1.00, area 1264m2, 61.9m long vs documented barn 195ft/59.4m; outline widened by merged silo/garage masses, barn modelled 57m x 15.5m within it, silo as cylinder. Residence candidates (116m2 etc, polygon-overlap only) not the named matched footprint. Chosen GERS `c39bb7ff-2e84-4df4-81b2-dbf180628420` v2, score 55.0,
dist 173.1 m, area 1264 m². Anchor = footprint ring
vertex-mean (-71.55908941999999, 43.18693506), never the NRHP point [-71.55981059140794, 43.18864286357891].
Mapillary not used — NPS text/photos were sufficient.

## Model / stages / heights

1. Massing: footprint-rooted main/secondary blocks and roof forms per nomination.
2. Openings/features: bay rhythm, doors, windows, dormers/towers/bays per Section 7/photos.
3. Refinement: cornices/bands, porches, chimneys, steps, documented ornament.
5. Fix: barn rebuilt to documented 57x195ft (17.4x59.4m) inside merged footprint, silo attached to wall, cupola enlarged/centred on transverse bay, invented two-row window rhythm removed (sparse doors/high lights only, no barn elevation in NPS photo). Residence is separate from named barn footprint and not invented inside it; complex scope remains held. Judge 2.60 HELD; awaiting re-judge.

Eave 6.4m/ridge 10.2m/total 13.2m incl cupola+finial: large dairy barn proportion from documented 57x195ft plan; Overture height 4.61m is ML underestimate, not used. Barn wall colour inferred weathered white (not stated). Unseen elevations follow the documented rhythm; inferences are
flagged in the match decision / height note above.

## Judge reviews

# Judge review — 81000075 White Farm
Judge agent: 0b95d887-58a4-4c64-8755-92cbbff34b2d (separate judge)
Scores: M/O/F/Mat/FP = 3/2/3/3/2 = 2.60
Final scores: 3/2/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Only the barn is modelled from a merged complex footprint while the 1846 residence and other contributing buildings are omitted; model the complex or re-anchor to a defensible single-building scope.
footprintProblem: complex

Named 1264m2 footprint is a merged complex outline; the 57x15.4m barn sits inside it but is narrower than the documented 57x195ft (17.4x59.4m) barn and the residence in Photo 1 is absent.
Transverse gable, cupola with finial and silo are present, yet the cupola is small/off-centre and the silo cylinder is detached from the barn wall by a visible gap.
Regular barn doors and two window rows are invented: the only NPS photo shows the residence, so no barn elevation evidence supports this opening rhythm.
Weathered-white walls are inferred, not documented; sheet-metal roof colour is plausible.

## Re-judge after stage 5
Re-judge scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Only the barn is modelled from the merged complex footprint while the 1846 residence and other contributing buildings are omitted; model the complex or re-anchor to a defensible single-building scope.
footprintProblem: complex
Improvement from 2.60: barn rebuilt to documented 17.4x59.4 m, silo attached to wall, cupola enlarged/centred on transverse bay, invented two-row windows removed for sparse regular doors/high lights.
No regression in regularity, but barn openings/colour remain inferred with no barn elevation in NPS photo, and complex scope is unresolved.
