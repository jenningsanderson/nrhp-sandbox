---
nrhp_ref: 82000171
name: Chee Kung Tong Society Building
state: hawaii
county: Maui
city: Wailuku
address: 2151 Vineyard St.
gers_id: 5133b5bc-1425-4bac-9150-a9505a6acf06
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -156.5051985
lat: 20.89002575
eave_height_m: 6.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000171.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000171.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000171
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 4d5cc557-f12c-45ad-8e8c-c605b456397b
  judge_agent: 299ffd6b-792f-4772-b83b-1e747b93c15e
  fix_agent: 5ab634d2-e8c3-4ab4-9570-4a9b7abbecad
  rejudge_agent: 26c99013-fc25-406e-92f9-0e94482901b2
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -156.5051985
  lat: 20.89002575
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 01030000000100000005000000c6f7c5a52a9063c0abb2ef8ae0e3344067d5e76a2b9063c0293c6876dde3344079e750862a9063c0427bf5f1d0e33440d9092fc1299063c022fab5f5d3e33440c6f7c5a52a9063c0abb2ef8ae0e33440
  bbox:
  - -156.5053
  - 20.889907
  - -156.505097
  - 20.890145
publishable: false
---

# 82000171 - Chee Kung Tong Society Building

Bespoke `sculpt.py` (no arguments, writes `candidate.gltf`; final = stage 3,
judge later by separate agent). Rounds `rounds/stage-1.gltf`,
`stage-2.gltf`, `stage-3.gltf` (= candidate). Rendered `render.png` via
`pipeline/render_gltf_png.py`, compared with nomination photo. No generator,
no photo textures. Index/county README are coordinator's; not touched.

## Evidence
Section 7 (thematic resource) read; Photo p.1 front+side NE viewed. Details in sculpt.py docstring.

## Match decision
Nearest 5133b5bc accepted, 8.9m, 24.1x11.1m rectangle = 55x34ft main + trapezoid addition + verandahs.

## Stages
1 main+addition+intersecting gables; 2 two-level verandah posts/rails/openings; 3 architrave/lintel/fish-scale gables/brackets.

## Gaps / held flags
gate/trees not modelled; deteriorated at nomination. Eave 6.6 m, total 9.4 m.

## Stage 5 fix round (judge HELD 3.00)
Main gable now spans house only (ridge 8.55 m, total 8.6 m) with a
separate lower-pitched verandah shed roof and smaller entrance cross
gable over the door; solid red gable/roof planes and red windows
removed — red confined to thin fish-scale stripes on gable ends,
windows pale, lintel band pale; trapezoid cinderblock addition pale
with its own opening so it reads apart from the wood main block.
`rounds/stage-5.gltf` saved, render re-checked. FOOTPRINTS unchanged.

## Judge reviews

# JUDGE — 82000171 Chee Kung Tong Society Building

Independent judge (did not sculpt these models). Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3 (SKILL.md judge loop). Categories: massing/roof, openings/bays, features, materials/color, footprint fit.

Final scores: 3.0/3.0/3.0/2.5/3.5 = 3.00
Verdict: HELD
Largest discrepancy: Roof system reads as one steep pyramid/hip mass with a solid red cross-gable roof plane, not the shingled intersecting gables with fish-scale striped gable ends in Section 7/Photo p.1; red accent is misapplied to roof/windows instead of confined to gable shingle stripes and gate characters.

Independent judge (did not sculpt). Evidence: Section 7 thematic resource (two-story wood, ~55x34 ft, trapezoid cinderblock addition ~19x32x14 ft east, covered verandahs both floors, shingled intersecting gables, fish-scale gable ends in coloured stripes, scalloped architrave, chamfered posts, wheel/quatrefoil brackets, entrance gable carved bargeboard with curved ends, diamond first-floor balustrade, concrete gate) and Photo p.1 front+side. Render compared.
- Massing/roof 3.0: two-story block, two verandah levels and cross-gable intent present; roof pitch/volume too steep and addition is not legibly trapezoid cinderblock — it merges into main mass.
- Openings/bays 3.0: regular 5-bay front both floors and central door; verandah posts/rails present but rails are generic, not diamond-pattern first floor.
- Features 3.0: architrave/lintel bands, brackets and gable panels attempted; bargeboard curved ends, quatrefoil/wheel brackets and scalloping not legible; gate absent (outside footprint, noted).
- Materials/color 2.5: pale walls plausible, but saturated red windows/roof plane contradict B&W photo and text (striped fish-scale only); shingle roof too smooth/dark grey.
- Footprint fit 3.5: nearest 5133b5bc, 8.9 m, 24.1x11.1 m rectangle plausibly envelopes 55x34 ft main + addition + verandahs; length likely includes addition as claimed. Anchor unverified.
Regression/detail: stage-3 red gable panels/brackets add complexity without evidence-accurate form; window regularity retained, no irregular overlap.

## Re-judge (independent, stage-5 fix)
Re-judge scores: 3.0/3.0/3.0/3.5/3.5 = 3.30
Verdict: HELD
Largest discrepancy: Red now confined to thin fish-scale gable stripes and windows pale, main gable/verandah shed/entrance cross-gable separated in sculpt, but in render roof still reads as one oversized steep grey mass with fragmented/buried cross-gable planes over the verandah, stripes read as floating red bars, and trapezoid cinderblock addition is not legibly distinct; diamond balustrade/quatrefoil brackets/scalloping still not legible.
Regression check: No regression — solid red roof/windows removed, bay regularity retained, addition given own opening/pale tone; roof-volume/fragmentation defect persists. Footprint unchanged 3.5 (24.1x11.1 m envelope incl. addition+verandahs, anchor unverified). Mean <3.5, hence HELD.
