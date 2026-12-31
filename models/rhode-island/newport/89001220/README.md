---
nrhp_ref: '89001220'
name: Taylor--Chase--Smythe House
state: rhode-island
county: Newport
city: Newport
address: Chase Ln., Naval Education and Training Center
gers_id: 0365d284-53b9-4f78-96fe-78865cd8456b
overture_version: 2
status: held
lon: -71.3061666
lat: 41.5254564
eave_height_m: 6.4
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89001220.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89001220.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89001220
sculpt: sculpt.py
anchor:
  lon: -71.3061666
  lat: 41.5254564
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000060000006b91fea897d351c0a82c544843c34440119f854e99d351c0f0969af342c34440521be61599d351c0e5daabea40c34440ca822e8697d351c0ea69d14c41c34440ca99379897d351c0e4a6615342c344406b91fea897d351c0a82c544843c34440
  bbox:
  - -71.3062321
  - 41.5254186
  - -71.3061233
  - 41.5254908
publishable: false
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; provisional fragment alignment (56.8m2 main fragment, ell fragments
  misalign); identity provisional
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues; provisional fragment alignment (56.8m2 main fragment, ell
    fragments misalign); identity provisional
  sculptor_agent: null
  judge_agent: cf026df3-3480-4e74-be42-412a39f5e7b4
  fix_agent: 424ecbc2-2500-4ae1-bfcf-8cd974b2c76e
  rejudge_agent: fc541eaf-813d-47d2-b1e5-748e25a15d34
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 89001220 — Taylor--Chase--Smythe House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate (sha256 `2e631e87633c14f28f9a1c2b6bfc90d48cdb00f9b5b3ef80b3508623e4595086`), verified standalone rerun exit 0.
Facade-facing `render.png` rendered (cache render_mpl.py, same projection
as pipeline/render_gltf_png.py) and compared with nomination photos. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

Nomination: 'wood frame, two-story, clapboarded, gable-roofed... random stone foundation... five bays across south (front) elevation... two-room kitchen ell on west side of north elevation; glass-enclosed porch wraps west and south elevations and becomes porte-cochere in southeast corner'; centre stone chimney removed c.1850, fireplaces moved to walls between room pairs. Photo 1 south front confirms white five-bay upper facade with shutters, full-width glass porch below, porte-cochere right, chimney at east end.

## Match decision

Zero candidates at NRHP point (-71.3181,41.5252, in/near bay). Rematched in wider pool by exact name: three 'Taylor-Chase-Smythe House' footprints at c.(-71.3061,41.5255), c.1.0km east on Naval Station; main 0365d284 v2 area 56.8m2 chosen as anchor, north ell fragment fc4f2c77 (29.4m2, centre c.13m north of main anchor) and third named fragment 9a5e4aa8 (15.9m2, SE) — documented NW kitchen ell modelled from nomination, fragment positions do not cleanly align, flagged provisional, fragmented-ell-separate.
Chosen GERS 0365d284-53b9-4f78-96fe-78865cd8456b (Overture version 2).
Anchor = footprint ring vertex-mean (-71.30616664, 41.52545640), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: explicit baseColorFactor every material, panelized
   walls/roofs, openings proud, dark coherent glazing; Two storeys eave 6.4m, gable ridge 9.6m.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is a plain band, not modelled text. Held,
publishable false, awaiting independent judge.

## Stage-5 fix (after independent stage-3 judge mean 3.1, HELD)

Main block shrunk to 8.4x6.8 m so its extent sits on the chosen 56.8 m2 fragment; kitchen ell reduced and fenestrated at scale on both floors/faces, with extent beyond the chosen footprint explicitly flagged (ell is a separate named fragment c.13 m north; alignment provisional, identity provisional kept). Shutters, brick chimneys, finer porch glazing divisions, lattice slats over stone foundation.
Explicit documented `baseColorFactor` on every material including extra documented materials, 0.9 m panelized walls/roofs/gables, openings proud of walls, subdivided glazing as coherent dark grids (no X shards), valid texture kind. Candidate = `rounds/stage-5.gltf` (sha256 `af145f3ec209376b0ef853780c56d828c0ecbb9a5958bf12bce6037356c06ee7`), verified standalone from this folder (`rm candidate.gltf && python3 sculpt.py`, exit 0) and by hash equality. Facade-facing `render.png` rendered and checked. **Sculptor only — held, publishable false, awaiting independent re-judge; no score or verdict claimed for stage-5.**

## Stage-7 fix (after independent stage-5 re-judge mean 3.0, HELD)

Extent aligned closer to the chosen 56.8 m2 fragment: kitchen ell compressed (depth 9.0 to 7.8 m) against the main block with random-stone foundation, porte-cochere reduced; ell extent beyond the chosen footprint and provisional alignment still explicitly flagged. Porch glazing rescaled to sash scale: ten narrower south lights and five west lights with muntin bars in lighter glass, replacing the over-scaled dark panes.
Explicit documented `baseColorFactor` on every material including extra documented materials, 0.9 m panelized walls/roofs/gables, openings proud of walls, brick chimneys and stone/granite foundations where documented, subdivided glazing as coherent grids, valid texture kind. Candidate = `rounds/stage-7.gltf` (sha256 `c4a0474086cb86386cc81770526b5d0d62952ee5c5ef46ac113a0ddf3e6dc480`), verified standalone from this folder (`rm candidate.gltf && python3 sculpt.py`, exit 0) and by hash equality. Facade-facing `render.png` rendered and checked. **Sculptor only — held, publishable false, awaiting independent re-judge; no score or verdict claimed for stage-7.**

