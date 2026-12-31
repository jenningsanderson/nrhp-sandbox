---
nrhp_ref: '71000015'
name: Christopher Rhodes House
state: rhode-island
county: Kent
city: Warwick
address: 25 Post Rd.
gers_id: 4decaf79-94e5-425e-93dd-d1723cd0f261
overture_version: 1
status: held
held_reason: assumptive/reassigned/merged-or-partial-complex identity per README match
  decision; ships held with quality noted
lon: -71.390839175
lat: 41.763702725
eave_height_m: 6.1
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000015.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000015.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000015
sculpt: sculpt.py
anchor:
  lon: -71.390839175
  lat: 41.763702725
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002931be1e02d951c0615518b6c1e1444045e570f703d951c025654117c3e14440636eade504d951c08c08104fc0e14440101a660d03d951c05db8bdeebee144402931be1e02d951c0615518b6c1e14440
  bbox:
  - -71.3909239
  - 41.7636393
  - -71.3907544
  - 41.7637662
publishable: false
footprint_problem: too-big
quality:
  verdict: null
  score: null
  scores_massing_openings_features_materials_footprint: null
  footprint_fit: null
  held_reason: assumptive/reassigned/merged-or-partial-complex identity per README
    match decision; ships held with quality noted
  sculptor_agent: 2e79d2f7-0fc9-487c-bddd-cfe69f8f279c
  judge_agent: 3078d5e1-adf6-47d1-aa02-ce2683a5ebfd
  fix_agent: 5b05ce57-3aaf-4bf2-b15d-424969fa80d1
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 71000015 — Christopher Rhodes House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` and compared
with the nomination photos. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- c.1800 timber-frame clapboard, stone basement, 2.5 storeys gable roof; front long east side five bays, ends four bays; short 1-storey hip-roofed rear ell NW with centre chimney (Section 7).
- Two brick chimneys through ridge; eaves cornice brought forward over second-floor windows east/west; two wide bow windows front first floor (later).
- Entrance: semicircular fanlight, moulded architrave, three-part keystone piercing triangular pediment with modillions/dentils over Ionic pilasters, floral bosses in frieze (photo detail).

## Match decision

Chosen 4decaf79 score 35.3 dist 4.7m area 108.8m2 (10.5x10.45m rotated square, front SE/E), margin 4.9 over 1cba958e south neighbour (91m2). Flagged: footprint smaller than 5x4-bay description implies, rear ell not in footprint. Identity: score/margin, provisional.
Chosen GERS 4decaf79-94e5-425e-93dd-d1723cd0f261 (Overture version 1, score 35.3, dist 4.7m, area 108.8m2).
Anchor = footprint ring vertex-mean (-71.390839175, 41.763702725), never the
NRHP point (-71.39097785599995, 41.76369528600003).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.1m/ridge 9.2m from 2.5 storeys in nomination; no Overture height.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering on signs/friezes is a plain band, not modelled text.

5. Stage-5 judge fix (HELD mean 3.10): out-of-footprint rear ell removed
   (documented ell is absent from the square 10.5x10.45 m footprint; not
   modelled without evidence, identity stays provisional); flat bow boxes
   replaced with curved half-cylinder bows with centre + angled lights;
   entrance gains Ionic pilasters with capitals/volutes, dentils, floral
   bosses and keystone piercing the pediment; gable sharpened (ridge
   9.2->9.7 m, ridge cap, cornerboards), stone basement raised to 0.95 m.
   Regression check vs stage-3: 5-bay front / 4-bay ends regular, no
   unsupported massing. `rounds/stage-5.gltf` = candidate, rebuilt, rendered.

## Judge reviews

# Judge review — 71000015 Christopher Rhodes House

Independent critical judge (did not sculpt this model). Candidate rendered to
judge-render.png from rounds/stage-3.gltf and compared with cache-kent-2
nomination photos/text, README evidence and sculpt.py; regression/detail/
identity pass included (window regularity, bay rhythm, silhouette details,
stage-1 vs stage-3, match identity). Pass bar: mean >=3.5, no category <3,
footprint fit >=3. Ship everything with quality noted either way.

Final scores: massing/roof 3.0, openings/bays 3.5, features 3.0, materials/color 3.5, footprint fit 2.5 (mean 3.10)
Verdict: HELD-QUALITY (shipped, noted)
Largest discrepancy: Square 10.5x10.45 m block cannot carry documented 5-bay front x 4-bay ends at farmhouse proportions, and modelled rear ell sits outside the footprint that lacks it
footprintProblem: true - footprint smaller than description and rear ell absent from footprint; identity provisional (score 35.3, margin 4.9)

Justification: Five-bay front with bow windows flanking fanlight/pediment entrance, four-bay ends, two ridge chimneys and eaves caps present in code/render. Bow windows are flat-front boxes, not bows; entrance Ionic pilasters/keystone/bosses reduced to posts and slab. Square massing reads as cube with gable cap vs photo/text. White clapboard plausible. Regression/detail: bay rhythm regular, but ell added beyond footprint is unsupported complexity. Render judge-render.png vs cache-kent-2 photos.

Fixes: Re-check match/footprint size and ell location before iterating form; curve bow windows; add Ionic pilasters, keystone and fanlight detail; do not model ell outside footprint without evidence.

## Re-judge — stage-5 (independent, did not sculpt)

Rendered rounds/stage-5.gltf (=candidate.gltf) to rejudge-render.png; compared
with stage-3 judge-render.png, README stage-5, sculpt.py and cache-kent-2
nomination text/photos. Pass bar: mean >=3.5, no category <3, footprint >=3.

Re-judge scores: massing/roof 3.0, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 2.5 (mean 3.30)
Verdict: HELD
Largest discrepancy: Square 10.5 x 10.45 m block still cannot carry documented 5-bay front x 4-bay ends at farmhouse proportions, and the documented short rear ell is now absent entirely
footprintProblem: true - footprint smaller than description implies and rear ell absent from footprint; identity provisional (score 35.3, margin 4.9)

Justification: Stage-5 correctly removes the unsupported out-of-footprint ell rather than inventing its place, replaces flat bow boxes with curved half-cylinder bows with centre + angled lights (visible in render), and adds Ionic pilasters with capitals/volutes, dentils, floral bosses and keystone piercing the pediment; stone basement raised to 0.95 m, gable sharpened with ridge cap/cornerboards, two ridge chimneys and eaves caps kept, white clapboard plausible. But massing remains a steep-gabled cube vs the long front in the photo, and removing the ell trades a footprint violation for a completeness gap - both trace to the provisional square match. Regression/detail: 5-bay/4-bay rhythm stays regular, no unsupported massing or irregular windows; de-complexification was evidence-based. Held on footprint fit and mean. Next fix: re-check match/footprint size and ell location before further form iteration.
