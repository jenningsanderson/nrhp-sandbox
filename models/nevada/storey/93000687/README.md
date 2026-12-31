---
nrhp_ref: 93000687
name: Prescott, C. J., House
state: nevada
county: storey
city: Virginia City
address: 12 Hickey St.
gers_id: 680c8237-3937-422d-81cb-fd9594784960
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; assumptive match <=25m; 66.9m2 fragment footprint vs three-bay
  L house, footprint fit low
lon: -119.651446575
lat: 39.30320745
eave_height_m: 4.2
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000687.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000687.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000687
sculpt: sculpt.py
anchor:
  lon: -119.651446575
  lat: 39.30320745
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000035289a07b0e95dc0cb64389ecfa64340ab52c433b2e95dc0f48189e4d0a643405de38e92b2e95dc08442a962cfa643401d59f965b0e95dc05b25581ccea6434035289a07b0e95dc0cb64389ecfa64340
  bbox:
  - -119.6515242
  - 39.303165
  - -119.651369
  - 39.3032499
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; assumptive match <=25m; 66.9m2 fragment footprint vs three-bay
    L house, footprint fit low
  sculptor_agent: 4767858e-1d29-46ac-894c-7559a05957ea
  judge_agent: 78460470-c794-41bb-bf2b-54c6df061e65
  fix_agent: 0bac3fe3-caab-4311-83b3-87f77c82dec6
  rejudge_agent: da7eafb2-b058-4bc3-8bfe-c4caba2b90d2
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000687 — Prescott, C. J., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: assumptive nearest <=25m; fragmented/undersized footprint; awaiting judge. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed)

1864 1.5-story wood-frame vernacular Victorian, L-shaped, faces north set back, redwood shiplap, wood-shingle gable roof raked moldings, three-bay main elevation entrance west two windows east label moldings door transom+sidelights, first floor several feet above ground, balustraded stairs to porch cut-out balustrade paired posts capitals, window above porch, asymmetrical side windows some shuttered, oxblood walls gold/green trim original colors, three chimneys, rear 1860s/70s additions. Shed/gazebo not modelled. Photo 1 viewed.

## Match decision

Chosen GERS `680c8237-3937-422d-81cb-fd9594784960` v1, score 20.9, dist 19.1 m,
area 66.9 m², sources OpenStreetMap. nearest candidate 680c8237 66.9m2 dist19.1m <=25m assumptive flagged, score20.9; outline 12.2x5.4m is fragment/narrow vs three-bay L house, model 10x9m on its axes - footprint fit low.
Anchor = footprint ring vertex-mean (-119.651446575, 39.30320745), never the NRHP point
(-119.65115620399996, 39.303164379000066).

## Model / stages / palette / heights

1. Massing: footprint-rooted 10.0×9.0 m block on footprint axes
   (u at -20.6°, front at +v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 4.2 m / total 7.2 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

Stage 5 fix round (re-judge pending; front-matter quality unchanged): rematch re-checked — 87.6 m2 (28.5 m, score 11.5) and 58.0 m2 (25.6 m, score 14.4) alternatives have no name/address evidence to displace nearest 66.9 m2 footprint, so GERS kept and fragment flagged; plan rooted closer (main 11.0x4.8 m, porch 1.5 m, rear L 1.8 m; total envelope 11.0x8.1 m vs stage-3 ~10x14.6 m), glass toned dark with gold/green only as trim, shutters and label moldings added, side windows made asymmetrical as documented. Regression vs stage 3: three-bay front remains regular, steep gable/three-chimney silhouette retained, no unevidenced ornament beyond documented moldings/shutters.

## Judge reviews

# Judge review — 93000687 Prescott, C. J., House

Independent judge (did not sculpt this model). Compared candidate.gltf render
(pipeline/render_gltf_png.py) and sculpt palette/dimensions against README
evidence, nomination Section 7 text and nomination photo sheet in the
nevada-2026-12-30 tranche1-2 cache, and tranche1-2.json match data.
Note: the PNG renderer ignores wall texture color, so materials were scored
from the sculpt.py WALL/ROOF/TEXTURE palette, not the tan render walls.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Footprint is a 66.9 m2 fragment 19.1 m away (score 20.9, assumptive) while the model is a 10x9 m house plus full porch and rear L addition, so model and footprint do not describe the same outline.
footprintProblem: too-small

## Assessment
1.5-story gabled form, raised first floor, full-width balustraded porch with paired posts and stairs, three-bay front, window above porch, oxblood clapboard and three chimneys are recognizable from Photo 1; gold window accent is too strong and side windows are invented-regular.

## Regression / detail checks
Window regularity: front bays regular; side windows sparse. Silhouette: steep gable and chimneys correct; porch roof is a plain shed, label moldings/shutters missing.

## Fix instructions
Find/verify the real footprint (rematch), root L-plan and porch to it, tone window glass dark with gold/green only as trim, add shutters/label moldings.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)
Compared multi-view candidate render vs stage-3, nomination Section 7 and photo sheet (cache-tranche1-2), and sculpt palette/dimensions. Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 3/3/4/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Footprint is still a 66.9 m2 fragment 19.1 m away (score 20.9, assumptive) while the model envelope is 11.0x8.1 m with a shallow 4.8 m main depth, full porch and rear L addition; model and footprint do not describe the same outline and the compressed depth distorts the L-shaped house in Photo 1.
footprintProblem: too-small

Assessment: 1.5-story steep front-gable form, raised first floor, full-width balustraded porch with paired posts/capitals and stairs, three-bay front (entrance west, two windows east), window above porch, label moldings, shutters, asymmetrical side windows and three chimneys match Section 7/Photo 1. Oxblood walls and dark glass are now correct, but trim renders uniform cream rather than documented gold/green accents.
Regression/detail check vs stage-3: three-bay front remains regular, side windows now asymmetrical as documented (not invented-regular), steep-gable/three-chimney silhouette retained, gold glass removed; no unevidenced ornament beyond documented moldings/shutters.
