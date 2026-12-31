---
nrhp_ref: '72000490'
name: Stockgrowers State Bank
state: kansas
county: clark
city: Ashland
address: 8th and Main Sts.
gers_id: 544550cc-2d43-4c1c-b73c-508a7c3c10b0
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -99.77013418
lat: 37.18875735
eave_height_m: 8.2
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000490.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000490.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000490
sculpt: sculpt.py
anchor:
  lon: -99.77013418
  lat: 37.18875735
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000075d256804af158c0f6c3190d2a9842405c8dec4a4bf158c0794611082a98424021d15f434bf158c0f8cf89f326984240c96658d647f158c0ecc5ab07279842409ae2bbde47f158c0a37d079a2a984240d4f198814af158c09745178a2a98424075d256804af158c0f6c3190d2a984240
  bbox:
  - -99.7702205
  - 37.1886887
  - -99.7700096
  - 37.1888001
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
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

# 72000490 — Stockgrowers State Bank

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix).
Status held: stage-5 fix applied per JUDGE.md; awaiting independent re-judge. Judge scores in JUDGE.md.

## Evidence

1887 two-story Romanesque reddish-orange brick bank, approx 70x30ft, NW corner 8th/Main, angled SE corner main entrance, second east entrance, ornate metal cornice over south/east parapets, flat tarred roof behind, semicircular south pediment (A.J. Kinnear 1887), corner pediment (First National Bank 1887), arched windows singly/pairs/threes with flat brick/stone arches, keystones, pilasters with stone capitals, rose marble facing to first-floor sills. 1971 south/east photos viewed.

## Match decision

Chosen GERS `544550cc-2d43-4c1c-b73c-508a7c3c10b0` v4, score 24.6, dist 15.4 m,
area 217.4 m², sources Microsoft ML Buildings.
ASSUMPTIVE identity_held: nearest candidate score 24.6, dist 15.4m, area 217.4m2, NW of 8th/Main point matching corner/address; 18.7x12.3m ML outline vs 70x30ft (21.3x9.1m) nomination - long south facade converges, depth over-wide/merged north. East/north candidates across streets rejected.
Anchor = footprint ring vertex-mean (-99.77013418, 37.18875735), never the NRHP point
(-99.76985133899996, 37.18863335800006).

## Model / stages / palette / heights

1. Massing: footprint-rooted block/polygon on footprint axes (u east, v north; model polygon u -7.5..10.9, v -7.4..4.6 with angled SE corner, inside ML footprint; anchor footprint vertex-mean.), roof/parapet massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos as documented above.
3. Refinement: cornices/parapets/pilasters, chimneys, porch/awning/marquee/sign panels as documented; lettering not modelled.

Palette wall [0.58, 0.32, 0.22, 1] / roof [0.25, 0.24, 0.23, 1] / accent [0.15, 0.16, 0.18, 1], texture brick.
Heights eave 8.2 m / total 10.4 m. Eave 8.2m/parapet 9.0m/pediments to 10.4m from two-story photo proportion; no Overture height used.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow the documented
rhythm. Mapillary not used — nomination text/photos (or KSHS nomination where NPS not digitized) were sufficient.
5. Stage-5 fix per JUDGE.md: documented approx. 70x30 ft (21.3x9.1 m) plan anchored at SE street corner (south/east faces retained, angled corner) instead of merged 18.4x12.0 m ML depth — west end extends beyond short ML outline, flagged; second-floor south/east windows now rectangular grouped single/pair/triple with flat lintels, sole upper arch above corner entrance; clean semicircular south pediment (half-disc fan, no disc window), reduced corner pediment, dark-metal cornice, reddish rose-marble base, pilaster capitals, plain N/W windows (inference). Verified no-arg run + render; regression: no undocumented ornament added.

## Judge reviews

# Independent judge — 72000490 Stockgrowers State Bank

Scores: 3/3/3/3/2 = 2.8
Verdict: HELD
Largest discrepancy: Plan proportions are footprint-merged rather than the documented approx. 70x30 ft (21.3x9.1 m) rectangle: the model is about 18.4x12.0 m, too short east-west and roughly one-third too deep north-south, so the long south facade and short east facade in the 1970/1971 photos read squat and over-deep.
footprintProblem: merged

Evidence compared: nomination Section 7 text and south/east photographs (cache-ks2-9), README match decision, sculpt.py, and a fresh render of candidate.gltf. Order of scores: massing/roof, openings/bays, features, materials/color, footprint fit.

