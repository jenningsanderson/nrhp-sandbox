---
nrhp_ref: 09000216
name: United States Post Office Madill
state: oklahoma
county: marshall
city: Madill
address: 223 W. Lille Blvd.
gers_id: 441552c9-17f2-410c-9814-c54bc25440b6
overture_version: 4
status: held
held_reason: 'identity_held: size-convergence reassignment at 27.2m score 12.8; nearest
  1540/1792m2 candidates rejected as merged commercial mass vs square-plan post office
  ~358m2; awaiting judge'
lon: -96.77283325
lat: 34.09017624
eave_height_m: 4.9
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000216.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09000216.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09000216
sculpt: sculpt.py
anchor:
  lon: -96.77283325
  lat: 34.09017624
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000082d20616763158c020a1c101880b41403bb077da753158c066eb2aee890b4140ad57ec8a743158c0a822707f890b414036278aeb733158c0d54cadad8e0b41408747872c773158c087c3d2c08f0b414016bab7c7773158c05ac7a7b68a0b41403491e398763158c02ab9d4528a0b41406471a4d8763158c04f818241880b414082d20616763158c020a1c101880b4140
  bbox:
  - -96.7729358
  - 34.0900881
  - -96.7727002
  - 34.0903245
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'identity_held: size-convergence reassignment at 27.2m score 12.8;
    nearest 1540/1792m2 candidates rejected as merged commercial mass vs square-plan
    post office ~358m2; awaiting judge'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 09000216 — United States Post Office Madill

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: identity_held: size-convergence reassignment at 27.2m score 12.8; nearest 1540/1792m2 candidates rejected as merged commercial mass vs square-plan post office ~358m2; awaiting judge. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1938-40 US Post Office Madill: 1.5-story Colonial Revival + basement, buff brick, hipped roof front/lobby giving way to flat rear, copper-plated louvered chimney at each ridge end (green oxidation), square plan + rear loading dock, semi-elliptical arched windows, dentiled cornice brickwork, symmetrical north front: two large windows flanking central glazed double doors with sidelights/transom, tapered stair (3 wide + platform + 5 steps). Photos 1-2 viewed: front/side, later canopy addition at side entrance not modelled as historic.

## Match decision

Chosen GERS `441552c9-17f2-410c-9814-c54bc25440b6` v4, score 12.8, dist 27.2 m,
area 358.3 m², sources Microsoft ML Buildings. nearest candidates 1540m2 (18.3m) and 1792m2 (25.7m) contradict square plan; 358.3m2 candidate at 27.2m SE chosen by size convergence, identity_held (no name evidence).
Anchor = footprint ring vertex-mean (-96.77283325, 34.09017624), never the NRHP point
(-96.77301371199997, 34.09055151000007).

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-9.5,9.5] v[-12.3,12.3] m, u at -12°,
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs as documented;
   lettering not modelled.

Heights eave 4.9 m / total 7.6 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient or placeholder
noted in evidence.

## Judge reviews

# Judge review — marshall/09000216 (independent judge, ok2-0/1 tranche)

Scores: 4/4/4/4/3 = 3.80
Verdict: PASS
Largest discrepancy: identity rests on size-convergence reassignment at 27.2 m with no name evidence; sidelights/transom and dentil detail simplified
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).
Evidence: nomination Section 7 summary + NPS photos/sheets in cache-ok2-0/cache-ok2-1 (placeholder/text-only where README notes it), candidate.gltf render via pipeline/render_gltf_png.py, and sculpt.py feature/palette specification (render ignores wall texture, so materials judged from WALL/TEXTURE values).

Buff-brick Colonial Revival post office with hipped front/flat rear roof, symmetrical north front (two large arched windows flanking glazed entrance), tapered stair/platform, rear dock and two green-oxidised copper ridge chimneys matches photos. Later canopy correctly omitted. Regression/detail: openings regular; chimney silhouette/colour correct, no invented signage.
