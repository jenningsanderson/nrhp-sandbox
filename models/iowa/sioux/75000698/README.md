---
nrhp_ref: '75000698'
name: Zwemer Hall, Northwestern College
state: iowa
county: Sioux
city: Orange City
address: 101 7th St. SW
gers_id: 85d9236d-d78e-4a66-a630-1561587334ec
status: held
held_reason: "reassigned-footprint gate: index GERS/anchor update + orientation (north entry/NW circular vs modelled south) unresolved"
footprint_problem: "CHECKED reassigned+orientation gate (stage-5 re-judge, FAILS): county index still tops ba482972 'Vogel Welcome Center' (wrong building); model uses 85d9236d named 'Zwemer Hall'. Text/photo require north Roman-arch entry and NW circular extension; model puts entry, circular turret, tower tiers and front gable on the south (rot180 north face is a plain regular arch grid with tower behind roof). Coordinator must update index GERS/anchor AND resolve/rotate orientation before publish; outline 543m2 vs nomination 454m2 additions now separated but south curve taken as turret."
lon: -96.05830741
lat: 42.99794887
eave_height_m: 11.0
total_height_m: 27.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75000698.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75000698.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75000698
quality:
  verdict: HELD
  mean: 3.20
  scores: {massing_roof: 3.5, openings_bays: 3.0, features: 3.5, materials_color: 3.5, footprint_fit: 2.5}
  footprint_problem: "CHECKED reassigned+orientation gate (stage-5 re-judge, FAILS): county index still tops ba482972 'Vogel Welcome Center' (wrong building); model uses 85d9236d named 'Zwemer Hall'. Text/photo require north Roman-arch entry and NW circular extension; model puts entry, circular turret, tower tiers and front gable on the south (rot180 north face is a plain regular arch grid with tower behind roof). Coordinator must update index GERS/anchor AND resolve/rotate orientation before publish; outline 543m2 vs nomination 454m2 additions now separated but south curve taken as turret."
  held_reason: "reassigned-footprint gate: index GERS/anchor update + orientation (north entry/NW circular vs modelled south) unresolved"
  review_status: "independent RE-judge stage 5 (did not sculpt), 2026-12-31; see JUDGE.md"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -96.05830741
  lat: 42.99794887
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 010300000001000000160000004edb7525b80358c0ebf6a3f2c07f454017e7b9cfbb0358c080b67af3c07f454088e41a55bc0358c05637cdf1c07f4540b1edfec2bc0358c0f7d26fbac07f4540d595cff2bc0358c0b559ab2cc07f4540d595cff2bc0358c0cee33098bf7f4540171230babc0358c0275d4425bf7f454088e41a55bc0358c0da35c6f3be7f454088e41a55bc0358c0f2d9f0aabd7f4540b18e3e41bd0358c0f2d9f0aabd7f4540464e1542bd0358c08258912cbb7f4540a029858abb0358c02f5a3629bb7f4540a029858abb0358c0e8db82a5ba7f4540b8544a74bb0358c0a15dcf21ba7f4540fad0aa3bbb0358c05adf1b9eb97f4540b86eefbfba0358c06088e64bb97f45408f37f92dba0358c00080ad5cb97f45408fc4cbd3b90358c0060fd3beb97f4540184f4efeb80358c0060fd3beb97f4540184f4efeb80358c09bb40474ba7f45407e5f121db80358c09bb40474ba7f45404edb7525b80358c0ebf6a3f2c07f4540
  bbox: [-96.0584264, 42.9978423, -96.0581124, 42.9980759]
publishable: false
---

# 75000698 - Zwemer Hall, Northwestern College

