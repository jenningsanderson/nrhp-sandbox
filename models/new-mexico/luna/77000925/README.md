---
nrhp_ref: '77000925'
name: Luna County Courthouse and Park
state: new-mexico
county: luna
city: Deming
address: 700 S. Silver Ave.
gers_id: dec6e0a4-49e6-43f5-b6ee-d907af919861
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
lon: -107.75622723125
lat: 32.2621324375
eave_height_m: 9.2
total_height_m: 20.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000925.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000925.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000925
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 15cf118c-2399-4971-a84a-f09f8c7a614b
  judge_agent: c53bdb1c-4caf-42f4-aaa5-430c03bf9b9b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -107.75622723125
  lat: 32.2621324375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000110000001a76ce0564f05ac0fae648788c2140403f6c8e1862f05ac0dc29c2f28c21404039f1d58e62f05ac00982114592214040a98cda5864f05ac08c7ad2d3912140409133034b64f05ac0ebcac23291214040d8f335cb65f05ac0a47a21d390214040a26aaadd65f05ac09251afa59121404088ce7c186bf05ac0c237a858902140408e603eb46af05ac09bf8b4d48b214040be1589096af05ac041237dff8b214040a68e9fd769f05ac0d70231bf8921404079bdeab765f05ac0d13fc1c58a21404025eda1d865f05ac071033e3f8c214040a2c96a5f65f05ac05ff4705d8c21404079ee981565f05ac0ae9d2809892140406e1805c163f05ac0d2730b5d892140401a76ce0564f05ac0fae648788c214040
  bbox:
  - -107.7565366
  - 32.2619945
  - -107.7559873
  - 32.2622763
publishable: false
---

# 77000925 — Luna County Courthouse and Park

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Status held awaiting
independent judge; no judge scores claimed. Index/county README are the
coordinator's; not touched here.

## Evidence (Section 7 read; photos viewed where digitized)

1910 imposing 100x50ft red brick 2.5-story courthouse, north front with Greek portico: two Ionic columns, triangular pediment dentil frieze, balcony iron railing, arched entry, eight arcaded second-story + eight first-story windows with brown sandstone surrounds, central clock tower with double arched window, octagonal clock stage, silver scalloped metal pitched roof, gabled dormers each end + beside tower, high brick foundation/steps; 20x75ft addition. Photo 1 viewed.

Nomination PDFs cache-first in tranche cache-nm1 (previous attempt's cache
reused; no new NPS fetch needed). Mapillary not used.

## Match decision

Chosen GERS `dec6e0a4-49e6-43f5-b6ee-d907af919861` v2, score 110.4,
dist 0.0 m, area 1047.9 m², Overture name
'Luna County Court House', evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.81 'Luna County Court House'"]. Score 110.4 point-in-footprint name-sim 0.81; footprint 49.6x29.4m merges historic 30.5x15.2m block + addition south/east; modelled historic block west/center + lower east addition. Anchor vertex-mean.
Anchor = footprint ring vertex-mean (-107.75622723125, 32.2621324375), never the
NRHP point (-107.75630313599999, 32.262146632000054).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof form as documented (u axis
   8°; see sculpt.py Stage 1).
2. Openings/features: doors/windows/bays per Section 7/photos (Stage 2).
3. Refinement: bands/parapets/porch/canopy/chimneys/steps/signage forms as
   documented; lettering not modelled (Stage 3).

Heights eave 9.2 m / total 20.5 m from nomination form,
photo proportion and Overture height 6.753669738769531. Footprint problem:
merged addition south/east. Gaps/inference are flagged in held_reason and evidence above;
unseen elevations follow the documented rhythm.

## Stage 5 fix round (2026-12-30, HELD mean per JUDGE.md; no new scores)

Largest discrepancy addressed: Tower rebuilt as tall square shaft over portico center with double-arch window, clock disc, cornice, narrower octagonal stage and steep spire+finial; portico pediment is a true gable on heavier Ionic columns with dentils; eight dark arched windows per floor flanking; addition fenestrated with parapet.
Regression check vs stage 3: window regularity/bay rhythm preserved or
regularized (no irregular/overlapping openings added); silhouette identity
feature rebuilt at proper scale per Section 7/photos; FOOTPRINTS and anchor
unchanged. `rounds/stage-5.gltf` = no-argument `candidate.gltf` (verified
identical). Verdict remains HELD pending independent re-judge; no new scores
claimed here.

