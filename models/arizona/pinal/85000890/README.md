---
nrhp_ref: '85000890'
name: Meehan/Gaar House
state: arizona
county: pinal
city: Casa Grande
address: 202 W. 1st St.
gers_id: 4a43111d-881c-4747-ab0b-fade0a18b66f
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.75477565
lat: 32.87705435
eave_height_m: 3.5
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000890.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000890.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000890
sculpt: sculpt.py
anchor:
  lon: -111.75477565
  lat: 32.87705435
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000cb619c6450f05bc0f1e489d6407040407e6e68ca4ef05bc02d4b2a093f704040cde671184cf05bc0952bbccb457040401adaa5b24df05bc058c51b9947704040cb619c6450f05bc0f1e489d640704040
  bbox:
  - -111.7549068
  - 32.8769237
  - -111.7546445
  - 32.877185
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000890 — Meehan/Gaar House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting re-judge after stage-5 fix round (judge scores in JUDGE.md).

## Evidence

Inventory form in Photos PDF (Text not digitized), photo looking northwest viewed: one-story square stuccoed-adobe dwelling, south/east orientation, veranda three sides (north infilled stucco addition), wood-shingle pyramidal roof joining shed veranda roof, hipped vent dormers symmetrically on south/east hips, lattice carport west with asphalt shed roof, Bungalow veranda large square concrete slab columns + low perimeter walls, French doors symmetrical east, front door off-center south, casements south/east, chimneys on north/east hips.

Text PDF digitization and photo viewing are stated in the evidence above;
cache-az4-2 holds the fetched PDFs, extracted text and rendered pages.
Mapillary not used — NPS inventory form/photos were sufficient for form,
or identity is flagged held where they were not decisive.

## Match decision

Point-in-footprint score 90.0, area 302.0m2, 27.6x11.0m diagonal rectangle, margin 56.0 over parallel neighbour; long footprint includes west carport + veranda, core modelled inset with veranda/carport masses inside outline.

Chosen GERS `4a43111d-881c-4747-ab0b-fade0a18b66f` v1, score 90.0,
dist 0.0 m, area 302.0 m², sources OpenStreetMap, USGS Lidar.
Anchor = footprint ring vertex-mean (-111.75477565, 32.87705435), never the NRHP point
(-111.75473328899994, 32.87703480700003).

## Model / stages / palette / heights

1. Massing: footprint-rooted masses on footprint axes (u at 56.0°),
   modelled segment(s) inside the outline where the footprint is merged/complex;
   roof form per evidence, cross-gables kept distinct where documented.
2. Openings/features: doors/windows placed on the modelled wall segments
   named in `sculpt.py` (never bbox), porches attached to their front wall
   with columns/deck/roof legible on the front elevation.
3. Refinement: parapets/bands/pilasters/canopies and only documented
   chimneys/dormers/towers/signage bands; lettering not modelled.

Palette: wall [0.93, 0.87, 0.74, 1] texture `stucco` (documented material,
not generic tan), roof [0.4, 0.3, 0.2, 1], accent [0.18, 0.22, 0.2, 1].
Heights eave 3.5 m / total 6.2 m from stories + photo
proportion. Gaps/inference: unseen elevations follow documented rhythm;
merged/complex/identity uncertainty is flagged in held_reason and match
decision above, not smoothed over.

## Stage 5 fix (az4-2)

Addressed JUDGE.md largest discrepancy: square core with single-apex pyramidal roof joining corner-clipped shed veranda, hipped vent dormers S+E, carport panelled. Walls/openings panelized
(1.5m) and large slabs/roofs segmented so openings on modelled walls read
without shard intersections; regression vs stage-3: no undocumented
features added, documented openings/features retained. Verified no-arg
`uv run python sculpt.py` writes candidate.gltf = rounds/stage-5.gltf.
Awaiting re-judge.

## Judge reviews

# Independent judge — 85000890 (az4-2 Pinal)

Judge did not sculpt this model. Evidence: nomination inventory form / Section 7 text and photo in cache-az4-2, render of candidate.gltf, README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/3/4/3/3 = 3.20
Verdict: HELD
Largest discrepancy: main roof reads as a long gable rather than the documented wood-shingle pyramidal roof joining a shed veranda roof
footprintProblem: complex

## Critique
Veranda on square columns with low walls, lattice-carport mass to the west, two chimneys and a hipped vent dormer give strong identity features. French-door/casement rhythm is mostly hidden behind the veranda, the second dormer and east/south symmetry are not clearly readable, and veranda/carport roof planes are segmented into shards. Footprint (302m2) includes carport+veranda, so the core is inset within a complex outline.

## Regression / detail check
Stage 3 = candidate. Feature additions (columns, dormer, chimneys) help; window regularity cannot be verified from the render and roof shard complexity is a regression risk.

## Re-judge — stage-5 fix (separate critical judge, not sculptor/fixer)

Evidence: nomination Section 7 / inventory form and Photos PDF from cache (cache-az4-0 for 02000xxx, cache-az4-2 for 8500xxxx), candidate.gltf (= rounds/stage-5.gltf, hash-checked) rendered with pipeline/render_gltf_png.py plus multi-angle check, compared with rounds/stage-3.gltf. Renderer is tan/texture-blind; materials scored from sculpt.py palette/README. Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3.5/3/3.5/3/3 = 3.20
Verdict: HELD
Largest discrepancy: lattice carport reads as a detached floating slab; veranda openings are hidden/mangled behind columns
footprintProblem: complex

### Critique
Square stuccoed-adobe core with single-apex wood-shingle pyramidal roof joining corner-clipped shed veranda, hipped vent dormers on south/east hips, two chimneys, Bungalow slab columns/low perimeter walls, French doors/casements. Footprint includes carport/veranda so core is inset in a complex outline. Carport slab separation is the main visual defect.

### Regression / detail check
Regression vs stage-3: pyramidal roof and second dormer are documented fixes, chimneys/columns retained; carport paneling created detached-slab reading. Detail check: dormers/chimneys legible, no invented signage.
