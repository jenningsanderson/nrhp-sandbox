---
nrhp_ref: '85002995'
name: Steele County Courthouse
state: north-dakota
county: Steele
city: Finley
address: Washington Ave.
gers_id: 13bcf34d-28d5-40ff-b8d2-6cd6dad4d8e4
status: finished
held_reason: null
lon: -97.83840244999999
lat: 47.51456265
eave_height_m: 11.2
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002995.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002995.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002995
quality:
  verdict: PASS
  score: 4.1
  footprint_fit: 5
  held_reason: null
  sculptor_agent: 75f6c361-7ce7-446f-bfd8-cbd82f137011
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 4.5
  - 3.5
  - 3.5
  - 4
  - 5
sculpt: sculpt.py
anchor:
  lon: -97.83840244999999
  lat: 47.51456265
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000abf35e6ba57558c05e2f4d11e0c14740c6dd205aab7558c05e2f4d11e0c14740c6dd205aab7558c0de4e6c4fdac14740abf35e6ba57558c0de4e6c4fdac14740abf35e6ba57558c05e2f4d11e0c14740
  bbox:
  - -97.8385835
  - 47.5144748
  - -97.8382214
  - 47.5146505
publishable: true
---

# 85002995 — Steele County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized.

## Evidence + match decision

Steele County Courthouse (1925), Washington Ave, Finley.
Evidence read/viewed: nomination description + Photos PDF (1985, from
southwest): three-story flat-roofed 89x64ft, load-bearing hollow tile,
pressed brick + Indiana limestone, Classical Revival; limestone-faced base,
brick cornice, limestone pillars/pilasters, spandrels with projecting-header
pattern / eight-spoked square, frieze 'STEELE COUNTY COURT HOUSE' (lettering
not modelled); aluminium glass doors, 3rd-floor side/back transoms bricked.
Photo: tall columns across south front upper floors, base story windows,
central south entry with steps/rail. Log cabin + shed on site not modelled.
Match: point-in-footprint 532.5m2 (=89x64ft). Anchor = ring vertex-mean.
Frame u east, v north; principal front south (-v).

Chosen GERS `13bcf34d-28d5-40ff-b8d2-6cd6dad4d8e4` v2, score 90.0, 0.0m from
NRHP point, 532.5m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: certain: point-in-footprint, plan 27.2x19.4m = nomination 89x64ft.
Anchor = footprint ring vertex-mean (-97.83840244999999, 47.51456265), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 11.2m, total 11.6m. Three stories: limestone base 3.6m + two brick floors to cornice 11.2m, parapet 11.6m; Overture height 10.04m. Plan 27.2x19.4m vs nomination 89x64ft.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.
