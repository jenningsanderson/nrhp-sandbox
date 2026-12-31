---
nrhp_ref: '74000045'
name: Union Church
state: rhode-island
county: Newport
city: Portsmouth
address: Union St. and E. Main Rd.
gers_id: c1a10982-f1e3-4d94-ac58-65a0e5390f2d
overture_version: 2
status: finished
lon: -71.2557035
lat: 41.5587867
eave_height_m: 8.6
total_height_m: 11.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74000045.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74000045.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74000045
sculpt: sculpt.py
anchor:
  lon: -71.2557035
  lat: 41.5587867
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000800000001af850f5bd051c023049abe8dc74440d68228a95dd051c0fe83a33f8fc7444034f21e0c61d051c09a8ddf2582c74440dc14ea445dd051c03ca583f57fc74440605562435cd051c057f43dd983c74440acbe5f715dd051c0459db98784c74440d62604615dd051c0757d7ac784c7444001af850f5bd051c023049abe8dc74440
  bbox:
  - -71.2559233
  - 41.5585925
  - -71.2555579
  - 41.5590591
publishable: true
held_reason: null
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: 8b075a58-4dd3-432c-b672-f881934a7d01
  judge_agent: e4972ab2-78fd-4f94-b085-f3a31f26e375
  fix_agent: 5b4c3f3c-ae3e-4cf8-b4d9-3a3fbb14dbab
  rejudge_agent: 2cd07ea6-939f-4e85-aa03-bfd0a5c31392
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 74000045 — Union Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement; no stage-4, judge gate), `stage-5.gltf`
(judge-fix round). Stage-5 = candidate (sha256[:16] 0a46f3f28900919d), verified
standalone 2026-12-31 (no-argument run, exit 0; candidate byte-identical to
`rounds/stage-5.gltf`). Facade renders (S/E/N/W + iso) compared with
nomination photos/text. **Sculptor fix round only — awaiting independent
re-judge; no score claimed.**

## Stage-5 fix round

- Signature eyebrow frames rebuilt as flat triangular mouldings in the wall plane (trim outer, wall inner) on east front and north/south sides only; nothing on the blind west wall; oculus added between door head and eyebrow apex; east front corrected to photo 1 (two tall upper windows, narrow flanking lower windows, plain double door); side basement row reduced to one small lower window toward the west end per photo; both brick chimneys moved to the west end flanking the platform.
- Systemic: explicit baseColorFactor palette (wall/roof+glazing/accent/trim
  slots documented in `sculpt.py`), panelized walls, proud thin-framed
  glazing with bars at documented scale, valid texture label. GERS,
  footprint and anchor unchanged.

## Evidence (nomination Section 7 read; photos viewed)

- 1866 simple rectangular steeple-less clapboarded church, three storeys, gable end to East Main Road; east front central flat-headed plain double door flanked by narrow first-(basement)-storey windows and paired 9/9 windows at second/third levels; unique moulded triangular 'eyebrow' frame above every east window and door, oculus between door head and eyebrow; three tall windows each north/south side with eyebrow treatment; west wall blind; two brick chimneys at west end flanking platform. Photo 1 front/side viewed and matched (caption says western, text east).

## Match decision

Chosen top candidate score 29.5 at 10.5 m, area 753 m2: merged footprint (church southern block plus long northern hall extension). Documented church inset modelled only at southern end (20x13 m in rotated frame); northern merged mass excluded, footprint_problem too-big. Portsmouth Historical Society candidate to south rejected as different building.
Chosen GERS c1a10982-f1e3-4d94-ac58-65a0e5390f2d (Overture version 2, score 29.5, distance 10.5 m, area 753.2 m2).
Anchor = footprint ring vertex-mean (-71.25570350, 41.55878670), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: explicit documented baseColorFactor palette, panelized
   walls (1.0 m), proud openings, coherent glazing grids in `sculpt.py`.
   Eave 8.6 m / ridge 11.8 m from documented three storeys; Overture height 4.7 m is merged-hall artefact, rejected.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; colours not documented in text are labelled inference in the
evidence/match notes. Held, publishable false, awaiting independent judge.

## Judge reviews

# Judge review — 74000045 Union Church

