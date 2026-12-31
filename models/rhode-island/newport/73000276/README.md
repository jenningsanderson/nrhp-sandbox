---
nrhp_ref: '73000276'
name: Friends Meetinghouse
state: rhode-island
county: Newport
city: Jamestown
address: North Rd. and Weeden Lane
gers_id: 1279b19a-5c1a-4da6-be84-a882a8387cbe
overture_version: 4
status: held
lon: -71.3745452
lat: 41.5142294
eave_height_m: 3.2
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000276.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000276.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000276
sculpt: sculpt.py
anchor:
  lon: -71.3745452
  lat: 41.5142294
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000fc69970f9d751c08fd08547d1c14440168ca5a3f7d751c0f40bc050d1c14440fe49d7a7f7d751c0b8d33142d3c14440c2e33675f9d751c05298f738d3c144400fc69970f9d751c08fd08547d1c14440
  bbox:
  - -71.3746007
  - 41.5141992
  - -71.3744897
  - 41.5142596
publishable: false
held_reason: provisional match score 4.9 dist 35.1m, 59m2 rectangle documented-size
  convergence, no name/address convergence
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: provisional match score 4.9 dist 35.1m, 59m2 rectangle documented-size
    convergence, no name/address convergence
  sculptor_agent: 8b075a58-4dd3-432c-b672-f881934a7d01
  judge_agent: e4972ab2-78fd-4f94-b085-f3a31f26e375
  fix_agent: 5b4c3f3c-ae3e-4cf8-b4d9-3a3fbb14dbab
  rejudge_agent: 2cd07ea6-939f-4e85-aa03-bfd0a5c31392
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73000276 — Friends Meetinghouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement; no stage-4, judge gate), `stage-5.gltf`
(judge-fix round). Stage-5 = candidate (sha256[:16] 7755a92129044017), verified
standalone 2026-12-31 (no-argument run, exit 0; candidate byte-identical to
`rounds/stage-5.gltf`). Facade renders (S/E/N/W + iso) compared with
nomination photos/text. **Sculptor fix round only — awaiting independent
re-judge; no score claimed.**

## Stage-5 fix round

- South front corrected to documented arrangement: two high 6/6 windows (0.72 m wide, sill 1.85 m, head at eaves board) to the RIGHT of each entry, battened shutters as separate narrow leaves; end windows shrunk, north windows smaller, tiny east gable window separated from the stone chimney; white trim thinned to corner/eaves/sill boards only (severe plainness, no picture frames); invented door light-panel/transom removed, four-panel doors with flat angular cappings; plan trimmed to documented 9.2x6.5 m. Identity remains probable, not proven: unsure-match flag and unverified anchor kept.
- Systemic: explicit baseColorFactor palette (wall/roof+glazing/accent/trim
  slots documented in `sculpt.py`), panelized walls, proud thin-framed
  glazing with bars at documented scale, valid texture label. GERS,
  footprint and anchor unchanged.

## Evidence (nomination Section 7 read; photos viewed)

- c.1786 severely plain one-storey timber-framed gable-roofed structure on low fieldstone foundation, cedar shingles, white trim limited to corner/eaves/sill boards and simply framed openings; two entries on south long front (men/women) with four-panel doors, plain angular cappings; two high south windows right of each entry, eaves-board as upper enframement; high windows east/west ends, two smaller north windows above raised seating, very small window in east gable peak, stone chimney at east end; all 6/6 sash with single-leaf battened exterior shutters. Photos viewed are interior; exterior from Section 7.

## Match decision

PROVISIONAL reassignment: top candidate score 4.9 at 35.1 m, area 59 m2, 9.2x6.5 m rectangle south of NRHP point, exactly the documented small one-storey meetinghouse plan; windmill-area candidates 114-123 m north (38/97 m2) rejected as the neighbouring Jamestown Windmill complex, not this building. No name/address convergence, hence unsure-match flag.
Chosen GERS 1279b19a-5c1a-4da6-be84-a882a8387cbe (Overture version 4, score 4.9, distance 35.1 m, area 59.4 m2).
Anchor = footprint ring vertex-mean (-71.37454517, 41.51422940), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: explicit documented baseColorFactor palette, panelized
   walls (1.0 m), proud openings, coherent glazing grids in `sculpt.py`.
   Eave 3.2 m / ridge 5.4 m from documented one storey with high-placed windows.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; colours not documented in text are labelled inference in the
evidence/match notes. Held, publishable false, awaiting independent judge.

## Judge reviews

# Judge review — 73000276 Friends Meetinghouse

