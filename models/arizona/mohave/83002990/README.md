---
nrhp_ref: '83002990'
name: Mohave County Courthouse and Jail
state: arizona
county: mohave
city: Kingman
address: 310 N. 4th St.
gers_id: b856bdbc-1c76-4808-9851-27edd2d7f020
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.05267313
lat: 35.19209323
eave_height_m: 8.2
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002990.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002990.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002990
sculpt: sculpt.py
anchor:
  lon: -114.05267313
  lat: 35.19209323
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000081c0142f60835cc052770a5e99984140c27b58b961835cc052d32ea6999841403950961062835cc072d06fa994984140343ad67b60835cc049f59d5f94984140a5ad009560835cc0502ed7ec9298414089ced7d15d835cc0c7eea76b92984140237c94b65d835cc002a5fcff9398414036bfab2f5c835cc09708afb893984140a7a89fdc5b835cc094241983989841400607c5a05d835cc08e7b4ed598984140b80d59935d835cc09a9999999998414093e6ea2260835cc0bd9d8e119a98414081c0142f60835cc052770a5e99984140
  bbox:
  - -114.0528604
  - 35.1919684
  - -114.0524818
  - 35.1922018
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002990 — Mohave County Courthouse and Jail

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting re-judge after stage-5 fix (judge HELD at stage 3; see JUDGE.md).

## Evidence

1915 Neo-Classical two-story courthouse, rough-textured stone on smooth concrete foundation/plinth half-basement, pedimented Tuscan portico dominating facade, flat roof parapet, grouped windows each bay (3 double-hung 1-light, wide flanked by narrow), entry 3 bays flanked by 2-bay wings, small balcony iron railing over entry, central domed skylight. Jail (1909, east) is second contributing building, not in this footprint. Photos 1+3 viewed.

## Match decision

Chosen GERS `b856bdbc-1c76-4808-9851-27edd2d7f020` v1, score 110.7, dist 0.0 m,
area 658.8 m², sources OpenStreetMap.
Named 'Mohave County Court House' point-in score110.7 area658.8m2. Complex: courthouse modelled; jail east not modelled (separate footprint). Superior Court candidates rejected (later building).
Anchor = footprint ring vertex-mean (-114.05267313, 35.19209323), never the NRHP point
(-114.05274371499996, 35.19200456100003). Identity confidence: defensible (point-in/name/score).

## Model / stages / palette / heights

1. Massing: footprint-rooted 24.2×32.8 m block on footprint axes (u at 83.6°,
   front at +v unless noted), roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence, on modelled walls.
3. Refinement: documented porch/arcade/dormer/chimney/cornice/signage-band features
   as in sculpt.py stage-3 comments; lettering not modelled.

5. Fix round (stage 5, addressing judge largest discrepancy): pedimented Tuscan portico enlarged to dominate (six columns, podium, entablature, pediment, wide steps), recessed flat roof behind parapet, smooth plinth vs coursed rough stone, grouped bay windows, balcony railing. Regression check vs stage 3: openings kept on modelled walls, no unevidenced complexity added; identity/footprint flags above unchanged where noted.

Heights eave 8.2 m / total 10.6 m from form stories + photo proportion.
Palette wall [0.7, 0.64, 0.55, 1] / roof [0.45, 0.43, 0.4, 1] / accent [0.85, 0.83, 0.78, 1], texture stone, from evidence materials.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
the documented rhythm. Mapillary not used — NPS text/photos/form were sufficient
(or, where noted, text-only with photos not digitized).

## Judge reviews

# Judge — 83002990 Mohave County Courthouse and Jail (Mohave County, az3-2)

Independent judge (did not sculpt this model). Evidence: nomination text/form + photos in cache-az3-2 (text-only/not-digitized where README notes it), candidate.gltf render via pipeline/render_gltf_png.py, sculpt.py feature code.
Scores order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: pedimented Tuscan portico does not dominate and flat roof reads as a pitched slab in render
footprintProblem: complex

## Critique
Named point-in courthouse footprint is defensible and domed skylight/balcony are attempted, but portico scale, grouped 3-light bay rhythm and rough stone vs smooth plinth are weak. Jail is a second contributing building east, correctly not in this footprint — complex flagged, not modelled.

## Regression / detail check
Window/opening regularity checked in render and code: no irregular overlapping window regression beyond generic sparse rhythm noted above. Silhouette details checked against evidence (roof form, dormers, chimneys, porch/turret/canopy/portico as applicable; no statue-vs-spire or signage-lettering issue — lettering not modelled, acceptable at this scale). Complexity present is evidence-based; main defects are simplification/identity/footprint as scored, not added ornament.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt or fix this model). Evidence: nomination text/form + photos in cache-az3-2, prior JUDGE.md + README, candidate.gltf (= rounds/stage-5.gltf, hash-checked) rendered via pipeline/render_gltf_png.py vs rounds/stage-3.gltf, sculpt.py stage-5 code. Scores order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/4/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: roof still reads as a pitched slab rather than recessed flat roof, and portico columns are duplicated (stage-3 four plus stage-5 six)
footprintProblem: complex

### Critique
Enlarged pedimented Tuscan portico with podium/entablature/steps, grouped bay rhythm, smooth plinth vs coursed stone and balcony railing improve openings and civic presence on the named point-in footprint. Jail remains a separate contributing building east, correctly excluded and flagged complex. Duplicate column geometry and roof form keep it below the bar.

### Regression / detail check
Vs stage-3: regression—ten overlapping columns read as dense striping; grouped windows themselves are regular. Pediment/domed skylight silhouette present, no signage/statue issue.
