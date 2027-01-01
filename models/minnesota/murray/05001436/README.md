---
nrhp_ref: '05001436'
name: 4-H Club Building, Murray County Fairgrounds
state: minnesota
county: murray
city: Slayton
address: off Broadway Ave.
gers_id: 27a7b0bf-7fd9-4618-8c30-d15fad4345ea
overture_version: 6
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.75612957
lat: 43.98259058
eave_height_m: 6.2
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001436.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001436.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001436
sculpt: sculpt.py
anchor:
  lon: -95.75612957
  lat: 43.98259058
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000a3b899c063f057c0345c2e2cc9fd4540af8e2d1565f057c064e0ca23c9fd4540f67f0ef365f057c076ad1809c8fd45407e1efef565f057c02a029cdec5fd4540ba7e66b565f057c0f4eed984c5fd4540ae5d7fb765f057c0fd0ba947bffd4540e5c1cc2d63f057c03fcd2445bffd4540f1e2b32b63f057c0183b866cc5fd4540d328c9df62f057c071c806d2c5fd4540d328c9df62f057c0e1911dc0c7fd4540a3b899c063f057c0345c2e2cc9fd4540
  bbox:
  - -95.7562232
  - 43.9823996
  - -95.7560348
  - 43.9827018
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: mn13 3421f5a9
  judge_agent: mn13 judge 3870acae (independent)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05001436 — 4-H Club Building, Murray County Fairgrounds

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1936 WPA 4-H Club Building ('Round Barn'): 1.5-story octagon 48 ft diameter with two levels under hipped roof attached north of 60x40 ft rectangular barn with monitor roof; pine drop siding painted light, asphalt-over-wood-shingle roof, large hinged wall panels, hand-painted sign and WPA plaque above north octagon entrance, 1975 corrugated steel addition east of barn. Nomination Section 7 read; Photos PDF viewed (looking NE).

## Match decision

Chosen GERS `27a7b0bf-7fd9-4618-8c30-d15fad4345ea` v6, score 37.5, dist 2.5 m,
area 429.8 m², sources OpenStreetMap, Microsoft ML Buildings, margin 2.7 over next candidate.
Candidate 0 named 'Round Barn' in Overture, score 37.5, dist 2.5 m, area 429.8 m2; outline shape (octagonal north segment + rectangular south barn, 15.1x33.4 m) converges with documented 48 ft octagon + 60x40 ft barn. Margin over western rectangular barn (34.8) is small, but name+shape reject that neighbour.
Anchor = footprint ring vertex-mean (-95.75612957, 43.98259058), never the NRHP point
(-95.75623870799996, 43.98250058100007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.1×33.4 m frame (u at 0°, front at +v),
   roof/tower massing per nomination/photos as coded in stage 1 of `sculpt.py`.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (stage 2).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented
   (stage 3); lettering not modelled.

Heights eave 6.2 m / total 9.2 m. Eave 6.2 m octagon / total 9.2 m from two-level octagon form and photo proportion; barn eave lower with monitor roof.
Gaps/inference are flagged in held_reason and the match decision above; unseen
elevations follow the documented rhythm. Mapillary not used — see evidence note
for NPS/SHPO source quality per building.

## Judge reviews

# Judge review — 05001436 4-H Club Building, Murray County Fairgrounds

Scores: 3.5/2.5/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: front windows and sign board sit on the rectangular frame's front plane, floating in front of the octagon facets instead of on them
footprintProblem: none

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Independent judge (not the sculptor), mn13 tranche; nomination Section 7 + Photos PDF from cache-mn13 (substitute/text-only where noted) compared with render of candidate.gltf (stage-3) and sculpt.py specification. Local only; sculpt.py not edited.

Octagon-plus-monitor-barn massing, light drop siding, steel addition, sign board and WPA plaque all read against Section 7/photo, and the named 'Round Barn' footprint shape (octagonal north segment + rectangular south barn) converges despite the small score margin. Hinged wall panels are only token windows, and the octagon openings/sign placement (above) is the main geometry error. Regression/detail: stage-3 = candidate (hash-checked); window sizes regular, no added complexity without evidence; sign lettering absent as stated, no spurious dormers/chimneys.