- Massing/roof (3): Two-story block, angled southeast corner entrance, flat roof behind south/east parapets and raised pediments are present. The over-deep merged plan and crude pediment masses weaken the silhouette; the south semicircular pediment is a rectangular block plus disc rather than a clean semicircular pediment, and the corner pediment is an oversized prism.
- Openings/bays (3): South, east and corner openings and the second east entrance are present with a regular rhythm. However, five uniform tall arched second-floor south windows contradict the text/photos: second-floor windows are rectangular (one arched window only, above the corner entrance) with flat brick/stone arches, appearing singly, in pairs and in threes. No north/west openings are modelled.
- Features (3): Cornice band, parapets, south pilasters, marble-height base band, steps and both pediments are attempted. Carved stone capitals, keystones, black-brick arch work, ornate metal cornice profile and pediment lettering/signage are absent or too simplified; the disc on the south pediment reads as an unexplained round window.
- Materials/color (3): Reddish-orange brick wall and dark flat roof in the specification are directionally right, but trim/marble reads pale grey rather than rose marble and dark ornate metal, and there is no black/red arch contrast.
- Footprint fit (2): Assumptive identity_held match (score 24.6, 15.4 m) at the correct northwest corner of 8th/Main, but the ML footprint/model depth is merged/over-wide against the documented 70x30 ft plan. Identity is plausible by corner convergence; geometry fit is not good enough to pass.

Regression/detail check: Window regularity is itself the defect here — uniform arched openings replace the documented grouped rectangular rhythm. Silhouette details checked: south semicircular pediment, corner pediment, cornice/parapet, corner entrance and marble base; no statue/spire, dormer or chimney is documented or modelled, correctly. No complexity without evidence beyond the pediment disc/block simplification.

## Independent re-judge — stage-5

Final scores: 4/3/3/3/2 = 3.0
Verdict: HELD
Largest discrepancy: Pediment silhouette/placement is wrong against the 1971 south/east photo: the semicircular south pediment sits at the centre of the south parapet as a pale-rimmed half-disc fan, whereas the photo shows it near the west end of the south facade, and the tall inscribed corner pediment is a flat prism slab; window grouping is also misallocated (model south single/pair/triple/pair/single and east pair, photo south pair/pair/triple and east triple).
footprintProblem: merged

Evidence compared: nomination Section 7 text, 1971 south/east photograph (cache-ks2-9), README assumptive-match decision, sculpt.py stage-5 fix, fresh renders of stage-5 (= candidate.gltf, md5 match) and stage-3. Order: massing/roof, openings/bays, features, materials/color, footprint fit. Wall colour judged from sculpt palette (reddish-orange brick [0.58,0.32,0.22]); the flat renderer shows textured walls beige.

- Massing/roof (4): Stage-5 fix works on plan — documented approx. 70x30 ft (21.3x9.1 m) rectangle anchored at the SE street corner with angled corner entrance, flat roof behind south/east parapets; long south and short east facades now read correctly instead of the stage-3 merged 18.4x12.0 m block.
- Openings/bays (3): Second-floor windows are now rectangular grouped with flat lintels and the sole upper arch is above the corner entrance, per text; first-floor arched south windows, east second entrance and plain inferred north/west windows present. But group counts/facade allocation do not match the photo (see largest discrepancy), and first-floor arches lack the prominent contrasting arch bands.
- Features (3): Dark-metal cornice, parapets, pilasters with stone capitals, steps and both pediments attempted; disc-window read removed. South pediment misplaced/oversimplified, corner pediment slab-like, carved capitals/keystones, black-brick arch work, ornate cornice profile and pediment lettering/signage absent.
- Materials/color (3): Reddish-orange brick and dark cornice/roof directionally right, but rose-marble base is the same wall material as the brick (indistinct), trim reads pale, and there is no black/red/white arch contrast.
- Footprint fit (2): Assumptive identity_held match (score 24.6, 15.4 m) at the correct NW corner of 8th/Main, but the ML footprint is merged/over-deep north and short east-west; the documented plan extends about 2.7 m west beyond the ML outline (model x -10.4..10.9 vs footprint x -7.7..11.1 local), so geometry fit remains below pass.

Regression/detail check vs stage-3: Improvement, no complexity regression — documented plan proportions, rectangular grouped upper windows, clean half-disc pediment, reduced corner pediment, dark cornice, capitals, N/W windows flagged inference. Detail check: window regularity now evidence-based in form but not in grouping; silhouette pediments/cornice/parapet/corner entrance/marble base checked against photo; no statue/spire, dormer or chimney documented or modelled, correctly.
