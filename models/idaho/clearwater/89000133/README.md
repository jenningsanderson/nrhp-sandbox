---
nrhp_ref: '89000133'
name: US Post Office--Orofino Main
state: idaho
county: clearwater
city: Orofino
address: 320 Michigan Ave.
gers_id: b7f716ac-ee29-4057-83f7-6bb692c15dcf
overture_version: 2
status: finished
held_reason: null
lon: -116.2525763
lat: 46.4804161
eave_height_m: 11.6
total_height_m: 14.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000133.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000133.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000133
sculpt: sculpt.py
anchor:
  lon: -116.2525763
  lat: 46.4804161
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000001378cce52b105dc054d3e4187f3d474018eab0c22d105dc0d1e05bfd7d3d4740aef4da6c2c105dc0620910aa793d4740c3bcc79926105dc04312071a7d3d4740f728120228105dc029907ea0813d474062f0d53329105dc029aa23ec803d47404bc8ac8328105dc0b984e8b57e3d4740088893452b105dc05b54d5157d3d47401378cce52b105dc054d3e4187f3d4740
  bbox:
  - -116.252793
  - 46.4802754
  - -116.252356
  - 46.4805184
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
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

# 89000133 — US Post Office--Orofino Main

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

1940 Starved Classicism combined post office/federal building, three stories on raised basement, flat six-bay front facade facing south on Michigan Ave, entry near west corner, projecting belt course atop first story, plain frieze and slightly projecting molded cornice, recessed upper window bays spanning second/third stories, reinforced concrete clad cream terra-cotta panels, polished red granite entry frame/stairs/lamp standards on square buttresses, cast-stone panels beneath upper windows, flat built-up tar roof, eight granite steps, double doors with single-light transom, rooftop penthouse visible in photo. Photo 1 viewed (six-bay front right, three-bay side left, penthouse).

## Match decision

Chosen b7f716ac point-in-footprint (true dist 0.0m recomputed), area 371.1m2, rotated ~23deg to Michigan Ave grid; Pizza Factory/Ponderosa candidates 26-34m south/west rejected (named other businesses). Original score/distM not trusted (offset bug).
Chosen GERS `b7f716ac-ee29-4057-83f7-6bb692c15dcf` v2, true dist 0.0 m, area 371.1 m², Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean (-116.2525763, 46.4804161), never the NRHP point.
Note: idaho-matches.json score/distM have a known systematic offset bug and were
not trusted; distances above are recomputed from candidate outline vs NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted 29.7×16.7 m u/v bounds (u at 23°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs/crosses only as documented; lettering not modelled.

Heights eave 11.6 m / total 14.2 m from nomination form, stated dimensions and
photo proportion. Palette wall [0.88, 0.82, 0.7, 1], roof [0.4, 0.38, 0.35, 1], accent [0.45, 0.22, 0.16, 1], texture ashlar.
Gaps: unseen elevations follow documented rhythm; merged/assumptive portions flagged
in held_reason and match decision. Mapillary not used — NPS text/photos sufficient
(or, where photos not digitized, text dimensions used and flagged).

## Judge reviews

# Judge — 89000133 US Post Office--Orofino Main (clearwater, Idaho)

Independent critical judge (did not sculpt this model). Compared candidate.gltf renders (both isometric sides) against nomination Section 7 text and Photos PDF in cache-tranche1-4 (Ririe 100003924 photos not digitized, text only), plus corrected-candidates.json true distances. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Wall texture is embedded in the glTF; the flat renderer's tan default was not scored as wall color. Window regularity and silhouette details checked explicitly.

Scores: 4/4/3/4/4 = 3.8
Verdict: PASS
Largest discrepancy: Recessed upper bays, granite entry frame/lamps and terra-cotta paneling are simplified
footprintProblem: none

Photo: three-story Starved Classicism block, six-bay south front, entry near west corner, belt course, cornice, penthouse. Model (371.1 m2, point-in) captures flat mass, six-bay rhythm, belt/cornice, steps and penthouse.
