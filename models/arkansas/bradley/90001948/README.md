---
nrhp_ref: '90001948'
name: Martin, Dr. John Wilson, House
state: arkansas
county: bradley
city: Warren
address: 200 Ash St.
gers_id: 900d7aae-c880-49ad-b081-68a7b6049e38
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity held: see README match decision'
lon: -92.06792247
lat: 33.6171045
eave_height_m: 6.8
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001948.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001948.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001948
sculpt: sculpt.py
anchor:
  lon: -92.06792247
  lat: 33.6171045
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000002571fb8a5a0457c03bd0f9df00cf404078584d7c5a0457c0a499dd49face40402691d849580457c0f1924957face4040a30ee14e580457c04371c79bfcce404021bd97b1570457c02b2ff99ffcce404050583dbb570457c0718797f100cf40402571fb8a5a0457c03bd0f9df00cf4040
  bbox:
  - -92.0680263
  - 33.6170132
  - -92.0678524
  - 33.6172163
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity held: see README match decision'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 90001948 — Martin, Dr. John Wilson, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF not digitized; photos in Text PDF viewed; Mapillary none in Warren)

Post-Civil-War two-storey wood-frame vernacular Greek Revival I-house, weatherboard, brick foundation, asphalt shingle roofs, ell-shaped/L plan: full-length shed-roof two-storey open front (south) porch on six turned posts each storey with jig-sawn balustrade upper, single-storey screened porch eastern end bay on chamfered columns, single-storey gable open entrance porch on rear ell gable end, shed-roof enclosed room west side of ell/north side of main. South facade six bays: screened porch sixth/east bay, central double-leaf entrances both floors (first with 11-pane transom + 6-pane half-sidelights), two 6/6 windows each side both floors. East: two 6/6 second flanking central exterior brick chimney (fireboxes both floors), door + 6/6 first, Craftsman eave brackets, ell three 3/1 windows. West similar chimney removed, shed room small 6/6 + door/2/2. North ell: gable porch east, two 3/1 west, shed room three 6/1 first + 6/6 second. Photo viewed (south porch).

## Match decision

Chosen GERS 900d7aae-c880-49ad-b081-68a7b6049e38 v4, score 23.1, dist 16.9 m, area 327.0 m2, sources Microsoft ML Buildings. REJECTED point-in d25c9da6 (score 90, 71.2 m2 - outbuilding/garage, NumCBldg=3) and 101.0 m2 east neighbour. Chosen 900d7aae score 23.1, dist 16.9 m north, 327.0 m2 L-outline: south I-house front 15.8 m (six bays incl. screened-porch bay in SE notch) + rear ell north. Identity_held, confidence moderate-high.
Anchor = footprint ring vertex-mean (-92.06792247, 33.61710450), never the NRHP point (-92.06788221599999, 33.616861853000046).
Note: statewide arkansas-matches.json had no candidates for most Bradley refs (Overture part-43 not yet fetched by coordinator); candidates here were extracted by this tranche from the same Overture 2026-12-16.0 release, part-00043, Bradley envelope only, into cache-bradley (southern refs 03001454/07000956 from existing part-42 candidates).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof per nomination (see sculpt.py Stage 1).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos (Stage 2).
3. Refinement: porch/tower/chimneys/bands/signage as documented; lettering not modelled (Stage 3).

u=east v=north; main I-house x=-9.3..3 y=-10..0 side-gable, ell x=-9.6..0 y=0..12.4, shed room x=0..6.3 y=0..12.4, two-storey south porch + screened east bay stage 3, east chimney.
Heights eave 6.8 m / total 9.2 m inferred from storeys/photo proportion (Overture height: 5.702474594116211). Palette from materials list/photo; colours not stated in text are inference. Gaps/inference flagged in held_reason and above; unseen elevations follow documented rhythm. Mapillary: searched Warren (0 panoramas within 400-500 m), not used.

## Judge reviews

# Judge review — 90001948 (Bradley County, Arkansas)

Independent judge (not the sculptor), stage-3 candidate compared with nomination
Section 7 and nomination photos in cache-bradley (Photos PDFs not digitized).
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Scores: 3/3.5/3.5/4/3 = 3.4
Verdict: HELD
Largest discrepancy: shed-roof enclosed room is placed east of the ell as a second broad rear block; text puts it along the western side of the ell / northern side of the main house
footprintProblem: none

Six-bay south front with central double-leaf doors both floors, full-length two-storey porch on six posts per storey, screened east bay, east exterior chimney and weatherboard palette match the south-porch photo well. Rear ell is correctly single-storey, but ell+shed-room massing is too broad/mirrored and rear fenestration is generic. Identity_held (reassigned, score 23.1; point-in outbuilding rejected). Regression/detail: front bays regular and correct in count; balustrade simplified to rails, brackets present.