## Judge reviews

# Judge review — 89001220 Taylor--Chase--Smythe House

Independent judge (depth-2; did not sculpt this model). Stage-3 candidate
judged unchanged: candidate.gltf sha256 verified identical to
rounds/stage-3.gltf and to the sha256 recorded in README.md.
Own facade renders (4 elevations + 2 iso, z-buffer/painter depth sort)
in cache-newport-9/judge-renders/89001220.png, compared against nomination
Section 7 text and photos in cache-newport-9. Regression/detail pass:
window regularity, bay rhythm, silhouette signature features, colours,
panelization and proud glazing checked per elevation.

Identity / footprint: Name-exact rematch c.1km east of the NRHP point (which falls in/near the bay): three same-named fragments (main 56.8m2 chosen, ell 29.4m2 c.13m north, third 15.9m2 SE) do not cleanly align with the documented NW kitchen ell. Normalized footprintProblem: one-of-several (README fragmented-ell-separate); alignment, not name, is the problem, so FP 2.5.

footprintProblem: one-of-several

Assessment: South front matches Photo 1 in essence: five-bay upper facade, full-width glass-enclosed porch, SE porte-cochere. Shutters absent; chimneys white (photo shows dark east chimney); porch glazing panes oversized. White clapboard correct; glazing proud/dark.

Largest discrepancy: Modelled house+ell extent does not sit convincingly on the chosen 56.8m2 main fragment; the blank ell mass is oversized/undetailed and fragment positions misalign with the documented plan.

Final scores: massing/roof 3.0, openings/bays 3.5, features 3.0, materials/color 3.5, footprint fit 2.5 (mean 3.1)

Verdict: **HELD** (pass bar mean >=3.5, no category <3, footprint fit >=3; shipped with quality noted either way)

Fix list (next round, largest discrepancy first):
- Reconcile model plan with the three named fragments (survey-grade alignment) or flag extent beyond footprint explicitly.
- Detail kitchen ell openings; shutters; dark/stone chimney; finer porch glazing divisions and lattice foundation.

## Independent re-judge — stage-5

Independent re-judge (depth-2; did not sculpt). Candidate verified identical to
`rounds/stage-5.gltf` and to README stage-5 sha256 prefix `af145f3ec209`. Own facade
renders (4 elevations + 2 iso, depth-sorted z-buffer/painter) in
cache-newport-9/rejudge-stage5/89001220.png, compared against nomination Section 7
text and photos in cache-newport-9. Regression/detail pass: opening regularity,
bay rhythm, silhouette signature features, colours and proud glazing checked.

Assessment: Main block shrunk, kitchen ell fenestrated both floors/faces, shutters, brick chimneys, lattice over stone foundation read. Ell beyond chosen footprint explicitly flagged; fragmented-ell evidence recorded as one-of-several.

Largest discrepancy: House+ell+glazed-porch extent still does not sit convincingly on the chosen 56.8 m2 fragment; ell alignment is provisional and the porch glazing is over-scaled/dark.

footprintProblem: one-of-several

Re-judge scores: massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 2.5 (mean 3.0)

Verdict: **HELD** (pass bar mean >=3.5, no category <3, footprint fit >=3; shipped with quality noted either way)

## Independent re-judge — stage-7

Independent re-judge (depth-2; did not sculpt or fix). Candidate verified identical to
`rounds/stage-7.gltf` (sha256 prefix `c4a0474086cb`); sculpt.py rerun standalone
no-args in scratch (uv) reproduced candidate.gltf byte-identically. Own facade
renders (4 elevations + 2 iso, painter depth sort) in
cache-newport-9/rejudge-stage7/89001220.png, compared against nomination Section 7
text and Photo 1. Category order: massing/roof, openings/bays, features,
materials/color, footprint fit. Systemic checks: explicit baseColorFactor on
every material, valid clapboard texture kind, brick chimneys, stone foundation,
panelized walls/roofs, proud glazing — all verified.

Assessment: Porch glazing rescaled to sash scale in lighter glass is verified
and a clear improvement; ell compressed toward the 56.8 m2 fragment. The ell
still presents a blank east slab, porte-cochere posts read as floating sticks,
and the house+ell+porch extent still does not sit convincingly on the chosen
fragment. Identity-held override stands (provisional fragment alignment): even
a PASS would ship held-shipped.

Largest discrepancy: Provisional fragment alignment — modelled extent still exceeds/misaligns with the chosen 56.8 m2 fragment, capping footprint fit.

footprintProblem: one-of-several

Re-judge scores: 3.0/3.5/3.0/3.5/2.5 = 3.1

Verdict: HELD

Further iteration (stage-9): not worthwhile — identity/footprint-capped by the fragmented provisional alignment; survey-grade fragment reconciliation, not polish, is the blocker.
