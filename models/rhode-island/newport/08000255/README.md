---
nrhp_ref: 08000255
name: Stone House Inn
state: rhode-island
county: Newport
city: Little Compton
address: 122 Sakonnet Rd.
gers_id: 0f5aab99-2a05-4132-a5f1-8fc890e96e53
overture_version: 2
status: held
lon: -71.1858203
lat: 41.4662999
eave_height_m: 9.6
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000255.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000255.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000255
  note: NPS Photos PDF not digitized; exterior from Section 7 text
sculpt: sculpt.py
anchor:
  lon: -71.1858203
  lat: 41.4662999
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000002786e464e2cb51c0c79e3d97a9bb4440f701486de2cb51c052f355f2b1bb44404a42226de3cb51c052f355f2b1bb444032005471e3cb51c0e60819c8b3bb44407978cf81e5cb51c0e60819c8b3bb444091ba9d7de5cb51c0e8a4f78dafbb4440546ea296e6cb51c0e8a4f78dafbb444084f23e8ee6cb51c0f722da8ea9bb44402786e464e2cb51c0c79e3d97a9bb4440
  bbox:
  - -71.185949
  - 41.466112
  - -71.185693
  - 41.466424
publishable: false
held_reason: provisional reassignment at published coordinates (NRHP point ~930m off),
  merged 626m2 footprint; identity provisional
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: provisional reassignment at published coordinates (NRHP point ~930m
    off), merged 626m2 footprint; identity provisional
  sculptor_agent: 00071ee5-dfa5-41e7-835f-c47b7339687d
  judge_agent: 2f041b42-80c2-4648-b493-cacfbde77c4f
  fix_agent: 7d766dc9-3053-4688-92e0-c7bb7c0075ce
  rejudge_agent: 2406fe32-fb44-47f3-b3ce-097efca38933
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 08000255 — Stone House Inn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate). Stage-3 = candidate, verified
by standalone rerun (hash equality) 2026-12-31. Rendered facade-facing
(`render.png`) and compared with nomination photos/text. **Sculptor only —
awaiting independent judge; no score/verdict claimed.**

## Evidence (nomination Section 7 read; photos viewed where digitized)

1854 Italianate uncoursed-fieldstone L-plan, slate hip roofs; main block '60 x 30, three-story', south-facing seven-bay facade, off-center entrance third bay from west in one-story turned-column flat-roof porch; two-story rear ell, stuccoed one-story additions at re-entrant angle/north; three brick chimneys, paired gabled dormers south/north main slopes, octagonal balustrade at ridge crest (cupola lost 1938), granite lintels, six-over-one sash.

## Match decision

ZERO candidates at NRHP point (-71.1975,41.4660, ~930 m west of building). Rematch in pool at published coordinates 41.46611,-71.18639 / place 41.466259,-71.185908: reassigned provisional to 0f5aab99 v2 area626m2, the only large L-shaped footprint containing the place point; documented main+ell+additions inset/centred in merged footprint.
Chosen GERS 0f5aab99-2a05-4132-a5f1-8fc890e96e53 (Overture version 2, 2026-12-16.0).
Anchor = footprint ring vertex-mean (-71.18582025, 41.46629988), never the NRHP point.

## Model / stages / heights

1. Massing from Overture footprint plan/orientation and documented form
   (documented size inset/centred where footprint is merged/oversize).
2. Openings/features from Section 7 + photos (see evidence); opening planes
   proud of panelized walls, subdivided glazing.
3. Materials/refinement: explicit documented `baseColorFactor` on every
   material (wall/roof/accent/trim) in `sculpt.py`; eave 9.6 m,
   total 13.2 m from documented stories/form.
Gaps/inference: unseen elevations follow documented rhythm; fine ornament
is bands/blocks; lettering is a plain band/tablet, not modelled text.
Held, publishable false, awaiting independent judge.

## Stage 5 (judge fix round, 2026-12-31)

Open octagonal Chippendale ridge balustrade (X-cross rails, corner posts; no cupola, lost 1938) replaces solid puck; documented porch rebuilt (4 turned columns with collars, spindle balustrade at porch level front+sides, east/west side steps); brick chimneys (accent=brick, glazing=slate), granite quoins/lintels, stucco-trim additions contrasted from fieldstone; ell west/north, north/re-entrant additions and exposed main north wall fenestrated, secondary east/west doors, ell dormers added. GERS/footprint/anchor unchanged (provisional identity as judge accepted).
Candidate = `rounds/stage-5.gltf`, verified standalone rerun hash equality; rendered and compared with nomination photos/text. Held pending independent re-judge; no score claimed.

## Stage 7 (stage-5 re-judge fix round, 2026-12-31)

North main wall truly fenestrated (proud framed glazing boxes with granite lintels, 2nd/3rd floors west, 3rd above ell east; win() poly outward flips vs footprint centroid and had buried these), ell-west and re-entrant north openings likewise proud boxes; porch roof thinned/raised (3.92-4.06, slim front fascia), turned columns moved to porch front edge with collars, denser spindle balustrade — columns/balustrade read from south, not hidden under flat slab. Slate darkened for glazing contrast.
GERS/footprint/anchor unchanged. Candidate = `rounds/stage-7.gltf`, verified
standalone rerun (`python3 sculpt.py`, no args) byte-identical, sha256
`2aad5c7b1afe25e6753843970c8b1936f84eb62d4b8ea54910c3fa90baee599a`. Facade/4-azimuth render in `render.png`, compared with nomination
photos/text and stage-5 judge renders. Held pending independent re-judge;
no score claimed.

