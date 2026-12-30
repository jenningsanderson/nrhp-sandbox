---
nrhp_ref: 08001003
name: Hotel LaBonte
state: wyoming
county: Converse
city: Douglas
address: 206 Walnut St.
gers_id: 65e85b76-122d-4b77-b889-b125090ce53c
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; reassigned identity, anchor unverified
lon: -105.3850151
lat: 42.7611062
eave_height_m: 11.4
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08001003.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08001003.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08001003
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; reassigned identity, anchor unverified
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -105.3850151
  lat: 42.7611062
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 3
  footprint_wkb_hex: 0103000000010000000a000000551c6217a0585ac02f75464a696145409ce2cc0aa0585ac0c707872870614540ec38d961a7585ac0387bb14170614540bcb43c6aa7585ac08195438b6c614540a4726e6ea7585ac0dca4fd6a69614540e1f2b3eca4585ac00c299a6269614540f93482e8a4585ac0b119e0826c614540dd836b49a2585ac04bdea5796c614540c5419d4da2585ac06b31d35169614540551c6217a0585ac02f75464a69614540
publishable: false
---

# 08001003 - Hotel LaBonte

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement). Rendered with
`pipeline/render_gltf_png.py` (`render.png`). No generic generator, no photo
textures. Index/county README are the coordinator's; not touched here.
Status: **HELD (stage 3) — stage 5 PENDING-REJUDGE**.

## Evidence

Section 7 + photos appended to Text PDF viewed (Photos PDF not digitized): 1913-14, 3-storey red face-brick neo-Renaissance, U-shaped E/W wings flanking recessed central wing enclosing courtyard, flat roof with terra-cotta cornices + stepped central pediment, brick piers/recessed bays/spandrel panels, replacement casement upper windows, west-wing storefronts (S + W north end), east-wing round-arched ground openings with keystones, common-brick E/N walls with segmental-arch windows, angled north stair bay, fire escapes, 1-storey dance-hall addition in courtyard with canopy/signs, HOTEL LABONTE neon signs.

## Match decision

REASSIGNED: NRHP-point candidates are 76-90 m2 fragments 4-11 m away (not a 3-storey U hotel); named Overture footprint 'Hotel LaBonte' 65e85b76 208.5 m south accepted on name+address/corner (NE corner N Second/Walnut, 206 Walnut)+U-plan: outline 36.9x23.5 m with south-open courtyard notch matching Section 7 exactly. **footprintProblem: reassigned; courtyard dance hall inside notch modelled as 1-storey infill; anchor unverified.**

## Stages

1. Massing/roof form rooted in the Overture footprint.
2. Openings/features per evidence above.
3. Materials/refinement (trim, bands, parapet/coping, surface courses).
   Candidate was stage 3 (HELD); see Stage 5 below.

## Palette / heights

3-storey hotel, parapet eave 11.4 m, stepped central pediment 12.4 m from photos (Overture ML height 6.77 m far below, not used). Photos appended to Text PDF; Photos PDF not digitized.

## Gaps

Bay counts approximated from photos/text (no dimensioned elevation); sign lettering as blocks; fire escapes/angled stair bay simplified; dance-hall plywood cladding shown as pale trim material.

## Stage 5 fix round (HELD stage-3 mean 2.8, PENDING-REJUDGE)
Judge largest discrepancy (reassigned identity/anchor unverified, footprintProblem: unsure-match) cannot be resolved from cached evidence — flag kept honest, FOOTPRINTS unchanged. Fixes: two-storey brick piers on west + south facades (joining courtyard piers), spandrel panels between 2nd/3rd windows on principal facades, segmental-arch (arch) upper windows on common-brick east/north (centre-north bays removed for stair bay), angled north stair bay with arch windows, two north fire escapes (platforms/rails/ladders at corridor ends), 3-step central pediment replacing plain block, storefront recessed doors + transoms + glass-block bulkheads, keystone emphasis over east round arches, dance-hall plywood battens + canopy sign panel. Regression/detail check: regular bay rhythm retained, no new dormers/chimneys/sign lettering invented; common-brick colour differentiation still not modelled (single wall material) — gap. Render is renderer's fixed isometric (south/courtyard); north fire escapes/stair bay not visible in it. Candidate = stage 5 = rounds/stage-5.gltf (hash-identical, verified fresh no-arg run).

## Judge reviews

# 08001003 Hotel LaBonte — Stage 3 Judge

Independent judge (not the sculptor), critical review against cached nomination Section 7 and photos appended to the Text PDF (Photos PDF not digitized), README, render.png, and sculpt.py. `candidate.gltf` verified byte-identical to `rounds/stage-3.gltf` (sha256 03ee7753289629ef3e2cac23652ada40d1ac0421d5eabd22c82677b6bed577bf).

## Evidence summary
1913-14 three-storey red face-brick neo-Renaissance hotel, U-shaped east/west wings flanking recessed central wing around a courtyard, flat roof with terra-cotta cornices and stepped central pediment, brick piers/recessed bays/spandrel panels, replacement casement upper windows, west-wing storefronts, east-wing round-arched ground openings with keystones, common-brick east/north walls with segmental-arch windows, angled north stair bay, fire escapes, one-storey dance-hall addition in courtyard, HOTEL LABONTE neon signs. Match reassigned 208.5 m from fragmentary NRHP-point candidates to named U-plan footprint; anchor unverified.

Identity flag: reassigned
footprintProblem: unsure-match

| Category | Score |
|---|---:|
| Massing | 3.5 |
| Openings | 2.5 |
| Features | 2.5 |
| Materials | 3.0 |
| Footprint | 2.5 |
| Mean | 2.8 |

Verdict: HELD

