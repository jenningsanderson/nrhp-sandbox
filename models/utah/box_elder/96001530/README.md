---
nrhp_ref: 96001530
name: Mountain States Telephone and Telegraph Building
state: utah
county: box_elder
city: Brigham City
address: 20 E. 100 South St.
gers_id: ceaceb28-bb67-47c3-b03b-bead7064eee3
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -112.01502445999999
lat: 41.507901219999994
eave_height_m: 4.9
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001530.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001530.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001530
anchor:
  lon: -112.01502445999999
  lat: 41.507901219999994
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000dba10678f7005cc09b96b3d2ffc04440ee15cc4ef5005cc053a236bbffc04440b875374ff5005cc07c49be6d01c14440d0b7054bf5005cc0915f3fc406c144408187b36cf7005cc00edd47c906c14440dba10678f7005cc09b96b3d2ffc04440
  bbox:
  - -112.0151043
  - 41.5078043
  - -112.0149715
  - 41.5080196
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

# 96001530 — Mountain States Telephone and Telegraph Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

1916 Mountain States Telephone & Telegraph Building: rectangular one-story commercial block 36x79 ft, modest north front: large front window with three transom lights, entrance door west end with sidelight/transoms, simply decorated cornice + parapet, six windows west elevation, rear south door/bricked windows, c.1943 rear + c.1962 east additions (within trace). Photo p.1 viewed (NW corner, awnings later).

## Match decision

REASSIGNED: top 56cf7afb (26 m2 shed, 22.1 m) and 242/156 m2 SW fragments rejected; chosen ceaceb28 (258 m2, 11.1x23.9 m bbox vs documented 36x79 ft = 11.0x24.1 m, 264 m2, 24.9 m, score 15.1) exact size/orientation convergence; <=25 m rule, identity held.
Anchor = footprint ring vertex-mean (-112.01502445999999, 41.507901219999994),
never the NRHP point [-112.01520930199996, 41.50760801000007]. Footprint 257.6 m2,
dist 24.9 m, score 15.1, sources ['OpenStreetMap'],
name None. Duplicate-GERS check within tranche UT-10: chosen GERS
used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.9 m, total 5.6 m. Parapet 4.9, total 5.6 m from photo (one-story commercial block); no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix

North-front composition per text: large front window with three transom lights, west-end door with sidelights; six west-elevation windows enlarged/regularised; decorated cornice with brackets and parapet; rear/east addition roofs distinguished at lower height. Reassigned identity remains held (24.9 m, score 15.1).
Panelized large wall/roof planes (identical geometry, subdivided) so openings, bays and silhouette features read in renders and are not swallowed by single-triangle sorting. FOOTPRINTS/anchor unchanged; `candidate.gltf` rebuilt and copied to `rounds/stage-5.gltf`.

## Judge reviews

# Judge review — 96001530

Independent judge (did not sculpt this model; UT-10 Box Elder tranche).
Candidate rendered with `pipeline/render_gltf_png.py` from `candidate.gltf`
(single isometric view; wall texture not shown by renderer, materials judged
from sculpt texture/colour + render) and compared against nomination
Photos p.1 + Section 7 text in cache-ut10 and the building README evidence/
match decision. Regression/detail pass: window regularity, bay rhythm and
silhouette details (spires/towers/signs/porches/chimneys/dormers) checked
against NPS text/photos; complexity without evidence counted as defect.

Final scores: massing/roof 3.5, openings/bays 2.5, features 2.5, materials/color 3.0, footprint fit 3.0 (mean 2.90)

Verdict: **HELD-QUALITY (shipped, noted)** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; ship everything with quality noted either way)

footprintProblem: unsure-match

Largest discrepancy: One-story block size matches documented 36x79 ft, but modest north front — large window with three transoms, west-end door/sidelight, decorated cornice/parapet, six west windows — is sparse/unreadable.

Fixes (next round, stage 5+): North-front composition per text; six-window west elevation; cornice/parapet detail; distinguish rear/east additions. Confirm reassigned identity (24.9 m, score 15.1).

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Candidate (= rounds/stage-5.gltf, hash-verified) rendered SE via pipeline/render_gltf_png.py projection and inspected from four azimuths so west/north primary facades hidden in default SE view were scored on geometry, compared vs cache-ut10 nomination Photos p.1/Section 7 and README evidence. Regression check included window/bay regularity and silhouette over-complication.

Re-judge scores: 3.5/3.5/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: North front/six west windows/cornice present but faint under roof slab; reassigned identity (24.9 m, score 15.1) unproven despite exact 36x79 ft size.
footprintProblem: unsure-match

Justification: Addition roofs distinguished; no regression. Identity-held.
