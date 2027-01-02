---
nrhp_ref: '10001177'
name: Denning, Thomas Marcellus, House
state: north-carolina
county: stanly
city: Albermarle
address: 415 N Second St
gers_id: bc3f2975-9b41-4007-b20c-bfb1997caf52
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; assumptive nearest <=25m on N Second St; identity held
lon: -80.19805735
lat: 35.35609385
eave_height_m: 6.8
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10001177.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10001177.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10001177
  substitute_evidence: https://files.nc.gov/ncdcr/nr/ST0672.pdf
sculpt: sculpt.py
anchor:
  lon: -80.19805735
  lat: 35.35609385
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000000c6da57cad0c54c0f0c979b592ad414091e16712ab0c54c0d354aa9f92ad4140e4c8b903ab0c54c0064257c796ad4140d0db8e5fae0c54c089f260e696ad4140cad69f69ae0c54c008aaebf593ad414024af7378ad0c54c0372e88ed93ad41400c6da57cad0c54c0f0c979b592ad4140
  bbox:
  - -80.1981453
  - 35.3560371
  - -80.1979379
  - 35.3561676
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues; assumptive nearest <=25m on N Second St; identity held
  sculptor_agent: 754d4749-bfc5-4e27-8375-e7613ad4264e S4
  judge_agent: b7399504-9a43-4ee2-8f57-a3d01c4e51fc J4 independent (did not sculpt)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 10001177 — Denning, Thomas Marcellus, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1924-25 two-story double-pile Spanish Colonial Revival brick dwelling by Louis H. Asbury: bracketed tiled pent cornices, full-facade porch with parapet roof, side/sun porch with porte cochere, brick garage not modelled; terra-cotta roof material. NPS PDFs not digitized; NC HPO nomination extract read, no photo viewed; front (west to N Second St) inferred.
Substitute evidence cited: https://files.nc.gov/ncdcr/nr/ST0672.pdf (NPS PDFs fetched cache-first; placeholder
status labelled above honestly — no invented photos, Mapillary not used).

## Match decision

Chosen GERS `bc3f2975-9b41-4007-b20c-bfb1997caf52` v4, score 20.1, dist 19.9 m,
area 240.5 m², sources Microsoft ML Buildings.
Nearest 19.9m, score 20.1, 240.5m2; next candidate is Hall House neighbour south (211m2) rejected. Address sequence 343/407/415 N Second supports this footprint.
Anchor = footprint ring vertex-mean (-80.19805735, 35.35609385), never the NRHP point [-80.19836241599995, 35.356148448000056].
Identity: assumptive nearest <=25m on N Second St; identity held.

## Model / stages / palette / heights

1. Massing: footprint-rooted hand-specified rect(s) [(-8, 10.6, -6.3, 8, 6.8, 'flat', 7.6)] on u-axis at 0°,
   roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence above.
3. Refinement: porch/balcony/cornice/chimneys/signage as documented in sculpt.py
   stage-3 block; lettering not modelled.

Palette wall [0.62, 0.4, 0.32, 1], roof [0.68, 0.36, 0.24, 1], accent [0.92, 0.89, 0.82, 1], texture brick.
Heights eave 6.8 m / total 9.0 m from documented stories and
footprint proportion. Gaps/inference flagged in Evidence and held_reason;
unseen elevations follow the documented rhythm.

## Judge reviews

# Judge review — 10001177 (NC tranche-3, judge J4, independent — not the sculptor)

Scores: 2.5/2.5/3/3.5/2.5 = 2.80
Verdict: HELD
Largest discrepancy: Spanish Colonial Revival terra-cotta roof is modelled as a flat 0.8 m parapet slab — no low-pitched tile roof form at all — and identity rests on a 19.9 m / score-20.1 nearest footprint with no photo viewed.
footprintProblem: unsure-match

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, none<3, footprint>=3.
Evidence basis: sculptor README + sculpt.py inspection; NPS cache PDFs are placeholders except 14000991/16000647 Text (Section 7 extracts in cache-t3-s4). No NPS photo was available/viewed for any of these 12, so photo-verifiable detail is scored as unverified, not assumed correct. No render taken; geometry read directly from sculpt.py build().

## Critique
Full-facade porch is a slab on 5 columns with no parapet; side sun porch/porte cochere is an open slab on the inferred north side with no enclosed sun-porch mass; elevations are half-finished (south ground-only, north upper-only, rear upper-only) and centre door overlaps centre ground window. Rect 266 m2 vs 240.5 m2 footprint. Brick + terra-cotta palette is the strongest element.

## Regression / detail check
Window rhythm regular where present; brackets/pent cornice attempted. Silhouette fails on roof form — the defining Spanish Colonial feature — so no pass until roof, porch parapet and identity are verified from the NC HPO nomination (ST0672) photos.
