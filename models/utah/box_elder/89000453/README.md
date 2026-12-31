---
nrhp_ref: 89000453
name: Brigham City Mercantile and Manufacturing Association Mercantile Store
state: utah
county: box_elder
city: Brigham City
address: 5 N. Main St.
gers_id: 46ce3c8f-b281-45f6-a4b0-42c7ff9852cc
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -112.01606926666666
lat: 41.510690833333335
eave_height_m: 12.6
total_height_m: 13.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000453.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000453.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000453
anchor:
  lon: -112.01606926666666
  lat: 41.510690833333335
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000d84d846808015cc02b5fe16e5ac14440f156a71405015cc09ca4f9635ac144406fbda60705015cc06253420b64c1444055b4835b08015cc05c4e531564c144405bd07b6308015cc00bf20e4b5ec14440d84d846808015cc04902c3a85ac14440d84d846808015cc02b5fe16e5ac14440
  bbox:
  - -112.0161382
  - 41.510571
  - -112.015932
  - 41.5108668
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: c2127479-871a-4cf6-a779-3800a0c90367
  judge_agent: 07672e8b-f5a2-46de-a045-5858247f6095
  fix_agent: 812e4720-8b7a-4457-b182-685d12522b39
  rejudge_agent: fcdc8a47-9df9-4a0f-abb3-8f1c0b874abc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 89000453 — Brigham City Mercantile and Manufacturing Association Mercantile Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

1890-91 Co-op Mercantile Store: three-story Victorian Eclectic/Romanesque/Classical Revival commercial block 54x106 ft, corner Main (east) and Forest (south), red brick primary facades with granite embellishments, quarried stone west/north secondary walls, two-part block: plate-glass storefronts below, paired smaller windows between engaged brick columns above, double-arched granite heads third floor, hoodmoulds second, metal balustrade crowning flat roof. Photo p.1 viewed (SE corner). 1975 fire-escape/drive-through additions not modelled.

## Match decision

REASSIGNED: top 374332a5 (198 m2, 6.5 m) rejected as neighbouring small building south, far below documented 54x106 ft = 532 m2; chosen 46ce3c8f 'Wells Fargo' (551 m2, 17.3x32.8 m bbox = 57x108 ft, 22.2 m, score 17.8) exact size/orientation convergence at Main/Forest corner; <=25 m rule, identity held.
Anchor = footprint ring vertex-mean (-112.01606926666666, 41.510690833333335),
never the NRHP point [-112.01633687699996, 41.510750546000054]. Footprint 551.4 m2,
dist 22.2 m, score 17.8, sources ['OpenStreetMap'],
name Wells Fargo. Duplicate-GERS check within tranche UT-10: chosen GERS
used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 12.6 m, total 13.6 m. Parapet 12.6, balustrade 13.6 m from photo (three stories + basement); no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix

Granite double-arch heads (third floor) and hoodmoulds (second) added over paired windows east+south; engaged brick columns enlarged east and added south; plate-glass storefronts enlarged; crowning metal balustrade completed west/north; stone secondary-wall band west. Wells Fargo trace identity remains held (reassigned, score 17.8).
Panelized large wall/roof planes (identical geometry, subdivided) so openings, bays and silhouette features read in renders and are not swallowed by single-triangle sorting. FOOTPRINTS/anchor unchanged; `candidate.gltf` rebuilt and copied to `rounds/stage-5.gltf`.

## Judge reviews

# Judge review — 89000453

Independent judge (did not sculpt this model; UT-10 Box Elder tranche).
Candidate rendered with `pipeline/render_gltf_png.py` from `candidate.gltf`
(single isometric view; wall texture not shown by renderer, materials judged
from sculpt texture/colour + render) and compared against nomination
Photos p.1 + Section 7 text in cache-ut10 and the building README evidence/
match decision. Regression/detail pass: window regularity, bay rhythm and
silhouette details (spires/towers/signs/porches/chimneys/dormers) checked
against NPS text/photos; complexity without evidence counted as defect.

Final scores: massing/roof 3.5, openings/bays 3.0, features 2.5, materials/color 3.0, footprint fit 3.0 (mean 3.00)

Verdict: **HELD-QUALITY (shipped, noted)** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; ship everything with quality noted either way)

footprintProblem: unsure-match

Largest discrepancy: Three-story commercial block, storefronts and paired upper windows read and size matches documented 54x106 ft, but double-arched granite heads, hoodmoulds, engaged columns and metal balustrade are weak; identity held (reassigned, score 17.8).

Fixes (next round, stage 5+): Granite arches/hoodmoulds, engaged brick columns between paired windows, plate-glass storefronts, crowning balustrade; stone secondary walls. Confirm Wells Fargo trace identity.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Candidate (= rounds/stage-5.gltf, hash-verified) rendered SE via pipeline/render_gltf_png.py projection and inspected from four azimuths so west/north primary facades hidden in default SE view were scored on geometry, compared vs cache-ut10 nomination Photos p.1/Section 7 and README evidence. Regression check included window/bay regularity and silhouette over-complication.

Re-judge scores: 3.5/3.5/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Double-arched granite heads/hoodmoulds/engaged columns remain weak; reassigned Wells Fargo trace identity (score 17.8) unproven despite exact 54x106 ft size convergence.
footprintProblem: unsure-match

Justification: Storefronts, paired windows, crowning balustrade verified; no regression. Identity-held regardless of scores.