## Judge reviews

# Judge review — 08000255 Stone House Inn (Newport tranche N2, independent judge)

Final scores: 3.5/3.5/2.5/3/3 = 3.10
Verdict: HELD
Largest discrepancy: Ridge balustrade rendered as solid puck and entrance porch reduced to two posts with roof rail
footprintProblem: too-big

Pass bar: mean>=3.5, no category <3, footprint>=3. Categories M/O/F/Mat/FP = massing-roof/openings-bays/features/materials-colour/footprint-fit.

Method: candidate.gltf sha256 verified equal to rounds/stage-3.gltf. Read README match/evidence and nomination Section 7/photos in cache-newport-2 (RIHPHC substitutions where NPS pdfhost was placeholder). Own z-buffer renders at azimuths 0/90/180/270 in cache-newport-2/judge-renders/08000255-judge.png, compared with photos; 66000014/66000015 rendered first by judge (sculptor renders had timed out). Regression/detail check: window regularity, silhouette vs text/photos, invented features.

## Identity / match
PROVISIONAL ACCEPTED: NRHP point ~930 m west has zero candidates and is best read as a locator error. At published/place coordinates the chosen 626 m2 L-shaped footprint is the only large L-plan containing the place point; main block modelled 18x9 m matches documented 60x30 ft, with two-storey rear ell and one-storey north/re-entrant additions in documented positions. Name/address/plan/size converge; neighbour risk low, though anchor remains unverified because footprint is merged.

## Justification
South 7-bay/3-storey facade, hip roofs, paired dormers and regular 6-over-1 rhythm read correctly. Rear/north elevations and stucco additions are largely blank panelized walls; ell dormers and secondary porches missing. Chimneys are trim-beige not brick, stone is flat brown-grey with no quoining/granite lintel contrast. Documented size is inset in merged footprint but additions fill it coarsely.

## Stage-5 fix list
- Replace solid ridge puck with open octagonal Chippendale balustrade; no cupola (lost 1938).
- Rebuild entrance porch: turned columns, spindle balustrade at porch level (not on roof), side steps.
- Brick chimneys, granite lintels/quoins, stucco contrast on additions; add windows/doors to ell, north and re-entrant elevations and ell dormers.

## Stage-5 re-judge — 08000255 Stone House Inn (Newport tranche N2, independent re-judge, 2026-12-31)

Final scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: North main-block wall still largely blank and flat porch roof slab obscures entrance columns/balustrade from facade
footprintProblem: too-big

Pass bar: mean>=3.5, no category <3, footprint>=3. Categories M/O/F/Mat/FP = massing-roof/openings-bays/features/materials-colour/footprint-fit.
Method: candidate.gltf sha256 881348812cef3204... verified equal to rounds/stage-5.gltf; stage-1/2/3/5 present, README stage-5 notes present. Read JUDGE history/fix list, README evidence/match, nomination Section 7/photos in cache-newport-2. Own z-buffer renders az0/90/180/270, stage 3 (top) vs stage 5 (bottom), in cache-newport-2/judge-renders/08000255-stage5-rejudge.png; regression/detail check vs stage 3 (window regularity, silhouette, invented features). Re-judge only; no sculpt/README edits.

Fix completeness: solid ridge puck replaced by open X-cross Chippendale balustrade (no cupola), brick chimneys, granite quoins/lintels, stucco-contrast additions, ell dormers and ell/north/re-entrant fenestration all present in render; porch columns/spindle balustrade/side steps read from az90/270 but are largely hidden behind the wide flat porch roof at az0, contrary to a fully legible entrance porch. Regression vs stage 3: none in window rhythm (7-bay/6-over-1 regularity retained, glazing contrast slightly lower but readable); materials improved (accent now brick, not beige/black). Footprint unchanged merged/too-big, documented main block inset, so FP stays 3. Next: fenestrate exposed north main wall, thin/raise porch roof so turned columns and balustrade read from south.

## Independent re-judge — stage-7 — 08000255 Stone House Inn (Newport tranche N2, independent re-judge, 2026-12-31)

Re-judge scores: 3.5/4/3.5/3.5/3 = 3.50
Verdict: PASS
Largest discrepancy: Porch columns/balustrade still small under flat porch roof from south, though door/columns now read
footprintProblem: too-big

Pass bar: mean>=3.5, no category <3, footprint>=3. Categories M/O/F/Mat/FP = massing-roof/openings-bays/features/materials-colour/footprint-fit.
Method: candidate.gltf sha256 2aad5c7b1afe25e6... verified equal to rounds/stage-7.gltf and to README stage-7 sha256; stage-1/2/3/5/7 present, README stage-7 notes present. Read JUDGE history/stage-5 fix list, README evidence/match, nomination Section 7/photos in cache-newport-2. Own z-buffer renders az0/90/180/270, stage 5 (top) vs stage 7 (bottom), in cache-newport-2/judge-renders/08000255-stage7-rejudge.png; regression/detail check vs stage 5 (window regularity, silhouette, invented features). Re-judge only; no sculpt/README edits.

North main wall now truly fenestrated at az180 (proud framed glazing, granite lintels, 2nd/3rd floors; ell-west/re-entrant openings proud), fixing stage-5 blank north wall; porch roof thinned/raised, columns at front edge with collars and denser spindle balustrade read az0/90/270, slate darkened for glazing contrast. Regression vs stage 5: none; 7-bay regularity, Chippendale ridge balustrade, brick chimneys, stucco additions retained. Merged footprint, documented block inset, FP 3 with footprintProblem too-big allowed.
