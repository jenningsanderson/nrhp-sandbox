---
nrhp_ref: '89001416'
name: Casino Theatre
state: utah
county: sanpete
city: Gunnison
address: 78 S. Main St.
gers_id: b3dfbed3-71e9-4fff-a310-81dcf9020ade
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
identity_held: false
lon: -111.81871605
lat: 39.1539614
eave_height_m: 9.6
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89001416.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89001416.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89001416
anchor:
  lon: -111.81871605
  lat: 39.1539614
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000074232c2a62f45bc0e0c1aad5b2934340c2058f2562f45bc0f695ac2fb79343403d320c0e65f45bc03757282db7934340006773e668f45bc07918a42ab7934340a14731e568f45bc033c005d9b2934340ad2699e667f45bc04b02d4d4b293434074232c2a62f45bc0e0c1aad5b2934340
  bbox:
  - -111.8189026
  - 39.153895
  - -111.8184904
  - 39.1540279
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: a0d4f1c0-56bb-40b9-8ea9-6af3077bbf12
  judge_agent: 57640367-1a27-45c3-b457-a78304eb654b
  fix_agent: 4fb31f8d-ec3a-4dc5-abbf-b0b467d98d35
  rejudge_agent: 4ea64581-077e-463a-9c0a-119eb3b78335
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 89001416 — Casino Theatre

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

1912 Casino Theatre, Beaux Arts 2-part commercial block, narrow west end to Main, parapet roof sloping rear, plain brick sides/rear, symmetrical stucco facade: fluted columns, arched pediments, heavy modillion/dentil cornice, foliation/cherubs, large round arch over recessed central entrance, round-arch 2nd-story windows, flanking storefronts. Photo p.1 facade viewed.

## Match decision

Named Casino Star Theatre score 111.2 point-in 520 m2 margin 75; accepted.
Anchor = footprint ring vertex-mean (-111.81871605, 39.1539614),
never the NRHP point [-111.81852055599995, 39.153993193000076]. Footprint 520.3 m2,
dist 0.0 m, score 111.2, sources ['OpenStreetMap'],
name Casino Star Theatre. Duplicate-GERS check within tranche UT-18 and
against tranche-ut14.json (Sanpete first half): chosen GERS used by this
model only (asserted in tranche generation).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture + baseColorFactor, dark-glass accent,
   trim bands, brackets/columns/chimneys as documented; lettering not modelled.

Heights: eave 9.6 m, total 11.2 m scaled from Section 7/photos
vs footprint; Overture height None m.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos
sufficient or labelled inference where PDFs not digitized).

## Stage 5 (judge fix round)

Beaux-Arts west facade sculpted: fluted columns enlarged with capitals, large round arch retained, arched pediments over upper windows, modillion/dentil cornice brackets, recessed entrance canopy + storefronts with mullion rhythm, cherub/foliation discs; planar openings.

Regression pass: planar regular openings checked against stage-3 bay rhythm (no irregular/overlapping windows added); silhouette features above checked against JUDGE.md/NPS evidence in cache-ut18. FOOTPRINTS/GERS unchanged. `rounds/stage-5.gltf` = candidate built by clean no-args `sculpt.py`.

Stage 5 completion: rebuilt and rendered (west facade view); cherub/foliation discs made outward-facing on the parapet, buried storefront overlay replaced with mullions proud of the glazing. Large round arch, fluted columns, arched pediments and modillion cornice read on the facade; regular planar openings, no bowtie quads. `rounds/stage-5.gltf` byte-identical to candidate from clean no-args `sculpt.py`; FOOTPRINTS unchanged.

## Judge reviews

# JUDGE — 89001416 (UT-18 Sanpete, independent judge)

Independent judge (did not sculpt this model). Evidence: cache-ut18 Text/Photos PDFs (cache-first, no NPS fetch), README Section 7 summary, candidate.gltf rendered via pipeline/render_gltf_png.py plus extra azimuths 90/180/270 and palette check (wall/roof/trim/accent baseColorFactors). Compared render vs photo p.1 and Section 7.

Final scores: 3/2/2/3/4 = 2.80
Verdict: HELD
Largest discrepancy: Beaux-Arts stucco facade—fluted columns, arched pediments, modillion cornice, large round arch, storefronts—reduced to plain tan box
footprintProblem: none
Fix instructions: Sculpt west facade arch/columns/cornice/cherub ornament, round-arch upper windows, recessed entrance+storefronts

Category order: massing/openings/features/materials/footprint-fit. Pass bar mean >=3.5, no category <3, footprint >=3.

Regression/detail check: stage-3 candidate vs stage-1/2 rounds — added openings/features, but many accent windows render as bowtie/X twisted quads rather than regular rectangles (complexity without evidence = defect per SKILL); silhouette details (towers/porticoes/dormers/chimneys as noted above) checked against NPS text/photo, not assumed. No sculpt/README/index edits by judge.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5); rendered stage-5 at azimuths 35/215 plus stage-3 azimuth 35 for regression, compared cache-ut18 Photos p.1 and Section 7 evidence; palette checked from glTF materials. Painter bowtie/slab artifacts in stage-3 renders distinguished from stage-5 geometry.

Re-judge scores: 3/3/2/3/4 = 3.00
Verdict: HELD
Largest discrepancy: Beaux-Arts facade columns, arched pediments, modillion cornice, cherubs and storefronts reduced to small arched end; brick sides not differentiated
footprintProblem: none
Regression check: Facade arch/openings added vs stage-3 plain box, regular openings; feature fix incomplete
Justification: Theatre volume/parapet/footprint fit, facade identity detail holds it. Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3.