## Stage 6 fix round (2026-12-30, second fix; HELD per stage-5 re-judge in JUDGE.md; no new scores)

Largest discrepancy addressed: Clock tower raised and narrowed (shaft to 17.4m with corner pilasters, double-arch window and clock disc, octagonal stage 17.4-20.1m with clock face and hands, steep spire to 23.6m plus finial) so it reads as the landmark tower rather than a squat cap; balcony floor thickened with railing re-set, dentil frieze band under the pediment, Ionic capitals/bases enlarged.
Systemic material fix: wall colour is now carried as explicit glTF
`baseColorFactor` (evidence WALL colour) with a light material texture via
`write_model(stage=6, texture_from_stage=6, wall_color_from_stage=6)`, so
walls no longer render beige in texture-blind renderers; roof/trim/accent
materials already carried baseColorFactor and were re-verified.
Regression check vs stage 5: window regularity/bay rhythm preserved or
regularized (no irregular/overlapping openings added); FOOTPRINTS, anchor
and GERS unchanged. `rounds/stage-6.gltf` = no-argument `candidate.gltf`
(verified byte-identical). Verdict remains HELD pending independent
re-judge; no new scores claimed here.

## Judge reviews

# Judge — 77000925 Luna County Courthouse (luna)

Independent judge (did not sculpt this model). Rendered candidate.gltf in two
opposite isometric z-buffer views (judge-nm1/77000925-render2.jpg, sheet
77000925-sheet2.jpg) and compared against nomination Section 7 text and
Photos PDF pages actually viewed (or not-digitized placeholder where noted).
Wall material judged from embedded texture colour, not the pipeline
renderer's default tan. Pass bar: mean>=3.5, no category<3, footprint>=3.
Categories: massing/roof, openings/bays, features, materials/color,
footprint fit.

Final scores: 2.5/3.0/2.0/3.0/2.5 = 2.6
Verdict: HELD
Largest discrepancy: Tall square clock tower with octagonal stage and spire shrunk to a squat dome
footprintProblem: merged

## Critique

Portico with two columns/pediment, arched windows, dormers, steps and red-brick texture are present versus Photo 1. But tower silhouette—the landmark detail—is wrong, balcony railing/dentil frieze weak, eight+eight window count not met, east/south addition is a huge blank slab. Footprint merges historic block + addition.

Regression/detail check: window regularity, bay rhythm and silhouette
details (portico/pediment, parapet, tower/spire, dormers, chimneys,
signage/ornament) were checked explicitly against the photos/text above;
defects named there are the fix-round targets, in largest-discrepancy order.

## Re-judge (stage 5)

Independent re-judge (did not sculpt or fix this model). Rendered
rounds/stage-5.gltf in two opposite isometric z-buffer views
(judge-nm1-re/77000925-s5a.jpg, 77000925-s5b.jpg; sheet in judge-nm1-re/)
with stage-3 view 77000925-s3a.jpg for regression, and compared against
nomination Section 7 text and Photos PDF pages viewed (or
not-digitized placeholder where noted). Wall material judged from
embedded texture colour. Pass bar: mean>=3.5, no category<3,
footprint>=3. Categories: massing/roof, openings/bays, features,
materials/color, footprint fit.

Re-judge scores: 3.0/3.5/3.0/3.5/2.5 = 3.1
Verdict: HELD
Largest discrepancy: Clock tower/spire remains a squat cap, not the tall square tower with octagonal stage and steep steeple
footprintProblem: merged

### Re-judge critique

Portico pediment on heavier columns, dentils, eight dark arched windows per floor, dormers, steps, red-brick/silver roof and fenestrated addition improve on stage 3 versus Photo 1. Regression: tower silhouette—the landmark detail—still fails, balcony/dentil frieze weak and footprint merges historic block plus addition.

## Re-judge (stage 6)
Tall square clock tower with octagonal stage, clock and steep spire now reads as the landmark in Photo 1, with portico, dentils, balcony and eight arched windows per floor. Addition remains blank-ish and footprint merges historic block plus addition, capping the verdict.
Re-judge scores: 3.5/3.5/3.5/3.5/2.5 = 3.3
Verdict: HELD
Largest discrepancy: Merged addition footprint caps an otherwise improved courthouse
footprintProblem: merged
