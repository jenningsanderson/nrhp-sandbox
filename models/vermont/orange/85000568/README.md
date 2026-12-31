---
nrhp_ref: '85000568'
name: Kimball Public Library
state: vermont
county: Orange
city: Randolph
address: 67 Main St.
gers_id: f4c58288-fd57-4b7f-a7e7-242777479ee8
status: finished
held_reason: null
lon: -72.6655217
lat: 43.925247925
eave_height_m: 6.4
total_height_m: 13.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000568.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000568.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000568
quality:
  verdict: PASS
  score: 3.6
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: ae616ac0-f94b-4982-af91-59cf33b9098b
  judge_agent: independent judge (judge-orange-b.json, stage 3)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
footprint_problem: none
sculpt: sculpt.py
anchor:
  lon: -72.6655217
  lat: 43.925247925
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000959d7e50972a52c08a17b08971f64540b7b24467992a52c0ea398ec470f64540b856201f992a52c086048c2e6ff645407cdfae4d992a52c0e50cc51d6ff64540050b71f6982a52c0338232326df645404182e2c7982a52c06939d0436df64540f32c5272982a52c0b1a94e626bf64540d1178c5b962a52c0528770276cf645402a8e03af962a52c07a5c0afe6df64540e3998697962a52c04bd86d066ef6454071b092ea962a52c020afacd96ff64540b9a40f02972a52c0503349d16ff64540959d7e50972a52c08a17b08971f64540
  bbox:
  - -72.665613
  - 43.9251521
  - -72.6654271
  - 43.9253399
publishable: true
---

# 85000568 — Kimball Public Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement; judged HELD, mean 3.2, see
`JUDGE.md`), `stage-5.gltf` (fix round addressing the judge's largest
discrepancy; no stage-4, judge gate). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30 and
rendered with `pipeline/render_gltf_png.py` against the nomination evidence
(regression check in `JUDGE.md`). **Pending independent re-judge; no
stage-5 score claimed. Status held.**

## Evidence

1902 Kimball Public Library, 60x35ft 7x5 bay 1.5-story brick classical, sandstone trim, eaves-front west to Main St, entrance recessed behind wide semicircular arch in projecting central pavilion, Palladian windows gable ends north/south, large copper dome iron cresting center slate roof, rusticated granite raised basement, red pressed brick, sandstone quoins/frieze name (plain band), bank of 4 windows above arch with Ionic colonnettes, date 1902, modillioned pediment bulls-eye, five first-floor windows each side elevation, basement windows (Sec.7). Photos 1-3 viewed.

## Match decision

named 'Kimball Public Library', score 56.9, 8.1m, area 208m2 vs documented 195m2; nearer unnamed ca048fbe (0.7m, 139m2) explicitly rejected by name/size - it is adjacent massing between library and Chandler; Chandler footprint rejected. Anchor = footprint ring vertex-mean (-72.6655217, 43.925247925), never
the NRHP point (-72.66565297199998, 43.92538338500003).
Footprint problem: none.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; eave 6.4m,
   total 13.8m. Raised basement+first story eave 6.4m, slate gable ridge 10.0m, pavilion pediment 10.8m, copper dome to 13.8m; Overture height 6.1m near eave.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks. Stage-5 fix: Copper dome rebuilt in patina-green accent material as a staged bell dome (drum, springing ring, iron cresting, two cone stages, finial) replacing the pointed tan cone; entrance arch now a sandstone archivolt over a recessed arch with impost blocks, sidelights, and Ionic colonnettes/pilasters articulating the four-window bank; end Palladian windows now centre arch plus side lights; red pressed brick now renders red (wall baseColorFactor set, sandstone trim for basement/quoins); panelized walls so end/basement windows are not occluded by wall triangulation. Candidate bytes 368575, sha256 0c30e7a95817b69e822fe4a2e52be9887323a111ecac4c0c9be5d6bd0b34d96b.
