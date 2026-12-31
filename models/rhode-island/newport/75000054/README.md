---
nrhp_ref: '75000054'
name: Joseph, Lyman C., House
state: rhode-island
county: Newport
city: Middletown
address: 438 Walcott Ave.
gers_id: 9acb055c-5a03-4ed8-b24a-737c253c9a3c
overture_version: 2
status: finished
lon: -71.2757118
lat: 41.4870365
eave_height_m: 4.5
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75000054.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75000054.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75000054
sculpt: sculpt.py
anchor:
  lon: -71.2757118
  lat: 41.4870365
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000013279c82a1d151c0e0bfd42a55be44401943948aa1d151c05cefed4c57be4440b288bc40a4d151c0aaba473657be4440dc076a42a4d151c04a3c45b357be4440be61eccea4d151c0627e13af57be4440707f89d3a4d151c0735996f958be4440c1adbb79aad151c050b1c5c958be444014950d6baad151c022252ce054be444013279c82a1d151c0e0bfd42a55be4440
  bbox:
  - -71.27603
  - 41.4869652
  - -71.2754828
  - 41.4870903
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 8b075a58-4dd3-432c-b672-f881934a7d01
  judge_agent: e4972ab2-78fd-4f94-b085-f3a31f26e375
  fix_agent: 43a08df3-5c91-478a-b140-f1c8a887f937
  rejudge_agent: b2e07539-14c3-4108-9be7-2385b3980fcd
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 75000054 — Joseph, Lyman C., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement; no stage-4, judge gate), `stage-5.gltf`
(judge-fix round), `stage-7.gltf` (stage-5 re-judge fix; no stage-6, re-judge
gate). Stage-7 = candidate (sha256
82cf02da8e000255265d60ba239d3cf6fb50919278388c16aad16c39fedacc4c), verified
standalone 2026-12-31 (no-argument run, exit 0; candidate byte-identical to
`rounds/stage-7.gltf`). Facade renders (S/E/N/W + isoSE/isoNW,
`cache-newport-7/stage7-75000054.png`) compared with nomination photos/text.
**Sculptor fix round only — awaiting independent re-judge; no score claimed.**

## Stage-7 fix round (stage-5 re-judge HELD 3.40)

- Main-house presence vs long stable: main house raised/enlarged within the
  footprint to documented proportions — first floor 4.5 m, true gambrel ridge
  11.6 m (steep lower slope containing the second floor, shallower upper
  slope, break kept) now overspreading the west porch as documented (larger
  second-storey mass covering the porch voids, slender columns on ashlar
  parapet below), five dormers per elevation in the lower slope, west-end
  gambrel windows added, chimneys raised to 12.8 m. Stable made subordinate:
  eave lowered 3.9 → 3.2 m, ridge 6.9 → 5.4 m; arched passage lowered to match.
  Footprint plan, GERS and anchor unchanged; lost round tower remains omitted.
- Random ashlar, not grey stripes: the three even coursing bands are removed.
  First floor, north entrance stonework, porch parapet, bay, passage and
  stable foot are now individual long narrow stones of varied length
  (0.85–2.25 m) and varied row height (0.44–0.71 m) with irregular joints,
  two stone tones (trim [0.76,0.71,0.62] with occasional darker wall-tone stones) proud
  of a dark mortar base.
- Valid shingle texture + relief: invalid TEXTURE `shingle` (flat, 1-colour
  embedded texture) replaced with valid plain_texture kind `clapboard`
  (horizontal courses = weathered-shingle coursing; embedded texture now
  multi-colour), plus proud shingle-coursing relief bands at ~0.55 m intervals
  following both gambrel slopes, the stable roof slopes and the south oriel.
- Systemic: explicit baseColorFactor palette (wall [0.48,0.40,0.32] weathered
  shingle / roof [0.34,0.30,0.26] + glazing / accent [0.52,0.30,0.24] brick /
  trim ashlar stone), panelized walls, proud thin-framed glazing with bars.

## Stage-5 fix round

- True gambrel profile lofted (steep lower slope containing the second floor, shallower upper slope, profile break legible); random ashlar first floor/foundation/porch in light stone tone with coursing bands, differentiated from weathered-shingle gambrel (texture label corrected to shingle); main house raised and stable lowered to documented proportions so the house is not dwarfed by the stable, footprint plan unchanged; north arched entrance, three-sided bay, south oriel and west porch columns on stone parapet modelled with glazed panels; tall corbelled brick chimneys; lost round tower remains omitted.
- Systemic: explicit baseColorFactor palette (wall/roof+glazing/accent/trim
  slots documented in `sculpt.py`), panelized walls, proud thin-framed
  glazing with bars at documented scale, valid texture label. GERS,
  footprint and anchor unchanged.

## Evidence (nomination Section 7 read; photos viewed)

