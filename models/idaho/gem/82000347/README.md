---
nrhp_ref: '82000347'
name: Gem County Courthouse
state: idaho
county: gem
city: Emmett
address: Main St. and McKinley Ave.
gers_id: fc2095dc-c5d0-44b0-a07b-7668ff11281b
overture_version: 2
status: finished
held_reason: null
lon: -116.49517675
lat: 43.87524475
eave_height_m: 10.8
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000347.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000347.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000347
sculpt: sculpt.py
anchor:
  lon: -116.49517675
  lat: 43.87524475
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000adc090d5ad1f5dc0bf61a2410af0454009dffb1bb41f5dc090dd054a0af04540f19c2d20b41f5dc03f1f65c405f04540adc090d5ad1f5dc03f1f65c405f04540adc090d5ad1f5dc0bf61a2410af04540
  bbox:
  - -116.495369
  - 43.875176
  - -116.494985
  - 43.875314
publishable: true
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000347 — Gem County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; facade orientation from photo caption, verify. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

1938-39 two-and-a-half-story (two floors on high basement) cast-concrete scored-to-resemble-stone Art Deco courthouse, essentially rectangular 100x40ft, length parallel to Main St, symmetrical facade four window bays either side of tall slightly outset stepped angular-arch entry spanning three stories and cresting above flat roofline, cross vents flanking, trisected opening with outset ribs/sidelights/stairwell glass, four window sets per wing aligned all three stories with tripartite coffered panels, fluted pilasters with roundels/Doric capitals, end elevations two bays either side of scaled-down arch, egg-and-dart strip, fluted parapet trim. Photo 1 from northwest viewed (entry left-center, 4 bays right, end arch right).

## Match decision

Chosen fc2095dc 467.7m2 30.8x15.3m true dist 4.8m - matches 100ft length + entry ell depth; REJECTED 8fde2da4 1245m2 11.2m south (later/larger county building, wrong size/form). Facade modelled north (+v) per NW photo view; if Main St frontage is south this is a flagged orientation risk for judge. True distances recomputed; original score/distM not trusted.
Chosen GERS `fc2095dc-c5d0-44b0-a07b-7668ff11281b` v2, true dist 4.8 m, area 467.7 m², Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean (-116.49517675, 43.87524475), never the NRHP point.
Note: idaho-matches.json score/distM have a known systematic offset bug and were
not trusted; distances above are recomputed from candidate outline vs NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted 30.8×15.3 m u/v bounds (u at 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs/crosses only as documented; lettering not modelled.

Heights eave 10.8 m / total 12.6 m from nomination form, stated dimensions and
photo proportion. Palette wall [0.78, 0.74, 0.68, 1], roof [0.42, 0.4, 0.38, 1], accent [0.3, 0.32, 0.34, 1], texture ashlar.
Gaps: unseen elevations follow documented rhythm; merged/assumptive portions flagged
in held_reason and match decision. Mapillary not used — NPS text/photos sufficient
(or, where photos not digitized, text dimensions used and flagged).

## Judge reviews

# Judge — 82000347 Gem County Courthouse (gem, Idaho)

Independent critical judge (did not sculpt this model). Compared candidate.gltf renders (both isometric sides) against nomination Section 7 text and Photos PDF in cache-tranche1-4 (Ririe 100003924 photos not digitized, text only), plus corrected-candidates.json true distances. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Wall texture is embedded in the glTF; the flat renderer's tan default was not scored as wall color. Window regularity and silhouette details checked explicitly.

Scores: 4/4/3/4/3 = 3.6
Verdict: PASS
Largest discrepancy: Facade orientation is unverified (modelled north from NW photo caption; README flag) and stepped angular-arch entry/cross vents/pilaster roundels are simplified
footprintProblem: unsure-match

Photo: symmetrical cast-concrete Art Deco block 100x40 ft, four bays each side of tall outset entry cresting above flat roof, end arches. Model matches size (467.7 m2, 4.8 m), symmetric 8-bay rhythm and entry mass; identity/orientation must be confirmed against Main St frontage before relying on facade direction.
