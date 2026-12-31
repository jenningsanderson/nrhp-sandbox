---
nrhp_ref: '84003365'
name: Renfrow Building
state: oklahoma
county: noble
city: Billings
address: 127 W. Main St.
gers_id: 610c50f0-67d3-4d5f-a494-a56252b6a45e
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.445106
lat: 36.52865488
eave_height_m: 7.4
total_height_m: 8.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003365.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003365.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003365
sculpt: sculpt.py
anchor:
  lon: -97.445106
  lat: 36.52865488
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000079420af97b5c58c083273e88ae4342408a3496557d5c58c0892c2d7eae434240f55db6427d5c58c03f373465a7434240e46b2ae67b5c58c0a4726e6ea743424079420af97b5c58c083273e88ae434240
  bbox:
  - -97.4451498
  - 36.528546
  - -97.4450622
  - 36.5287638
publishable: false
footprint_problem: wrong-building
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84003365 — Renfrow Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1900 Renfrow Building two-story native sandstone rock-faced ashlar, flat roof/2-ft parapet, north facade display window+door, three upper sash, west side 3 lower/6 upper sash, cutaway NW entry with Richardsonian arch/fanlight, Dr Renfrow/1900 inscription, crenellated parapet, urn merlon, belt course, rock-faced lintels. Photos front/west viewed. Nomination 15x50 ft conflicts footprint/photo scale.

## Match decision

Chosen GERS `610c50f0-67d3-4d5f-a494-a56252b6a45e` v4, score 33.1, dist 6.9 m,
area 178.1 m², sources Microsoft ML Buildings. nearest 6.9m score33.1 area178m2 24x7.4; assumptive, model footprint length, identity_held; nomination dimension conflict flagged.
Anchor = footprint ring vertex-mean (-97.445106, 36.52865488), never the NRHP point
(-97.44499897499998, 36.52851161800004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 7.4×20 m block on footprint axes
   (u at 0°, front at +v, centre offset 0,0 m), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

5. Fix round (stage-5, addressing judge largest discrepancy): enlarged cutaway Richardsonian arch entry, display window, inscription panel (lettering not modelled), west/front sash and merlons, deepened ashlar; dimension-conflict identity remains held.
   Regression check vs stage-3: no added complexity without nomination/photo
   evidence; window regularity and silhouette details retained.

Heights eave 7.4 m / total 8.5 m from nomination dimensions and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 84003365 Renfrow Building
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-1 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 3/2/2/3/2 = 2.4
Verdict: HELD
Largest discrepancy: assumptive identity (score 33.1, 6.9m) with nomination 15x50ft conflicting footprint/photo scale (24x7.4m modelled); cutaway Richardsonian arch entry, inscription and display window barely read
footprintProblem: wrong-building
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Two-story sandstone block with flat roof, crenellated parapet merlons and belt course suggested, but rock-faced ashlar renders pale blank and west sash rhythm is lost in render.
Regression/detail check: Sash regular where visible, merlons present, no spurious dormers/chimney; inscription/signage absent.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/2.5/2.5/3.5/2 = 2.70
Verdict: HELD
Largest discrepancy: assumptive identity (score 33.1, 6.9m) with nomination 15x50ft conflicting footprint/photo scale (24x7.4m modelled); cutaway Richardsonian arch entry, inscription and display window barely read
footprintProblem: wrong-building
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (enlarged cutaway Richardsonian arch entry, display window, inscription panel (lettering not modelled), west/front sash and merlons, deepened ashlar; dimension-conflict). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