- 1882-83 Clarence Luce Shingle Style summer house: long rectangular 2.5-storey gambrel-and-gable structure E-W including attached former stable; random native ashlar foundations/porch surrounds/most first-floor walls, horizontal coursing; high weathered-shingle gambrel containing second floor and half-storey, many dormers; entrance/sitting porch cut under gambrel around west end, slender round columns on stone parapet; north stonework carried to second floor with arch sheltering modest main entrance; stable extending west, lower gabled roof, set back on north front, arched one-storey N-S passageway separating; former round tower gone (hurricane) - not modelled; two tall articulated brick chimneys corbelled at tops; three-sided bay east of entrance on north front, three-sided oriel south first floor; no applied ornamental trim.

## Match decision

Chosen named candidate score 36.1 at 19.8 m, area 497 m2, name 'Lyman C. Josephs House', margin over next (6.6); long E-W footprint matches documented main house plus attached former stable. Confident.
Chosen GERS 9acb055c-5a03-4ed8-b24a-737c253c9a3c (Overture version 2, score 36.1, distance 19.8 m, area 497.4 m2).
Anchor = footprint ring vertex-mean (-71.27571176, 41.48703653), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: explicit documented baseColorFactor palette, panelized
   walls (1.0 m), proud openings, coherent glazing grids in `sculpt.py`.
   Main gambrel ridge 11.6 m overspreading west porch / stable ridge 5.4 m subordinate, from documented 2.5-storey house vs lower stable; Overture height 4.6 m rejected as partial.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; colours not documented in text are labelled inference in the
evidence/match notes. Held, publishable false, awaiting independent judge.

## Judge reviews

# Judge review — 75000054 Joseph, Lyman C., House

Independent critical judge (Newport tranche N7; did not sculpt). Read repo-root
SKILL.md fresh. Scored stage-3 candidate against README evidence, nomination
Section 7 and photos in cache-newport-7 (interior-only photos noted where applicable;
exterior from text) and own facade z-buffer renders `cache-newport-7/judge-75000054.png`
(az 0/90/180/270 + iso). Candidate sha256
70fe013976b17e761b6aeb0d4ded464412ef86c86761cd37efd4e68a433312b4 = rounds/stage-3.gltf (verified). Pass bar: mean >= 3.5, no category
< 3, footprint fit >= 3. Categories: massing/roof, openings/bays, features,
materials/color, footprint fit.

Final scores: 3.0/3.0/3.0/2.5/4.0 = 3.10
Verdict: HELD
Largest discrepancy: High weathered-shingle gambrel reads as a steep gable and ashlar first floor/stable are one undifferentiated brown mass, so the Shingle Style house is dwarfed by its stable
footprintProblem: none

## Identity assessment

Named candidate 36.1 at 19.8 m, 497 m2, long E-W main+stable plan; identity accepted, footprint_problem none.

## Per-category justification

- Massing/roof: long E-W house+attached stable, lower stable gable, arched passage and dormers present; gambrel break weak, main block small relative to very long stable, porch cut under gambrel not legible. Lost round tower correctly omitted (hurricane loss documented) - not an invented-feature defect.
- Openings/bays: dormer rhythm and stable windows regular; north entrance arch/bay and south oriel read as dark blobs, west porch columns/parapet minimal.
- Features: two chimneys present but small/dark not tall articulated brick; stone porch surrounds, three-sided bay/oriel and slender round columns weak.
- Materials/color: explicit wall [0.52,0.44,0.36]/roof [0.45,0.39,0.33]/trim [0.62,0.56,0.48] but TEXTURE clapboard and single palette erase documented random ashlar vs weathered shingle contrast.
- Footprint fit: follows named long footprint, stable setback/passage respected, no inflation.

## Regression/detail check

No blank/shard geometry; window rhythm regular where placed (defects are scale/omission, not irregular overlapping complexity). Silhouette features checked against text/photos as noted; invented features flagged above.

## Stage-5 fix list

1. Sharpen gambrel profile (steep lower slope containing second floor, shallower upper), enlarge main-block presence vs stable if footprint allows.
2. Differentiate ashlar first floor/foundation/porch (stone value/texture) from weathered-shingle gambrel; fix texture label.
3. Model north arched entrance, three-sided bay, south oriel and west porch columns on stone parapet; tall corbelled brick chimneys. Keep lost tower omitted.

## Independent re-judge — stage-5

Independent critical re-judge (Newport N7 stage-5; did not sculpt or fix).
Read repo-root SKILL.md and README stage-5 fix round; candidate.gltf verified
byte-identical to rounds/stage-5.gltf (sha256 37e99f9859ec404b0517e82109d6204316117a85ba1b1b173cf4ba16054f9792). Own per-pixel z-buffer
facade renders (S/E/N/W + isoSE/isoNW, texture-sampled) in
cache-newport-7/rejudge-75000054.png (+ -crop, stage-3 iso for regression),
compared with nomination text/photos in cache-newport-7. Pass bar: mean >= 3.5,
no category < 3, footprint fit >= 3. Categories: massing/roof, openings/bays,
features, materials/color, footprint fit.

