---
nrhp_ref: '14001077'
name: Cedar Hill
state: rhode-island
county: Kent
city: Warwick
address: 4157 Post Rd.
gers_id: 31a5c4fd-8aae-448f-a24e-2b7de2f2b264
overture_version: 2
status: held
held_reason: assumptive/reassigned/merged-or-partial-complex identity per README match
  decision; ships held with quality noted
lon: -71.4529377875
lat: 41.6784087875
eave_height_m: 11.0
total_height_m: 16.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14001077.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14001077.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14001077
sculpt: sculpt.py
anchor:
  lon: -71.4529377875
  lat: 41.6784087875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000fb00497dfedc51c0c3610e27d5d6444060f76750fedc51c094cf3ccad2d6444009a7052ffadc51c0e757ce39d3d644402117e64efadc51c06810d54ad7d64440fdb0941bfbdc51c06e15c440d7d644407429ae2afbdc51c0e4e3c924d9d64440309ba50900dd51c08b5649bfd8d64440a1b2abdaffdc51c0289d4830d5d64440fb00497dfedc51c0c3610e27d5d64440
  bbox:
  - -71.4531273
  - 41.6783078
  - -71.45277
  - 41.6785017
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

# 14001077 — Cedar Hill

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` and compared
with the nomination photos. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- 1871-77 Gothic Revival granite mansion, 3.5 storeys (appears 2.5, cornice above 2nd floor), four full-height gabled projecting pavilions, cross-gable/hip roof, gabled dormers, pointed-arch windows, ornate bargeboards (Section 7).
- Main block approx 57ft N-S x 44-50ft E-W, 53ft high; 3.5-storey gable-roofed service ell west (37x28ft, slightly lower); massive hip-roofed porte-cochere north (18ft sq, Tudor arches); elaborate 1-storey hip-roofed wood wrap-around porch east/south/west (12ft wide E/S).
- Pink salt-and-pepper granite walls, gray-blue granite trim/belt courses/quoins/lintels; six chimneys paired pots; tripartite 1st-floor windows, paired 2nd, wall dormers pointed-arch. Complex: carpenter shop, stable, fire station contributing - mansion only, flagged.

## Match decision

Chosen 31a5c4fd score 38.9, polygon-overlap 1.00, area 492.9m2, margin 8.9 over next; outline 29.7x21.5m fits main block+ell+porch/porte-cochere. Rejected 455cf07b/82b26761 etc. as estate outbuildings within polygon. Identity: confident, complex main only.
Chosen GERS 31a5c4fd-8aae-448f-a24e-2b7de2f2b264 (Overture version 2, score 38.9, dist 31.1m, area 492.9m2).
Anchor = footprint ring vertex-mean (-71.4529377875, 41.6784087875), never the
NRHP point (-71.45239148072342, 41.67834744503685).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Main block about 53ft/16.2m above grade per Section 7; cornice above 2nd floor, 3.5 storeys inside; Overture height 7.23m rejected as under-read.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering on signs/friezes is a plain band, not modelled text.

5. Stage-5 judge fix (HELD mean 3.30): pavilion gables steepened to
   15.8-16.0 m ridges with bargeboard finials/brackets and a fourth
   full-height west pavilion added; wrap porch flat slabs replaced with
   hip-pitched roofs, sturdier posts (r0.24), deck and rails (floating east
   columns removed); tripartite 1st-floor / paired 2nd-floor pointed windows
   on pavilions and flanks, east pointed wall dormers; walls pink
   salt-and-pepper granite with gray-blue belt courses/quoins/porch deck.
   Regression check vs stage-3: openings regular, six chimneys/porte-cochere
   kept. `rounds/stage-5.gltf` = candidate, rebuilt clean, rendered.

## Judge reviews

# Judge review — 14001077 Cedar Hill

Independent critical judge (did not sculpt this model). Candidate rendered to
judge-render.png from rounds/stage-3.gltf and compared with cache-kent-2
nomination photos/text, README evidence and sculpt.py; regression/detail/
identity pass included (window regularity, bay rhythm, silhouette details,
stage-1 vs stage-3, match identity). Pass bar: mean >=3.5, no category <3,
footprint fit >=3. Ship everything with quality noted either way.

Final scores: massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.0, footprint fit 4.0 (mean 3.30)
Verdict: HELD-QUALITY (shipped, noted)
Largest discrepancy: Steep Gothic cross-gable pavilion silhouette flattened into a hip-roof block with only three shallow pavilions; wrap porch is a flat slab on spindly posts
footprintProblem: false - polygon-overlap 1.00, score 38.9, outline fits main block+ell+porch/porte-cochere; complex main only, outbuildings correctly excluded

Justification: Massing includes main block, west service ell, east/north/south pavilions, wrap porch, north porte-cochere and six chimneys at documented 53 ft height. Historic photos show taller, steeper, more numerous gabled pavilions and ornate bargeboards; model roof reads hip-dominant. Openings: some pointed-arch windows but tripartite/paired rhythm and pointed wall dormers largely missing. Materials: grey-brown reads neither pink salt-and-pepper granite nor gray-blue trim contrast. Regression/detail: dormers/chimneys added without window irregularity; identity confident. Render judge-render.png vs cache-kent-2 sepia exterior photos + Section 7.

Fixes: Steepen pavilion gables, add fourth pavilion/bargeboard trim; make porch roof hip-pitched with sturdier posts/rail; tripartite+paired pointed windows and wall dormers; pink granite walls with contrasting blue-grey trim/quoins.

## Re-judge — stage-5 (independent, did not sculpt)

Rendered rounds/stage-5.gltf (=candidate.gltf) to rejudge-render.png; compared
with stage-3 judge-render.png, README stage-5, sculpt.py and cache-kent-2
nomination text/photos (incl. sepia historic exteriors). Pass bar: mean >=3.5,
no category <3, footprint >=3.

Re-judge scores: massing/roof 4.0, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 4.0 (mean 3.70)
Verdict: PASS
Largest discrepancy: Main hip roof still dominates and partly buries the pavilion gables, and the documented wrap porch is modelled east+south only (west run missing); gray-blue trim/deck reads over-saturated blue vs granite
footprintProblem: false - polygon-overlap 1.00, score 38.9, outline fits main block+ell+porch/porte-cochere; complex main only, outbuildings correctly excluded

Justification: Stage-5 fixes land in render: four full-height pavilions with steep gables to 15.8-16.0 m (near documented 53 ft) and bargeboard brackets/finials, so the Gothic cross-gable silhouette now reads against the historic photos; flat porch slabs replaced by hip-pitched roofs on sturdier posts with deck/rails and floating east columns removed; tripartite 1st-floor / paired 2nd-floor pointed windows and east pointed wall dormers present in regular rhythm; walls pink salt-and-pepper granite with gray-blue belt courses/quoins; six chimneys and north porte-cochere kept. Regression/detail: no irregular-window regression, added detail is documented except minor finial cones; total height 16.45 m slightly over 53 ft. Passes all three bar conditions; remaining gaps are refinement, not identity/massing failure.
