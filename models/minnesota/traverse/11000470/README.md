---
nrhp_ref: '11000470'
name: District No. 44 School
state: minnesota
county: traverse
city: Campbell
address: US 75 (Taylor Township)
gers_id: e34730b1-e788-4b93-995a-522bb1ce9b86
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held: assumptive nearest 21m score19, ML footprint
  undersize vs documented plan'
lon: -96.493144425
lat: 46.00059055
eave_height_m: 3.3
total_height_m: 5.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000470.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000470.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000470
sculpt: sculpt.py
anchor:
  lon: -96.493144425
  lat: 46.00059055
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000da345b1e901f58c084526ae514004740b0ccb62e901f58c03e986fd81100474040451f3d8f1f58c0449d5ece110047409f4d582c8f1f58c08a5759db14004740da345b1e901f58c084526ae514004740
  bbox:
  - -96.4931752
  - 46.0005434
  - -96.4931136
  - 46.0006377
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity_held: assumptive nearest 21m score19, ML
    footprint undersize vs documented plan'
  sculptor_agent: 42d69ae4-152a-4e58-8afd-6b0e4bb81f3a
  judge_agent: 2ddef9a0-1e29-43ad-919e-21cee6742eeb
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 11000470 — District No. 44 School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF not digitized)

1891 one-story wood-frame school, white clapboards, asphalt-shingle gable roof,
concrete-block foundation, three parts: vestibule ~6x12 ft at south front, schoolroom
~26x18 ft, coal shed ~8x12 ft shed-roofed 1914 addition at north rear (shiplap siding).
Simple bell tower with bell on the ridge at the south front; concrete-block chimney
through the ridge at the north rear. Vestibule: paneled door + screen door south,
narrow window each sidewall, concrete landing, 'District 44' sign and lamp above the
door. East/west schoolroom sides identical: three 2/2 double-hung windows each (black
storm sash). Coal shed small door on east side. Noncontributing privy not modelled.
Photos PDF returned a placeholder image (not digitized) - text-only evidence.

## Match decision

Chosen GERS `e34730b1-e788-4b93-995a-522bb1ce9b86` v4, score 19.0, dist 21.0 m,
area 46.3 m2, sources Microsoft ML Buildings; nearest candidate (only other candidate
162 m away, score 0). Assumptive match per brief (nearest <=25 m, east of US 75 as
documented), flagged identity_held. 10.3x4.46 m N-S rectangle vs documented ~40x18 ft
(12.2x5.5 m, ~59 m2 with narrower ends): ML footprint undersize but shape/orientation/
setting converge, and it is far too large for the privy. Anchor = footprint ring
vertex-mean, never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted 4.46x10.3 m three-part block (u at -1.7 deg, +v north):
   narrower gabled vestibule south, wider gabled schoolroom, narrower shed-roofed coal
   shed north; documented part widths/lengths scaled proportionally to the footprint.
2. Openings: south vestibule door, narrow vestibule side windows, three windows on
   each schoolroom side, coal-shed east door.
3. Refinement: concrete-block foundation bands, bell tower with dark bell block and
   pyramid cap on the south ridge, concrete-block chimney on north ridge, sign band
   (lettering not modelled), lamp, concrete landing steps.

Heights eave 3.3 m / total 5.1 m (bell tower 6.65 m) from one-story form and documented
plan; Overture ML height 3.7 m not used as ridge. Palette: white clapboard, dark asphalt
roof, dark sash/storm windows. Gaps: no photos digitized, so window proportions, bell
tower form and coal-shed roof pitch are text-based inference; footprint undersize noted
above. Mapillary not used.

## Judge reviews

# Judge — 11000470 District No. 44 School (Minnesota tranche mn7)

Separate judge agent (not the sculptor), 2027-01-01. Evidence: nomination
Section 7 text in cache-mn7 (Photos PDF not digitized — placeholder only, so
no photo comparison was possible); candidate/stage renders via
`pipeline/render_gltf_png.py`; sculpt.py/README read, not edited.

Scores: 4/3.5/3.5/3.5/2 = 3.4
Verdict: HELD
Largest discrepancy: Footprint/identity — the assumptive nearest ML footprint (score 19.0, 21.0 m from the NRHP point) is 10.3x4.46 m / 46.3 m2 against the documented three-part plan of about 40x18 ft (12.2x5.5 m, roughly 59 m2), so the whole model is scaled about 20% undersize in plan and the match itself remains unverified.
footprintProblem: too-small

Category order: massing/roof, openings/bays, features, materials/color,
footprint fit. Pass bar mean >= 3.5, no category < 3, footprint fit >= 3 —
failed on mean and footprint fit.

## Critique

- Massing/roof (4): The documented three parts are all present in the right
  order and proportions — narrower gabled vestibule at the south front,
  wider gabled schoolroom, narrower shed-roofed coal shed at the north rear
  (part length/width ratios match the 6x12 / 26x18 / 8x12 ft text). One
  story, eave 3.3 m, ridge 5.1 m, plausible gable pitch. Held back only by
  the uniform underscaling to the small footprint (scored under footprint
  fit) and text-only roof pitches.
- Openings/bays (3.5): South vestibule door, one narrow window in each
  vestibule sidewall, three regularly spaced windows on each schoolroom
  side, and the coal-shed east door all match Section 7 exactly in count
  and placement. No screen door, no 2/2 sash/storm-sash articulation beyond
  dark glazing, and window proportions are inferred without photos.
- Features (3.5): Bell tower on the ridge at the south front, concrete-block
  chimney through the ridge at the north rear, sign band and lamp above the
  door, and concrete landing steps are all modelled. The belfry is a solid
  block with a dark inset rather than an open tower with a visible bell,
  its pyramid cap is heavy for a "simple bell tower", the sign has no
  "District 44" lettering, and the documented west-wall ventilator near the
  foundation is missing.
- Materials/color (3.5): White clapboard (renders cream), dark asphalt
  shingle roofs, and black storm sash follow the text. The concrete-block
  foundation and chimney read as pale trim rather than grey block, and the
  coal shed's shiplap siding is indistinguishable from the clapboard.
- Footprint fit (2): See largest discrepancy. Shape, N-S orientation, and
  setting east of US 75 converge and it is far too large for the privy, so
  the identity is plausible, but score 19.0 / 21.0 m is assumptive and the
  plan is materially undersize versus the documented dimensions. A fix
  round should not simply enlarge the model off its footprint; identity
  needs verification/rematch evidence first. Not leaveOffMap: ship held
  with the identity and size caveats recorded.

## Regression / detail check

Stage 1 → 2 → 3 adds openings then foundation/bell tower/chimney/sign/
landing with no complexity lacking textual evidence; window rhythm stays
regular (three per side, evenly spaced) and no silhouette detail is
invented beyond the documented bell tower (a tower, not a spire/finial)
and chimney. Diagonal planes partly covering the door/windows in the PNG
render are painter's-algorithm sorting artifacts of the render script, not
model geometry — opening counts were verified in sculpt.py. No regression
found; the held verdict rests on footprint fit, not on stage-3 additions.