Re-judge scores: 3.5/3.5/3.0/3.0/4.0 = 3.40
Verdict: HELD
Largest discrepancy: Main house still reads small against the very long stable and the ashlar first floor renders as regular horizontal grey stripes, not random ashlar, over flat (invalid-texture) shingle walls
footprintProblem: none

- Massing/roof: true gambrel profile now lofted — steep lower slope containing the second floor, shallower upper slope, break legible in E/iso views; long E-W house+stable, arched passage, lost round tower correctly omitted; stable length still dominates the composition vs the nomination photo.
- Openings/bays: dormer rhythm regular, north arched entrance, three-sided bay, south oriel and west porch modelled with glazed panels; stable windows now very small and porch columns/parapet barely legible.
- Features: tall corbelled brick chimneys present; stone porch surrounds/bay/oriel suggested rather than articulated, no applied trim (correct).
- Materials/color: ashlar first floor/foundation/porch differentiated in light stone tone from weathered-brown gambrel, BUT coursing bands render as even stripes, not random ashlar; and TEXTURE 'shingle' is not a plain_texture kind (brick/clapboard/ashlar/stone only) — verified embedded texture has 1 unique colour, so shingle walls/roof render flat with no coursing. Colours plausible, surfaces not.
- Footprint fit: named long footprint incl. stable setback/passage followed, plan unchanged, no inflation.
- Regression/detail: vs stage-3 iso, gambrel break, ashlar contrast and oriel improve and dark-blob openings are gone; openings regular, no overlapping complexity. Held for a further round on ashlar randomness/shingle surface and main-vs-stable presence, not withheld from shipping.

## Independent re-judge — stage-7

Independent critical re-judge (Newport stage-7; did not sculpt or fix).
Read repo-root SKILL.md and README stage-7 fix round; candidate.gltf verified
byte-identical to rounds/stage-7.gltf (sha256
82cf02da8e000255265d60ba239d3cf6fb50919278388c16aad16c39fedacc4c, matching
README). Embedded wall texture verified multi-colour: 128x128 JPEG, 13 unique
colours (stage-5 had 1), valid clapboard plain_texture kind on the wall
material. Own per-pixel z-buffer facade renders (S/E/N/W + isoSE/isoNW,
texture-sampled, plus enlarged S/N and stage-5 iso for regression) in
cache-newport-7/rejudge7-75000054.png, compared with nomination Section 7 text
and photos in cache-newport-7 (south-west views + plan). Pass bar: mean >= 3.5,
no category < 3, footprint fit >= 3. Categories: massing/roof, openings/bays,
features, materials/color, footprint fit.

Re-judge scores: 3.5/3.5/3.5/3.5/4.0 = 3.60
Verdict: PASS
Largest discrepancy: Five small regular gabled dormers per elevation simplify the documented numerous dormers of various shapes/groupings (large shed/eyebrow dormers in the south-west photo), and shingle coursing runs diagonally across the gambrel end caps
footprintProblem: none

- Massing/roof: main-house presence fixed — high gambrel (ridge 11.6 m, first floor 4.5 m) overspreads the west porch as documented and now dominates the composition; stable is subordinate (eave 3.2 m, ridge 5.4 m) though still very long, as in the plan/footprint. True gambrel kept: steep lower slope containing the second floor, shallower upper slope, break clearly legible in E/W end views. Arched passage separates house and stable; lost round tower correctly omitted.
- Openings/bays: five dormers per elevation in the lower slope, regular rhythm; tall first-floor windows, east/west gambrel-end windows, north arched entrance, stable windows/arched west door and passage arches all legible. Dormers are smaller and more uniform than the photo's large varied dormers.
- Features: north stonework carried up with arch over the entrance, three-sided bay (north) and oriel (south), west porch slender columns on ashlar parapet under the gambrel overhang, and two tall corbelled brick chimneys all present; bay/oriel side lights read dark, porch columns thin at render scale. No applied ornamental trim, correct.
- Materials/color: random ashlar now reads as individual long narrow stones of varied length/row height with irregular joints and two stone tones over dark mortar — the even grey stripes are gone; stones are large/blocky and occasional dark wall-tone stones read plank-like. Valid multi-colour clapboard texture plus proud coursing relief bands on both gambrel slopes, stable roof and oriel give weathered-shingle coursing on S/N elevations; end-cap coursing is diagonal (UV), a minor defect. Weathered-shingle brown vs light ashlar vs brick accent contrast matches the documented materials.
- Footprint fit: named long E-W footprint incl. stable setback/passage followed, plan/GERS/anchor unchanged, no inflation; height growth is within the footprint.
- Regression/detail: vs stage-5 iso, main-vs-stable presence, ashlar randomness and shingle surface all improve with no blank/shard geometry, no irregular overlapping openings, and no invented silhouette features. Passes the bar; dormer variety/scale and end-cap coursing direction are the remaining refinements, not blockers.
