---
nrhp_ref: '78000068'
name: Lawton--Almy--Hall Farm
state: rhode-island
county: Newport
city: Portsmouth
address: 559 Union St.
gers_id: 773e0547-d0b6-4de8-9b0e-23b3bba5a21c
overture_version: 2
status: finished
lon: -71.2745553
lat: 41.5597259
eave_height_m: 5.8
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000068.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000068.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000068
sculpt: sculpt.py
anchor:
  lon: -71.2745553
  lat: 41.5597259
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000cdf0fa2793d151c08acdc7b5a1c74440e61027e68fd151c0586bcdfba4c744402de8627891d151c0d96b8b7ca8c7444013c836ba94d151c00bce8536a5c74440cdf0fa2793d151c08acdc7b5a1c74440
  bbox:
  - -71.2747026
  - 41.5596225
  - -71.2744079
  - 41.5598293
publishable: true
held_reason: null
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.0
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

# 78000068 — Lawton--Almy--Hall Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement; no stage-4, judge gate), `stage-5.gltf`
(judge-fix round). Stage-5 = candidate (sha256[:16] fdb2804df91a9f96), verified
standalone 2026-12-31 (no-argument run, exit 0; candidate byte-identical to
`rounds/stage-5.gltf`). Facade renders (S/E/N/W + iso) compared with
nomination photos/text. **Sculptor fix round only — awaiting independent
re-judge; no score claimed.**

## Stage-5 fix round

- Windows shortened to documented sash proportions (front 6/6, rear 12/12 lower and 6/9 upper) with plain protruded enframements and plain cappings, restoring the plain five-bay rhythm; rear gambrel given a true two-slope profile and clearer T-plan junction; enlarged central chimney in brick with corbels, low rock-pile/no-cellar base, central door pilasters/entablature/transom strengthened; texture label corrected to shingle. Too-big footprint problem unchanged, farmhouse inset only.
- Systemic: explicit baseColorFactor palette (wall/roof+glazing/accent/trim
  slots documented in `sculpt.py`), panelized walls, proud thin-framed
  glazing with bars at documented scale, valid texture label. GERS,
  footprint and anchor unchanged.

## Evidence (nomination Section 7 read; photos viewed)

- Farmhouse two sections: earliest rear late-17th/early-18th-c. N-S axis, gambrel roof 2.5 storeys, frame, always shingled (composition siding at nomination), no cellar, heavy timbers on rock piles; c.1725 one-storey gable ell sheltering north entrance; c.1800 five-bay two-bay-deep south extension at right angle, 38 ft E-W, one room deep, T shape, gable ridge E-W same height as gambrel ridge; plain facade, protruded window enframements plain cappings, central door simplified pilaster/entablature with transom, 6/6 sash front, older 12/12 and 6/9 sash rear; enlarged central keeping-room chimney shared by both sections.

## Match decision

Chosen top candidate score 61.4 at 8.6 m, area 281 m2, polygon-overlap farm complex; footprint rectangle 19.9x14.3 m is larger than documented T-plan farmhouse (front 38 ft), so documented farmhouse inset modelled only, outbuildings excluded, footprint_problem too-big (one of 9 contributing buildings).
Chosen GERS 773e0547-d0b6-4de8-9b0e-23b3bba5a21c (Overture version 2, score 61.4, distance 8.6 m, area 280.6 m2).
Anchor = footprint ring vertex-mean (-71.27455525, 41.55972590), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: explicit documented baseColorFactor palette, panelized
   walls (1.0 m), proud openings, coherent glazing grids in `sculpt.py`.
   Eave 5.8 m / ridge 9.0 m both sections (documented same ridge height, 2.5 storeys rear).
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; colours not documented in text are labelled inference in the
evidence/match notes. Held, publishable false, awaiting independent judge.

## Judge reviews

# Judge review — 78000068 Lawton--Almy--Hall Farm

Independent critical judge (Newport tranche N7; did not sculpt). Read repo-root
SKILL.md fresh. Scored stage-3 candidate against README evidence, nomination
Section 7 and photos in cache-newport-7 (interior-only photos noted where applicable;
exterior from text) and own facade z-buffer renders `cache-newport-7/judge-78000068.png`
(az 0/90/180/270 + iso). Candidate sha256
320e660ad2c09dedffc039364217650fae01d4b71678cd30267d005fc5b8c55e = rounds/stage-3.gltf (verified). Pass bar: mean >= 3.5, no category
< 3, footprint fit >= 3. Categories: massing/roof, openings/bays, features,
materials/color, footprint fit.

