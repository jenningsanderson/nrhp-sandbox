---
nrhp_ref: '78000541'
name: Pearce General Store
state: arizona
county: cochise
city: Pearce
address: Ghost Town and Pearce Rd.
gers_id: e450cbd2-7780-4394-95e9-f7d5164fc955
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -109.82148476
lat: 31.90495624
eave_height_m: 3.9
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000541.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000541.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000541
sculpt: sculpt.py
anchor:
  lon: -109.82148476
  lat: 31.90495624
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e0675c3890745bc0361a65a2ade73f408f0bbdb497745bc090c18a53ade73f40128eb4af97745bc0ce1f2e94a7e73f40988ae83290745bc0757808e3a7e73f40e0675c3890745bc0361a65a2ade73f40
  bbox:
  - -109.8217594
  - 31.9049008
  - -109.8213012
  - 31.9049932
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78000541 — Pearce General Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix addressing judge's largest discrepancy; awaiting re-judge. Judge scores in JUDGE.md are for stage-3.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Rectangular single-story adobe store, documented 180x45ft, gabled roof, boomtown facade on east end in pressed metal with finials, shed-roof porch across facade, double-door entry flanked by large arched windows and pressed-metal pilasters, brick chimney on side (photos), 20-22in adobe walls. Photos 1,2,5 viewed.

## Match decision

Chosen GERS `e450cbd2-7780-4394-95e9-f7d5164fc955` v1, score 11.0, dist 29.0 m,
area 418.7 m², name None, sources ['OpenStreetMap']. Only candidate within 370m, 29.0m away, 43.2x9.7m long-thin shape convergent with documented 180x45ft proportions (footprint shorter, possibly partial). Score 11.0, identity_held.
Anchor = footprint ring vertex-mean (-109.82148476, 31.90495624), never the NRHP point
(-109.82171764699996, 31.904638822000038).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled block 43.2×9.7 m on footprint axes
   (u at 0.7°, offset (-4.3,-1.0) within footprint), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows on the modelled walls per Section 7/photos.
3. Refinement: bands/cornices, attached porches/canopies, chimneys/crosses/signs only as documented;
   lettering not modelled.

5. Fix round (stage-5, vs stage-3 judge): model extended to documented 180x45ft centred on footprint anchor (footprint too-small, identity still held); regular narrow arched side windows, pressed-metal pilasters flanking east double door/arched windows, boomtown facade + shed porch at documented width. Regression check: no added
   complexity without nomination/photo evidence; window regularity retained/restored.

Heights eave 3.9 m / total 5.6 m from nomination form and photo proportion.
Wall [0.8, 0.7, 0.56, 1], roof [0.6, 0.58, 0.55, 1], accent [0.45, 0.38, 0.3, 1], texture adobe.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient or footprint identity was the limiting factor.

## Judge reviews

# Judge review — 78000541 (Cochise, az3-0)

Independent judge (did not sculpt). Evidence: nomination Text/Photos in cache-az3-0 (Section 7/inventory form as available; not-digitized cases noted in critique), candidate.gltf rendered with pipeline/render_gltf_png.py and compared with photo sheets. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 3/2/3/4/2 = 2.80
Verdict: HELD
Largest discrepancy: footprint/model 43.2x9.7m is well short of documented 180x45 ft (54.9x13.7m), so the store is undersized in both dimensions
footprintProblem: too-small

## Critique
Long adobe store, gable roof, east boomtown pressed-metal facade, shed porch, finials and side brick chimney match photos. But identity is shape-only (score 11, 29m), facade double door/large arched windows/pilasters are not legible, side openings sparse.

## Regression/detail check
Boomtown silhouette, finials and chimney are documented; window regularity is too sparse rather than over-complicated.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt or fix). Evidence: nomination Text/Photos in cache-az3-0 (photo sheets viewed; text-only/not-digitized cases noted), stage-5 candidate.gltf rendered with pipeline/render_gltf_png.py and compared with evidence and stage-3 render. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: model extends to documented 180x45ft beyond the too-small, shape-only footprint, so identity/footprint fit remain held
footprintProblem: too-small

### Critique
Long adobe store at documented length with gable roof, east boomtown pressed-metal facade, shed porch, finials, pilasters, double door/arched windows and side brick chimney matches photos in kind. Facade detail is small in render, side arched windows are sparse, and match score 11/29m identity is unresolved.

### Regression/detail check
Extension and pilasters are documented, no unevidenced complexity; side windows regular narrow arches, finials present, no signage lettering.
