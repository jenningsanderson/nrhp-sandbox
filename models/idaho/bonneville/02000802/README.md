---
nrhp_ref: 02000802
name: Holy Rosary Church
state: idaho
county: bonneville
city: Idaho Falls
address: 288 E. Ninth St.
gers_id: 624ce506-9e24-4aef-ad71-092c10548f4d
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.03056158
lat: 43.48952386
eave_height_m: 7.8
total_height_m: 12.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000802.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000802.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000802
sculpt: sculpt.py
anchor:
  lon: -112.03056158
  lat: 43.48952386
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000015000000a0a932e7f4015cc04344204dabbe454098bd1182fa015cc0b4b74a66abbe4540d34b8c65fa015cc0f8a41309a6be45405187156ef9015cc0875ffb13a6be4540bcc73e6df9015cc0b18284cda5be454063c790adf8015cc09940b6d1a5be4540996725adf8015cc0f8a41309a6be4540bfdc8200f4015cc016ecd0faa5be45408f2ad4e4f3015cc0d5fc42d9a5be4540aed3ed91f2015cc0933bc7dba5be4540d136a38bf2015cc05c1c959ba8be45408440d3b7f1015cc09edd1099a8be4540498446b0f1015cc00a9a3b9fa6be454079e008f7ef015cc04656c8a6a6be45400ea0dff7ef015cc0b4cbb73eacbe45409c82a1b3f1015cc0c003a84eacbe45405bc125b6f1015cc0f5300ff4abbe4540952fc3daf3015cc0e9263108acbe4540546e47ddf3015cc0135e279aacbe4540f4a78deaf4015cc001214894acbe4540a0a932e7f4015cc04344204dabbe4540
  bbox:
  - -112.0309148
  - 43.4894349
  - -112.0302713
  - 43.4896424
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02000802 — Holy Rosary Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-3 independent judge HELD (see JUDGE.md); stage-5 fix awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

1948 English Gothic church, gabled-front rectangular one-story block, red brick/white cast-concrete trim, wood shingle roof, symmetrical parapeted west facade, intersecting north/south gables suggesting transept, monumental stairs to two pairs of doors in pointed arches, balconette, statue niche (statue not modelled as spire), large arched stained-glass window with cross mullions between buttresses, stepped parapet with Latin cross, eight-bay sides with buttresses/pairs of lancet windows, three-story square bell tower north seventh bay with louver vents/concrete-brick cross (spire designed but eliminated - none modelled), 1954 rectory rear via hyphen/loggia, two-story rectory ridge N-S. Photos looking NE/SE.

## Match decision

Chosen candidate 0 score 47.0 (>=34) dist 13.0m area 953.2m2 name 'Holy Rosary Catholic Church'; REJECTED nearer candidate 1 (5.0m,128.8m2) as neighbour/garage-scale. Footprint merged church+rectory, modelled as nave+tower+rectory within extents, not overscaled. No duplicate GERS.
Anchor = footprint ring vertex-mean (-112.030561580, 43.489523860), never the NRHP point
(-112.03043523099996, 43.489318866000076).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 270°, front at low v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and plain dark sash/arch/Gothic windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/crosses as documented; lettering not modelled.

Heights eave 7.8 m / total 12.5 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.56, 0.28, 0.21, 1], roof [0.36, 0.33, 0.3, 1], accent (dark glazing) [0.13, 0.15, 0.17, 1], texture brick.
Gaps: Statue in niche omitted rather than invented; rectory/hyphen simplified; stained glass plain dark lancets. Mapillary not used — NPS text/photos were sufficient.

## Stage-5 judge fix

Stage-3 judge mean 3.20, footprint fit 3, footprintProblem too-big (merged recorded as too-big where applicable; cap stands, quality improved only). White cast-concrete trim bands, side/front buttresses with trim caps, balconette, empty statue niche, west-window tracery, wider monumental stairs, rectory/hyphen/tower openings. Merged footprint recorded as too-big; cap stands. Wall colour now renders via baseColorFactor over near-white texture; accent glazing [0.10, 0.14, 0.18]; plain sash, no X/star windows. Verified no-argument run writes candidate.gltf identical to rounds/stage-5.gltf.

## Judge reviews

# Independent judge — stage-3

Method: rendered `rounds/stage-3.gltf` at four rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination Section 7 text and photos in cache-tranche2-8. Scores are massing/openings/features/materials/footprint-fit, each /5. PASS requires mean >= 3.5, no score < 3, and footprint-fit >= 3; too-big/unsure-match (and merged/too-small) footprints capped honestly.

Scores: 3.5/3.5/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Nave, square bell tower and rectory read and lancets are regular, but white cast-concrete trim, buttresses, balconette/statue niche and monumental stairs are weak and the large west stained-glass window is plain; 953.2 m2 footprint merges church and rectory, capping fit.
footprintProblem: merged

Final scores: 4/4/3.5/3.5/3 = 3.60
Verdict: HELD
Largest discrepancy: Nave, bell tower, lancets, trim, stairs and cross-mullioned west window now read, but the merged church-plus-rectory footprint caps the verdict.
footprintProblem: too-big