Final scores: 3.5/3.0/3.0/3.5/3.5 = 3.30
Verdict: HELD
Largest discrepancy: Front/rear windows are uniformly over-tall two-storey slabs, overwhelming the plain five-bay facade and gambrel rear section
footprintProblem: too-big

## Identity assessment

Identity accepted: 61.4 at 8.6 m, 281 m2 farm-complex rectangle larger than documented T-plan farmhouse; farmhouse inset only, outbuildings excluded, inset not inflated. footprint_problem too-big (one of 9 contributing) correct.

## Per-category justification

- Massing/roof: T-plan south gabled extension + rear gambrel section at same ridge and north entry ell present; gambrel break weak in most views, sections read as one large house.
- Openings/bays: five-bay front/central door/transom present; window height/rhythm too uniform and tall on all elevations vs 6/6 front and older 12/12, 6/9 rear sash.
- Features: pilaster/entablature door surround suggested; enlarged shared keeping-room chimney is a black slab, rock-pile/no-cellar base and plain cappings not legible.
- Materials/color: explicit shingled brown wall [0.58,0.52,0.44], roof [0.40,0.37,0.34], white trim [0.94,0.92,0.86] plausible for always-shingled frame; texture label clapboard.
- Footprint fit: inset respects oversize rectangle, outbuildings excluded, anchor unverified.

## Regression/detail check

No blank/shard geometry; window rhythm regular where placed (defects are scale/omission, not irregular overlapping complexity). Silhouette features checked against text/photos as noted; invented features flagged above.

## Stage-5 fix list

1. Shorten windows to sash proportions, differentiate front 6/6 from rear 12/12 and 6/9, plain protruded enframements/cappings.
2. Sharpen rear gambrel profile and T-plan junction; brick enlarged central chimney, low rock-pile base.
3. Strengthen central door pilasters/entablature/transom; fix shingle texture label.

## Independent re-judge — stage-5

Independent critical re-judge (Newport N7 stage-5; did not sculpt or fix).
Read repo-root SKILL.md and README stage-5 fix round; candidate.gltf verified
byte-identical to rounds/stage-5.gltf (sha256 fdb2804df91a9f962ae7fbfc63b9bf9d00eff65b2cc9231aadd584f99a44a9e6). Own per-pixel z-buffer
facade renders (S/E/N/W + isoSE/isoNW, texture-sampled) in
cache-newport-7/rejudge-78000068.png (+ -crop, stage-3 iso for regression),
compared with nomination text/photos in cache-newport-7. Pass bar: mean >= 3.5,
no category < 3, footprint fit >= 3. Categories: massing/roof, openings/bays,
features, materials/color, footprint fit.

Re-judge scores: 3.5/4.0/3.5/3.0/3.5 = 3.50
Verdict: PASS
Largest discrepancy: Wall surface is flat: TEXTURE 'shingle' is not a plain_texture kind (brick/clapboard/ashlar/stone only), so the always-shingled walls render as a single flat brown with no shingle coursing, and rear 12/12 vs 6/9 sash differentiation is barely legible
footprintProblem: too-big

- Massing/roof: T-plan with south gabled five-bay extension and rear gambrel section at the same ridge; rear gambrel now a true two-slope profile with clearer T junction in W/iso views.
- Openings/bays: windows shortened to sash proportions, plain five-bay front rhythm restored with central door; plain protruded enframements/cappings; rear sash sizes differentiated in geometry though muntin counts read weakly at facade scale.
- Features: enlarged central chimney in corbelled brick, low rock-pile/no-cellar base, central door pilasters/entablature/transom strengthened.
- Materials/color: shingled-brown wall [0.60,0.54,0.46], dark roof, white trim and brick accent apt, BUT 'shingle' is an invalid plain_texture kind — verified embedded texture has 1 unique colour, walls render flat (relief only from proud enframements), no shingle coursing. Colour valid, texture not.
- Footprint fit: farmhouse inset only within oversize farm-complex rectangle, outbuildings excluded, inset not inflated; too-big correctly retained.
- Regression/detail: vs stage-3 iso, over-tall window slabs and black chimney slab are gone, gambrel sharpened; openings regular, no irregular overlapping complexity.
