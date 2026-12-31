---
nrhp_ref: '97000766'
name: Sweet Methodist Episcopal Church
state: idaho
county: gem
city: Sweet
address: 7200 Sweet-Ola Hwy
gers_id: 21220266-d02d-4c3f-8367-ddab68bb1d41
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.32766925
lat: 43.96904225
eave_height_m: 4.6
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000766.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000766.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000766
sculpt: sculpt.py
anchor:
  lon: -116.32766925
  lat: 43.96904225
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000001b2c9ca4f9145dc01f6adb300afc45406e6c76a4fa145dc04240be840afc4540d331e719fb145dc0732cefaa07fc454058923cd7f7145dc097361c9606fc4540f3cccb61f7145dc00742b28009fc454017d7f84cf6145dc013f06b2409fc4540ac3aab05f6145dc0d789cbf10afc4540e013eb54f9145dc083fb010f0cfc45401b2c9ca4f9145dc01f6adb300afc4540
  bbox:
  - -116.327826
  - 43.968951
  - -116.327516
  - 43.969118
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 97000766 — Sweet Methodist Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; merged footprint with furnace room/annex. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

1905 one-and-a-half-story rectangular church approx 24x36ft main, west-facing gabled front, basalt rubble foundation, wood frame white shiplap, steeply pitched ridged-metal gable roof over wood shingles, 8x8ft projecting gabled entry with double doors and pointed false-Gothic tympanum with four triangular lights, square 6x6ft belfry above entry with diamond casement west, louvered top third all sides, steep flared hipped cap and wooden spire, 2/2 sash with false-Gothic arches (one each side of west facade, three south, two north, one NE rear), plain white trim, c.1958 concrete-block furnace room 17x13ft on north with block chimney, rear offset door with transom. Photo 1 viewed (west front, entry, belfry, spire, south side).

## Match decision

Chosen 21220266 point-in-footprint (true dist 0.0m recomputed), area 267.9m2 merged church+furnace room+nearby annex; historic church modelled west/central portion, furnace/annex lower north-east. Original score/distM not trusted (offset bug).
Chosen GERS `21220266-d02d-4c3f-8367-ddab68bb1d41` v2, true dist 0.0 m, area 267.9 m², Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean (-116.32766925, 43.96904225), never the NRHP point.
Note: idaho-matches.json score/distM have a known systematic offset bug and were
not trusted; distances above are recomputed from candidate outline vs NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted 21.8×16.4 m u/v bounds (u at -13°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs/crosses only as documented; lettering not modelled.

Heights eave 4.6 m / total 10.5 m from nomination form, stated dimensions and
photo proportion. Palette wall [0.94, 0.92, 0.88, 1], roof [0.5, 0.51, 0.5, 1], accent [0.38, 0.36, 0.33, 1], texture clapboard.
Gaps: unseen elevations follow documented rhythm; merged/assumptive portions flagged
in held_reason and match decision. Mapillary not used — NPS text/photos sufficient
(or, where photos not digitized, text dimensions used and flagged).

Stage-5 fix (2026-12-30): church rescaled to documented 24x36 ft, entry 8x8 ft, square belfry 6x6 ft with louvered top/flared cap/spire, furnace room 17x13 ft plain north, annex demoted; window counts per text. Merged-footprint cap remains. `rounds/stage-5.gltf` = candidate; sculpt.py verified run. Awaiting re-judge; no scores claimed.

Stage-6 fix (2026-12-30): belfry louver slats all sides + documented diamond casement (not dark/round openings); annex demoted under one thin shed plane, furnace roof thinned; plain false-Gothic sash. Merged-footprint cap (2) remains. `rounds/stage-6.gltf` = candidate; sculpt.py verified run; render-checked for window regularity/silhouette/orientation. Awaiting re-judge; no scores claimed.

## Judge reviews

# Judge — 97000766 Sweet Methodist Episcopal Church (gem, Idaho)

Independent critical judge (did not sculpt this model). Compared candidate.gltf renders (both isometric sides) against nomination Section 7 text and Photos PDF in cache-tranche1-4 (Ririe 100003924 photos not digitized, text only), plus corrected-candidates.json true distances. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Wall texture is embedded in the glTF; the flat renderer's tan default was not scored as wall color. Window regularity and silhouette details checked explicitly.

Scores: 3/3/3/4/2 = 3.0
Verdict: HELD
Largest discrepancy: Merged 267.9 m2 footprint (point-in) overscales the 24x36 ft church and annex/furnace room compete with it
footprintProblem: merged-footprint

Photo: white shiplap west-gabled church, projecting entry, square belfry with louvered top, flared cap and spire. Model has entry/belfry/spire and false-Gothic windows, but nave/annex proportions are off. Fix: true-scale church, demote annex.

## Independent re-judge (stage-5, 2026-12-30)

Final scores: 4/3/3/4/2 = 3.20
Verdict: HELD
Largest discrepancy: church/entry/belfry at documented dims with spire and furnace room read clearly vs stage-3 overscale, but belfry louvers/diamond casement read as dark/round openings, false-Gothic sash carry X mullions and annex roof is fragmented
footprintProblem: merged-footprint — 267.9 m2 point-in outline merges church+furnace room+annex; historic extent inset, capped at 2

## Independent re-judge (stage-6, 2026-12-30)

Final scores: 4/3/3/4/2 = 3.20
Verdict: HELD
Largest discrepancy: church/entry/square belfry with flared cap and spire at documented dims, plain false-Gothic sash and single-plane annex shed, no regression; belfry louvers/diamond casement still read dark/small and annex reads detached
footprintProblem: merged-footprint — 267.9 m2 point-in outline merges church+furnace room+annex; historic extent inset, capped at 2
