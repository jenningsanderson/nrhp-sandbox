---
nrhp_ref: '84003393'
name: First National Bank and Masonic Lodge
state: oklahoma
county: osage
city: Fairfax
address: 301 N. Main St.
gers_id: eb28f076-af48-4b01-9e9c-f0acfc9503ff
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held split footprint
lon: -96.70486329
lat: 36.57120971
eave_height_m: 7.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003393.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003393.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003393
sculpt: sculpt.py
anchor:
  lon: -96.70486329
  lat: 36.57120971
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000009e7b0f971c2d58c04aed45b41d49424034130ce71a2d58c04aed45b41d4942401cd13deb1a2d58c078094e7d204942402cd49ae61d2d58c078094e7d20494240441669e21d2d58c040db6ad619494240b6bddd921c2d58c01157cede194942409e7b0f971c2d58c04aed45b41d494240
  bbox:
  - -96.70495
  - 36.571101
  - -96.704767
  - 36.571304
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 4.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; awaiting independent judge; identity_held split footprint
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84003393 — First National Bank and Masonic Lodge

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Section 7 + photo: First National Bank and Masonic Lodge 50x140ft two-story red brick running bond ashlar trim, flat roof decorative ashlar/brick parapet east/south, two internal rear brick chimneys, east first-story large fixed windows (56/145 panes), flat ashlar arches over south/east openings, second story paired 1/1, corner cutaway entrance two round arches on Tuscan column + square piers, awnings in photo.

## Match decision

Chosen GERS `eb28f076-af48-4b01-9e9c-f0acfc9503ff` v4, score 16.6, dist 23.4 m,
area 245.8 m², sources ['Microsoft ML Buildings']. score 16.6 dist 23.4m area 245.8m2 extents 22.4x16.3m vs nomination 42.7x15.2m: split footprint (one section), identity_held, modelled footprint section only.
Anchor = footprint ring vertex-mean (-96.70486329, 36.57120971), never the NRHP point
(-96.70467053399994, 36.57096333700008). Identity: identity_held split footprint.

## Model / stages / palette / heights

1. Massing: footprint-rooted 22.4×16.3 m block on footprint axes
   (u at -89.8°, front at -v), roof form per evidence (flat).
2. Openings/features: bay rhythm (4 front / 8 side bays,
   2 floor(s)), doors/windows per Section 7/photos.
3. Refinement: bands/cornices/parapet, porch/tower/chimneys/signage as
   documented in sculpt.py comments; lettering not modelled.

Palette WALL [0.55, 0.32, 0.25, 1] ROOF [0.45, 0.45, 0.46, 1] ACCENT [0.88, 0.86, 0.8, 1] texture brick.
Heights eave 7.6 m / total 8.6 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in held_reason
and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or cited sources where not digitized) used.

5. Judge fix (stage 5): cornice/parapet cap band and raised front parapet; entry steps at central door. Addresses judge's largest discrepancy ("identity/footprint held: split footprint") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 84003393 First National Bank and Masonic Lodge
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok5-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3.5/4/3.5/2 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: split footprint
footprintProblem: too-small
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + photo: First National Bank and Masonic Lodge 50x140ft two-story red brick running bond ashlar trim, flat roof decorative ashlar/brick parapet east/south, two internal rear brick chimneys, east first-story large fixed windows (56/145 panes), flat ashlar arches over south/east openings, second story paired 1/1, corner cutaway entrance two round arches on Tuscan column + square piers, awnings in photo. Model: 1. Massing: footprint-rooted 22.4×16.3 m block on footprint axes (u at -89.8°, front at -v), roof form per evidence (flat). 2. Openings/features: bay rhythm (4 front / 8 side bays, 2 floor(s)), doors/windows per Section 7/photos. 3. Refinement: bands/cornices/parapet, porch/tower/chimneys/signage as documented in sculp Match: score 16.6, dist 23.4 m, area 245.8 m², sources ['Microsoft ML Buildings']. score 16.6 dist 23.4m area 245.8m2 extents 22.4x16.3m vs nomination 42.7x15.2m: split footprint (one section), identity_held, modelled footprint section only. Anchor = footprint ring vertex-mean (-96.70486329, 36.57120971),  Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (10 effective win calls, 7 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3/3.5/4/3.5/2 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: split footprint
footprintProblem: too-small
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds cornice/parapet cap band and raised front parapet; entry steps at central door. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
