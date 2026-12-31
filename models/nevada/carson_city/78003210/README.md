---
nrhp_ref: 78003210
name: Carson Brewing Company
state: nevada
county: carson_city
city: Carson City
address: 102 S. Division St.
gers_id: 0fd5e41b-01e0-4bb1-8cbe-86f562dea350
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.76992745714286
lat: 39.16355980714286
eave_height_m: 8.0
total_height_m: 8.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78003210.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78003210.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78003210
anchor:
  lon: -119.76992745714286
  lat: 39.16355980714286
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f0000008b30eaff41f15dc0ab06616ef7944340905a176d44f15dc03ac14879f7944340f595517644f15dc00dc51d6ff294434041e5a95846f15dc0dd408177f2944340ca83995b46f15dc05bc4c1eff0944340a02f624447f15dc0aec21cf3f0944340534dff4847f15dc07acf3758ee9443406abddf6847f15dc00f8f0e59ee944340943c8d6a47f15dc0e6fbf37eed944340b61a6db04bf15dc0b0726891ed9443401b56a7b94bf15dc06b065d67e8944340e8b34d3b46f15dc02412e04fe8944340b818a83146f15dc0a4688aa5ed9443408b47f31142f15dc06fb1ec93ed9443408b30eaff41f15dc0ab06616ef7944340
  bbox:
  - -119.7702469
  - 39.1633396
  - -119.7696533
  - 39.1638023
publishable: false
footprint_problem: merged-oversize
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: c9a7ad8e-e6b2-4627-b8f6-34aea759fed4
  judge_agent: 9c3c5c5a-2683-4053-b497-26cedc4ba7f1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78003210 — Carson Brewing Company

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf` (stage 4 = judge gate on stage 3);
stage-5 = candidate, pending independent re-judge.

## Evidence

Carson Brewing Company 1864 building, 102 S Division (SW corner King/Division). NPS Text Section 7 + Photos viewed. Nomination is ONLY the two-story 1864 portion of the block-size complex; rectangular, axis N-S, facing N (King), coursed sandstone plinth, soft painted brick common bond, low segmental arches brick voussoirs, no W windows (one bricked), French doors N entries (12 lights), E doors panelled/sidelights/transom, iron hinge rings. Rest of complex NOT modelled.

## Match decision

Top score 90, point-in-footprint, but footprint 1156 m2 / 51x51 m is the whole Brewery Arts complex (merged flag). Model is the 1864 portion only, offset to NW quadrant of footprint; anchor = complex vertex-mean, placement provisional.
Anchor = footprint ring vertex-mean (-119.76992745714286, 39.16355980714286),
never the NRHP point [-119.76973134299999, 39.16355261700005]. Footprint 1156.0 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name 'Brewery Arts Center (Main Building)'. Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 8.0 m, total 8.9 m. Eave 8.0 m two tall stories / parapet 8.9 m flat roof photo photo proportion; Overture 6.59 m ML mean.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix (judge largest discrepancy first)

Full N/E rhythm: five segmental upper N windows, French-door transom arches, six E upper + five E lower arches with panelled door, S windows added, voussoir bands over N/E arches. Merged Brewery Arts complex footprint flag/provisional NW placement kept, not raised.
Regression check: openings kept regular/paired with no new overlapping or
irregular bays; silhouette details checked against Section 7/photos in
JUDGE.md (chimneys/dormers/tower/porch as noted); candidate.gltf verified
byte-identical to rounds/stage-5.gltf and package rebuilt. Verdict remains
HELD pending independent re-judge; no score claimed here.

## Judge reviews

# Judge review — 78003210 Carson Brewing Company

Independent judge (did not sculpt this model). Compared candidate.gltf render
(pipeline/render_gltf_png.py) and sculpt palette/dimensions against README
evidence, nomination Section 7 text and nomination photos in the
nevada-2026-12-30 cache-tranche2-2 cache (text-only/substitute-source where README so
states; NPS PDFs not digitized there), and tranche match data in README.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3.5/2.5/3/3.5/2 = 2.90
Verdict: HELD
Largest discrepancy: Openings are far sparser than photo (five segmental upper windows, French-door entries) and model sits in NW quadrant of 1156 m2 merged Brewery Arts complex, not a building footprint.
footprintProblem: merged-oversize

## Assessment
Two-story painted-brick block, flat/parapet roof and sandstone plinth correct for 1864 portion; rest of complex excluded.

## Regression / detail checks
Stage-3 is first independently judged round. Window regularity: openings are
regular rectangles/arches in render except X-textured/sparse panels noted
above; no overlapping irregular bays. Silhouette checked vs Section 7/photos
(or substitute text): roof/tower/porch/chimney discrepancies are in Largest
discrepancy. Unseen elevations follow documented rhythm and remain inferred.

## Fix instructions
Add full N/E bay rhythm with segmental arches/voussoirs and French doors, obtain/split 1864-portion footprint or keep merged flag and provisional placement.

## Independent re-judge (stage-5) — 2026-12-30

Independent re-judge (did not sculpt, judge, or fix this model). Compared
rounds/stage-5.gltf render (pipeline/render_gltf_png.py; candidate.gltf
verified byte-identical to stage-5, stage-5 differs from stage-3) against
nomination photos and Section 7 evidence in cache-tranche2-2 and README
match data. Category order: massing/roof, openings/bays, features,
materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no
category<3, footprint>=3.

Re-Judge scores: 3.5/3/3/3.5/2 = 3.00
Verdict: HELD
Largest discrepancy: N/E segmental-arch rhythm and French doors added, but openings still read sparse in render and model sits in NW quadrant of 1156 m2 merged Brewery Arts complex, not a building footprint; placement provisional.
footprintProblem: merged-oversize

Assessment: Two-story painted-brick 1864 block, flat/parapet roof, sandstone plinth and voussoir bands correct; rest of complex excluded.
Regression/detail check: stage-5 vs stage-3 — openings remain regular
rectangles/arches in documented bay rhythm except X-textured glass panels
noted above; no new overlapping irregular bays; silhouette details
(chimneys/dormers/tower/porch) checked against Section 7/photos, with
discrepancies in Largest discrepancy. Unseen elevations remain inferred.