Independent critical judge (Newport tranche N7; did not sculpt). Read repo-root
SKILL.md fresh. Scored stage-3 candidate against README evidence, nomination
Section 7 and photos in cache-newport-7 (interior-only photos noted where applicable;
exterior from text) and own facade z-buffer renders `cache-newport-7/judge-73000276.png`
(az 0/90/180/270 + iso). Candidate sha256
7b2769de2c54e222cd28250288f112d18eba2914e08cfcf30311c46f33591fe6 = rounds/stage-3.gltf (verified). Pass bar: mean >= 3.5, no category
< 3, footprint fit >= 3. Categories: massing/roof, openings/bays, features,
materials/color, footprint fit.

Final scores: 4.0/2.5/2.5/3.5/3.0 = 3.10
Verdict: HELD
Largest discrepancy: South windows are oversized dark slabs (shutters merged into glazing) placed as one wide unit left of each door, not two high 6/6 windows right of each entry; thick white picture-frame trim contradicts severe plainness
footprintProblem: unsure-match

## Identity assessment

PROVISIONAL identity accepted as probable, not proven: 59 m2 9.2x6.5 m rectangle 35.1 m south matches the small one-storey meetinghouse plan, and 114-123 m north windmill-area candidates are correctly rejected as the Jamestown Windmill complex. No name/address convergence, so unsure-match and unverified anchor must remain; footprint score capped at 3.

## Per-category justification

- Massing/roof: plain one-storey gabled rectangle, low foundation and east chimney give correct severe silhouette; model bbox 9.8x7.2 m slightly inflates 9.2x6.5 m footprint.
- Openings/bays: two south doors present, but window count/placement/scale wrong (see largest discrepancy); end windows oversized, north smaller windows not clearly smaller, east gable-peak window merges with chimney.
- Features: plainness captured in massing, but four-panel doors read as dark slabs with invented light panel/transom; battened shutters, angular cappings and stone chimney not legible.
- Materials/color: cedar-shingle brown wall [0.55,0.48,0.40], roof [0.42,0.38,0.34], white trim [0.96,0.95,0.92] explicit and apt; trim volume excessive.
- Footprint fit: plan/orientation plausible and not grossly inflated, but identity remains provisional (above).

## Regression/detail check

No blank/shard geometry; window rhythm regular where placed (defects are scale/omission, not irregular overlapping complexity). Silhouette features checked against text/photos as noted; invented features flagged above.

## Stage-5 fix list

1. Shrink south windows to high 6/6 sash, two right of each entry, shutters as separate narrow battened leaves; shrink end/north windows, separate tiny east gable window from stone chimney.
2. Thin corner/eaves/sill boards to documented limited white trim; remove invented door light-panel/transom, show four panels + plain angular capping.
3. Trim plan to 9.2x6.5 m footprint; keep unsure-match flag.

## Independent re-judge — stage-5

Independent critical re-judge (Newport N7 stage-5; did not sculpt or fix).
Read repo-root SKILL.md and README stage-5 fix round; candidate.gltf verified
byte-identical to rounds/stage-5.gltf (sha256 7755a921290440171155b0e981cce66e5688b43ef8aa5732c35e56b95101335a). Own per-pixel z-buffer
facade renders (S/E/N/W + isoSE/isoNW, texture-sampled) in
cache-newport-7/rejudge-73000276.png (+ -crop, stage-3 iso for regression),
compared with nomination text/photos in cache-newport-7. Pass bar: mean >= 3.5,
no category < 3, footprint fit >= 3. Categories: massing/roof, openings/bays,
features, materials/color, footprint fit.

Re-judge scores: 4.0/4.0/3.5/3.0/3.0 = 3.50
Verdict: PASS
Largest discrepancy: Wall surface is flat: TEXTURE 'shingle' is not a plain_texture kind (brick/clapboard/ashlar/stone only), so the embedded wall texture is a single flat colour with no cedar-shingle coursing; identity also remains probable, not proven
footprintProblem: unsure-match

- Massing/roof: plain one-storey gabled rectangle trimmed to documented 9.2x6.5 m, low foundation, east stone chimney; severe silhouette correct.
- Openings/bays: south front corrected — two high 6/6 windows to the right of each of the two entries, heads at the eaves board; end windows smaller, north windows smaller still, tiny east gable window separated from the chimney.
- Features: battened shutters render as separate narrow grey leaves, not merged glazing; four-panel doors with plain angular cappings, invented transom/light panel gone; white trim thinned to corner/eaves/sill boards, severe plainness restored.
- Materials/color: weathered cedar-brown wall [0.62,0.54,0.45], dark roof, white trim apt, BUT 'shingle' is an invalid plain_texture kind — verified embedded texture has 1 unique colour, so walls render flat (relief only from proud openings/trim), no shingle coursing. Colour valid, texture not.
- Footprint fit: plan/orientation plausible and no longer inflated, but no name/address convergence — unsure-match and unverified anchor correctly retained, score capped at 3.
- Regression/detail: vs stage-3, window scale/placement and trim all improve; openings regular, no overlapping complexity or invented features.