Bespoke `sculpt.py` (no arguments, writes `candidate.gltf`; final script = stage 5).
Rounds `rounds/stage-1.gltf` massing, `stage-2.gltf` openings/features,
`stage-3.gltf` materials/refinement, `stage-5.gltf` judge fix (candidate). `render.png` via `pipeline/render_gltf_png.py`.
Nomination Text/Photos cache-first from hidden_files/iowa-2026-12-31/nps-cache/;
Mapillary not used. Index/county README untouched (coordinator's). Status: **held** (independent judge 2026-12-31, mean 3.10, HELD; see JUDGE.md).

## Evidence
Sec.7: 1894 Romanesque Revival, 68x72 ft, 90-ft hexagonal tower tiers, Roman-arch entry, buttresses/gables, circular NW extension, Mankato rock/brick/cream trim. Photo confirms tower belfry/pyramidal cap, round turret, front gable.

## Match decision
**IDENTITY CORRECTION: index top ba482972 'Vogel Welcome Center' rejected (wrong building); modelled on 85d9236d named 'Zwemer Hall', 161 m from stale NRHP point. footprintProblem: outline 543 m2 vs nomination 454 m2 (additions/merged); S-edge curve taken as round extension, front modelled south — coordinator must update index GERS/anchor.**

## Stages
1. Massing/footprint lock. 2. Openings/identity features. 3. Materials/refinement (candidate).

## Gaps
Orientation (front south vs text north entry) unresolved from footprint curve; additions inside outline not separated.

## Independent judge (2026-12-31, did not sculpt)
Mean 3.10 — massing 3.0, openings 3.5, features 3.5, materials 3.0, footprint 2.5; verdict HELD. footprint_problem checked: CHECKED reassigned gate: index top ba482972 'Vogel Welcome Center' rejected as wrong building; modelled on 85d9236d named 'Zwemer Hall' 161m from stale NRHP point. Coordinator must update index GERS/anchor to reassigned footprint before publish; outline 543m2 vs nomination 454m2 (additions/merged), front modelled south vs text/photo north entry, orientation unresolved. Largest discrepancy: Resolve orientation against footprint curve/photo (north Roman-arch entry, NW circular extension) and update index to 85d9236d; separate additions inflating outline vs 68x72ft. Full review in JUDGE.md.

## Stage 5 fix (2026-12-31) — status: held, re-judged stage 5
Historic 68×72 ft block (u −5.1..15.7 × v −7.9..14.0) separated from lower west and subordinate SE additions, honouring outline L/notches instead of one merged wing; true hexagonal tower prism with belfry/tier arches on three faces; Mankato rock/cream materials (lighter wall, stone basement, floor bands, corner quoins). Entry moved clear of turret. Orientation (north entry vs modelled south) and index GERS/anchor gates unchanged — still unresolved.
Candidate rebuilt from clean final `sculpt.py` (stage 5), copied to `rounds/stage-5.gltf`, `render.png` regenerated. Quality scores above are the stage-3 independent judge's, unchanged; identity/footprint gates remain HELD after stage-5 re-judge (see below).

## Independent RE-judge, stage 5 (2026-12-31, did not sculpt)
Mean 3.20 — massing 3.5, openings 3.0, features 3.5, materials 3.5, footprint 2.5; verdict **HELD** (pass bar mean >=3.5, no category <3, footprint >=3, identity gates pass). Gate: CHECKED reassigned+orientation gate (stage-5 re-judge, FAILS): county index still tops ba482972 'Vogel Welcome Center' (wrong building); model uses 85d9236d named 'Zwemer Hall'. Text/photo require north Roman-arch entry and NW circular extension; model puts entry, circular turret, tower tiers and front gable on the south (rot180 north face is a plain regular arch grid with tower behind roof). Coordinator must update index GERS/anchor AND resolve/rotate orientation before publish; outline 543m2 vs nomination 454m2 additions now separated but south curve taken as turret. Largest discrepancy: Resolve orientation against footprint/photo (north Roman-arch entry, NW circular extension, tower/gable order as in photo) and update index to 85d9236d; then re-judge. Do not publish south-front composition. Full review appended in JUDGE.md. No sculpt edits by re-judge; candidate = rounds/stage-5.gltf (md5-verified).
