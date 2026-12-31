---
nrhp_ref: 00001588
name: Jenson, Nels and Minnie, House
state: utah
county: box_elder
city: Brigham City
address: 136 East 100 South
gers_id: aed2e15d-4678-4aea-9812-8357d325f6d5
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -112.01332926153847
lat: 41.50790470769231
eave_height_m: 7.2
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001588.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001588.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001588
anchor:
  lon: -112.01332926153847
  lat: 41.50790470769231
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000e000000aefb7db5d9005cc0c4995fcd01c144409718703bd9005cc02fda88cc01c144400259993ad9005cc0874d64e602c144406d99c239d9005cc09956f95404c14440fbc33b65da005cc0c2d5a65604c144403164d064da005cc0b022febc04c1444072dd94f2da005cc045e2d4bd04c144403d3d00f3da005cc01cd9f04f04c1444001ace9d5db005cc045589e5104c144402a2b97d7db005cc0d5d63ed301c1444037f3f5c6da005cc0ac5791d101c14440015361c7da005cc04d69fd2d01c14440795be9b5d9005cc023ea4f2c01c14440aefb7db5d9005cc0c4995fcd01c14440
  bbox:
  - -112.0134181
  - 41.5078483
  - -112.0132584
  - 41.5079572
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: c2127479-871a-4cf6-a779-3800a0c90367
  judge_agent: 07672e8b-f5a2-46de-a045-5858247f6095
  fix_agent: 812e4720-8b7a-4457-b182-685d12522b39
  rejudge_agent: fcdc8a47-9df9-4a0f-abb3-8f1c0b874abc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 00001588 — Jenson, Nels and Minnie, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

c.1893 two-and-one-half-story brick Victorian Eclectic central-block-with-projecting-bays house, one of largest in city; narrow end/primary facade north to 100 South with projecting gabled bay, covered two-story front porch with balcony, turned columns, decorative frieze/brackets; shallow bays east and west, all roofs gabled, square fixed-pane+transom bay window, paired sash above, attic casements, round-arched porch window + ocular window, 1/1 sash elsewhere. Photos p.1 viewed. Contributing second building not modelled.

## Match decision

REASSIGNED: tied top 600a824a (32 m2, 4.8 m) rejected as outbuilding/garage far too small for 2.5-story largest-house; chosen aed2e15d (128 m2, 4.8 m, score 35.2) house-sized footprint west; identity held (tie/reassignment).
Anchor = footprint ring vertex-mean (-112.01332926153847, 41.50790470769231),
never the NRHP point [-112.01329517599999, 41.50780504200003]. Footprint 128.2 m2,
dist 4.8 m, score 35.2, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-10: chosen GERS
used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 7.2 m, total 10.4 m. Eave 7.2/ridge 10.4 m from photo proportion (2.5 stories); Overture height 3.89 m ML rejected.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix

Built explicit two-story north porch/balcony: enlarged turned columns on both levels, balcony deck+rail, porch roof slab, decorative frieze band with brackets; projecting gabled bay pushed north with square bay window and paired sash; ocular and round-arched porch windows enlarged. Reassigned-footprint identity remains held, not re-verified.
Panelized large wall/roof planes (identical geometry, subdivided) so openings, bays and silhouette features read in renders and are not swallowed by single-triangle sorting. FOOTPRINTS/anchor unchanged; `candidate.gltf` rebuilt and copied to `rounds/stage-5.gltf`.

## Judge reviews

# Judge review — 00001588

Independent judge (did not sculpt this model; UT-10 Box Elder tranche).
Candidate rendered with `pipeline/render_gltf_png.py` from `candidate.gltf`
(single isometric view; wall texture not shown by renderer, materials judged
from sculpt texture/colour + render) and compared against nomination
Photos p.1 + Section 7 text in cache-ut10 and the building README evidence/
match decision. Regression/detail pass: window regularity, bay rhythm and
silhouette details (spires/towers/signs/porches/chimneys/dormers) checked
against NPS text/photos; complexity without evidence counted as defect.

Final scores: massing/roof 2.5, openings/bays 2.5, features 2.0, materials/color 3.0, footprint fit 2.5 (mean 2.50)

Verdict: **HELD-QUALITY (shipped, noted)** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; ship everything with quality noted either way)

footprintProblem: unsure-match

Largest discrepancy: Defining two-story front porch with balcony, turned columns and decorative frieze is not readable in render; model reads as plain brick gabled box, narrow north facade identity lost.

Fixes (next round, stage 5+): Build explicit two-story porch/balcony on primary facade with columns/frieze/brackets; projecting gabled bay, square bay window + paired sash, ocular/arched windows; confirm reassigned footprint identity.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Candidate (= rounds/stage-5.gltf, hash-verified) rendered SE via pipeline/render_gltf_png.py projection and inspected from four azimuths so west/north primary facades hidden in default SE view were scored on geometry, compared vs cache-ut10 nomination Photos p.1/Section 7 and README evidence. Regression check included window/bay regularity and silhouette over-complication.

Re-judge scores: 3/3/3.5/3/2.5 = 3.00
Verdict: HELD
Largest discrepancy: Two-story north porch/balcony now reads (rot2/rot3, hidden in default SE) but roof mass dominates and reassigned-footprint identity remains unproven.
footprintProblem: unsure-match

Justification: Porch columns/rail/frieze and gabled bay fix landed; no regression. Identity-held per reassignment/tie.
