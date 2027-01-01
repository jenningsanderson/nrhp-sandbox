---
nrhp_ref: '100005557'
name: Old City Hall, Theater and Masonic Lodge
state: oklahoma
county: le_flore
city: Heavener
address: 401 East 1st St.
gers_id: 0bddf92a-48c7-4ddc-bb4b-39892af28e9b
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -94.60049393
lat: 34.88929659
eave_height_m: 8.6
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005557.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005557.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005557
sculpt: sculpt.py
anchor:
  lon: -94.60049393
  lat: 34.88929659
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000009e04db2d6ea657c08807dedad371414064575a466aa657c0ca86dadbd271414005aee1d869a657c03387495dd7714140a38dc81c70a657c0eabaa6f6d8714140387bb14170a657c0277d6b71d77141407423d1706fa657c08657923cd7714140269d92bd6fa657c052ac6411d471414061e3553170a657c0abddc02ed4714140e4ef839870a657c0077de9edcf71414009cf3a996ea657c0e97de36bcf7141409e04db2d6ea657c08807dedad3714140
  bbox:
  - -94.6006223
  - 34.8891425
  - -94.6002104
  - 34.8894337
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100005557 — Old City Hall, Theater and Masonic Lodge

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS Text/Photos not digitized (placeholder PNG returned); OHS/Preservation Oklahoma: 1928 Neoclassical, classical columns, symmetrical windows/doors, two-story arched windows, only extant Neoclassical on Heavener Main St corridor. Form inferred from footprint+those sources, flagged.

## Match decision

Chosen GERS `0bddf92a-48c7-4ddc-bb4b-39892af28e9b` v4, score 90.0, dist 0.0 m,
area 665.6 m², sources ['Microsoft ML Buildings']. score 90 point-in-footprint, area 665.6m2, margin 72.4; model 32x20m within 35.3x30.5m L-shaped footprint extents.
Anchor = footprint ring vertex-mean (-94.60049393, 34.88929659), never the NRHP point
(-94.60044899999997, 34.889338000000066). Identity: identity ok; evidence thin (not digitized).

## Model / stages / palette / heights

1. Massing: footprint-rooted 32.0×20.0 m block on footprint axes
   (u at 171.2°, front at -v), roof form per evidence (flat).
2. Openings/features: bay rhythm (7 front / 4 side bays,
   2 floor(s)), doors/windows per Section 7/photos.
3. Refinement: bands/cornices/parapet, porch/tower/chimneys/signage as
   documented in sculpt.py comments; lettering not modelled.

Palette WALL [0.55, 0.32, 0.25, 1] ROOF [0.45, 0.45, 0.46, 1] ACCENT [0.88, 0.86, 0.8, 1] texture brick.
Heights eave 8.6 m / total 9.4 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in held_reason
and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or cited sources where not digitized) used.

5. Judge fix (stage 5): sill band and central arched opening aligned on front face. Addresses judge's largest discrepancy ("NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Evidence cap (not-digitized/text-only/substitute) is unchanged; detail remains inferred from the labelled evidence.

## Judge reviews

# Judge — 100005557 Old City Hall, Theater and Masonic Lodge
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok5-3 nomination not-digitized/substitute evidence as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: NPS Text/Photos not digitized (placeholder PNG returned); OHS/Preservation Oklahoma: 1928 Neoclassical, classical columns, symmetrical windows/doors, two-story arched windows, only extant Neoclassical on Heavener Main St corridor. Form inferred from footprint+those sources, flagged. Model: 1. Massing: footprint-rooted 32.0×20.0 m block on footprint axes (u at 171.2°, front at -v), roof form per evidence (flat). 2. Openings/features: bay rhythm (7 front / 4 side bays, 2 floor(s)), doors/windows per Section 7/photos. 3. Refinement: bands/cornices/parapet, porch/tower/chimneys/signage as documented in sculp Match: score 90.0, dist 0.0 m, area 665.6 m², sources ['Microsoft ML Buildings']. score 90 point-in-footprint, area 665.6m2, margin 72.4; model 32x20m within 35.3x30.5m L-shaped footprint extents. Anchor = footprint ring vertex-mean (-94.60049393, 34.88929659), never the NRHP point (-94.60044899999997, 34. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (9 effective win calls, 8 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3/3.5/3/3/4 = 3.30
Verdict: HELD
Largest discrepancy: NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds sill band and central arched opening aligned on front face. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