Pass-bar assessment: fails — mean 2.8 < 3.5, Openings/Features/Footprint < 3. A reassigned identity must not be passed on component appearance, however suggestive the U-plan is. Ship with honest quality noted; iterate.

## Largest discrepancy
Identity/footprint verification: the U-plan, name, and corner address converge strongly, but the model still rests on a reassignment away from the NRHP point with unverified anchor and approximated wing/courtyard splits. Until that match is independently verified, the otherwise recognisable U massing cannot pass.

## Other discrepancies
- Upper windows are uniform rectangular slits on every elevation; segmental-arch east/north windows, recessed-bay rhythm, spandrel panels, and casement character do not read. Bay counts are approximated.
- Brick piers are modelled only on the courtyard central facade, not the varied pier/bay system of west and central elevations; cornices are generic bands.
- Angled north stair bay and both fire escapes are missing; stepped central pediment is a plain block.
- Storefronts are simplified slabs; east round arches lack keystones; neon signs are blank accent boxes.
- Dance hall is pale trim material rather than plywood cladding with canopy/sign detail; common-brick east/north walls use same face-brick as principal facades.

## Fixes
1. Independently verify reassigned footprint, anchor, and wing/courtyard dimensions against address/imagery and record evidence; only then reconsider footprint score.
2. Differentiate elevations: piers/recessed bays/spandrels on principal facades, segmental arches and common brick on east/north, keystoned round arches on east ground floor.
3. Add angled stair bay, fire escapes, stepped pediment profile, storefront recesses/transoms, and sign forms.
4. Re-render from southwest/south photo viewpoints for re-judge.

## Re-judge (stage 5)

Independent critical re-judge (not sculptor/fixer) against cached Section 7, photos appended to Text PDF, README, render.png, and sculpt.py geometry (render is fixed isometric from south/courtyard; north stair bay/fire escapes and parts of west/east elevations are hidden in it and were verified in sculpt.py). `candidate.gltf` verified md5-identical to `rounds/stage-5.gltf` (7faac96ce83c3aa93ce86953b0d8b422).

Identity flag: reassigned
footprintProblem: unsure-match

| Category | Score |
|---|---:|
| Massing | 3.5 |
| Openings | 3.0 |
| Features | 3.0 |
| Materials | 3.0 |
| Footprint | 2.5 |
| Mean | 3.0 |

Verdict: HELD

Pass-bar assessment: fails — mean 3.0 < 3.5 and Footprint 2.5 < 3 (no category other than Footprint is below 3). A reassigned footprint with unverified anchor must not pass on component appearance, however strongly the named U-plan, corner address, and courtyard notch converge.

## Largest remaining discrepancy

Identity/footprint verification, unchanged from stage 3: the model rests on a reassignment 208.5 m from fragmentary NRHP-point candidates to the named U-plan footprint, with unverified anchor and wing/courtyard splits inferred from the outline notch. Until that match is independently verified against address/imagery, the recognisable U massing cannot pass. Secondary: common-brick east/north walls still use the same face-brick wall material as principal facades, so the documented material differentiation does not read.

Improved vs stage 3 (mean 2.8 → 3.0), no regression in massing/footprint. Per-fix assessment:
- Two-storey brick piers on west + south facades joining courtyard piers: present in sculpt.py (protruding wall-material boxes, 3.8 m to eave) and visible in render; recessed-bay rhythm now reads, though pier widths/bay counts remain approximated with no dimensioned elevation.
- Spandrel panels between 2nd/3rd windows on principal facades: present, but modelled in pale trim whereas Section 7 describes rectangular *brick* panels — position right, material wrong; partial credit only.
- Segmental-arch upper windows on common-brick east/north, centre-north bays removed for stair bay: present (`arch` windows east 4 bays, north 6 bays flanking centre); casement character still not modelled and common-brick colour still absent.
- Angled north stair bay with arch windows: present as a prism protruding north of the rear wall with arch windows; side windows are asymmetric (one floor per angled side, opposite floors), which is not evidenced — a minor invented irregularity.
- Two north fire escapes: present (platforms, rails, ladder cylinders at corridor ends, hidden in render, verified in sculpt.py); simplified but correctly placed per Section 7.
- 3-step central pediment replacing plain block: present on central-wing parapet; profile now stepped as documented.
- Storefront recessed doors + transoms + glass-block bulkheads: south storefront has door, transom band, and pale bulkhead blocks; west storefront has door/transom but no glass-block bulkhead, and recess depth/angled glazed walls are not really modelled.
- Keystone emphasis over east round arches: small trim blocks over the three south arches only; the west-wall arch of the east wing and stucco-blocked flanking openings/door hood are not differentiated.
- Dance-hall plywood battens + canopy sign panel: battens and canopy/sign panel present, but battens are red wall material on pale trim and the sign is a blank accent box (no LABONTE INN lettering, no jackalope); plywood cladding still reads as pale trim.

Regression/detail check: regular bay rhythm retained on all elevations; no dormers, chimneys, or sign lettering invented; windows remain regular (arch vs rect now differentiated by elevation as documented). New detail defects are limited to the pale spandrels, asymmetric stair-bay side windows, and blank sign boxes noted above — none is a silhouette-level error (pediment is stepped, not a spire/block; signs are boxes, not invented ornament). Complexity added is evidence-based.

Next fixes if HELD:
1. Independently verify the reassigned footprint, anchor, and wing/courtyard dimensions against address/imagery and record the evidence; only then reconsider Footprint score/verdict.
2. Differentiate common-brick east/north material from face brick; make spandrel panels brick, not pale trim.
3. Fix stair-bay side-window symmetry from photos; add west-storefront glass-block bulkhead and recess depth; differentiate blocked east arches/door hood; render from southwest and north viewpoints for re-judge.