Independent critical judge (Newport tranche N7; did not sculpt). Read repo-root
SKILL.md fresh. Scored stage-3 candidate against README evidence, nomination
Section 7 and photos in cache-newport-7 (interior-only photos noted where applicable;
exterior from text) and own facade z-buffer renders `cache-newport-7/judge-74000045.png`
(az 0/90/180/270 + iso). Candidate sha256
ff314cbb5e009a57f04630db4f6681c21a3ee342b6caf899b636fa0b0390b549 = rounds/stage-3.gltf (verified). Pass bar: mean >= 3.5, no category
< 3, footprint fit >= 3. Categories: massing/roof, openings/bays, features,
materials/color, footprint fit.

Final scores: 4.0/3.0/2.5/4.0/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Signature eyebrow frames are protruding white pyramids/awnings (and leak onto blind west wall) instead of flat moulded triangular frames in the wall plane, and the oculus in the door eyebrow is missing
footprintProblem: too-big

## Identity assessment

Identity accepted: top candidate 10.5 m is merged 753 m2 church+hall; documented church inset at southern end only (20x13 m), northern hall excluded and inset not inflated to merged footprint. footprint_problem too-big correct; Portsmouth Historical Society building correctly rejected.

## Per-category justification

- Massing/roof: steeple-less rectangular three-storey gabled church, gable front, blind west wall and west chimneys match text/photo; one chimney drifts mid-roof.
- Openings/bays: east door flanked by narrow windows and three tall side windows present; east upper fenestration stacked as small-over-tall versus photo's two tall windows, side basement windows added uniformly.
- Features: eyebrow treatment attempted on every opening but wrong geometry (above); oculus missing; plain double door reads dark slab.
- Materials/color: explicit white clapboard [0.95,0.94,0.90], dark roof [0.30,0.31,0.34], white trim apt and photo-consistent.
- Footprint fit: southern inset respects merged footprint without filling northern hall; anchor unverified.

## Regression/detail check

No blank/shard geometry; window rhythm regular where placed (defects are scale/omission, not irregular overlapping complexity). Silhouette features checked against text/photos as noted; invented features flagged above.

## Stage-5 fix list

1. Flatten eyebrow frames into wall-plane triangular mouldings, remove west-wall leakage, add oculus between door head and eyebrow apex.
2. Correct east front to photo: two tall upper windows with eyebrows, narrow flanking windows, central plain double door.
3. Move both brick chimneys to west end flanking platform; check side-window basement level against text.

## Independent re-judge — stage-5

Independent critical re-judge (Newport N7 stage-5; did not sculpt or fix).
Read repo-root SKILL.md and README stage-5 fix round; candidate.gltf verified
byte-identical to rounds/stage-5.gltf (sha256 0a46f3f28900919defc9ac35f06aba054e4f6530480dd8e6e2efcdb09645606d). Own per-pixel z-buffer
facade renders (S/E/N/W + isoSE/isoNW, texture-sampled) in
cache-newport-7/rejudge-74000045.png (+ -crop, stage-3 iso for regression),
compared with nomination text/photos in cache-newport-7. Pass bar: mean >= 3.5,
no category < 3, footprint fit >= 3. Categories: massing/roof, openings/bays,
features, materials/color, footprint fit.

Re-judge scores: 4.0/4.0/3.5/3.5/3.5 = 3.70
Verdict: PASS
Largest discrepancy: Eyebrow mouldings are small and thin at facade scale and the white clapboard renders grey-beige under texture/shading, though the flat triangular form and oculus are now correct
footprintProblem: too-big

- Massing/roof: steeple-less three-storey gabled church, gable front east, blind west wall, both brick chimneys at the west end flanking the platform.
- Openings/bays: east front matches photo 1 — two tall upper windows, narrow flanking lower windows, plain central double door; three tall windows each north/south side, one small lower side window toward the west end, nothing on the blind west wall.
- Features: signature eyebrows rebuilt as flat triangular mouldings in the wall plane on east/north/south only (no protruding pyramids, no west leakage); oculus present between door head and eyebrow apex.
- Materials/color: clapboard is a valid plain_texture kind and courses render; white wall [0.90,0.89,0.85], dark roof, brick chimneys apt, rendered value a touch grey.
- Footprint fit: documented church inset at southern end of merged church+hall footprint only, northern hall excluded, inset not inflated; too-big correctly retained.
- Regression/detail: vs stage-3, eyebrow geometry/oculus/front/chimneys all improve; openings regular, no invented features.
