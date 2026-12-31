---
nrhp_ref: 100005161
name: Faulkner & Colony Woolen Mill
state: new-hampshire
county: cheshire
city: Keene
address: 222 West St.
gers_id: 6196e852-1bc6-431d-8a94-6e2214fde293
overture_version: 2
status: held
lon: -72.28681872222222
lat: 42.93196614074074
eave_height_m: 13.0
total_height_m: 15.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005161.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005161.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005161
sculpt: sculpt.py
anchor:
  lon: -72.28681872222222
  lat: 42.93196614074074
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001c0000008654f602581252c0d4e308635577454048bab07f681252c0ab7e00ad54774540c509a760681252c0aec4f29d4e77454050ebec1a631252c0cc67d4d74e7745408c907010631252c06ead8acb4c774540635c16b8611252c05066cdd94c7745400426cba4611252c0f283a91c497745405f97e13f5d1252c040ab274e497745403b1d23345d1252c0359314fd4677454094be10725e1252c0b3e8425145774540f4531c075e1252c0adfdf8a64477454053ecc3d55c1252c079f06ec042774540608374675c1252c0f6871c1142774540cc2b3295591252c0362383dc457745407328e89b591252c0053d8a2947774540d938acba581252c0ff379b334777454074e904d9571252c0f932ac3d47774540eb1c03b2571252c0da0418963f77454023e9e456521252c02127a7d13f7745405fea8c94521252c00f35c0bb4b7745405083b3a5581252c08c56a4784b774540976027ab581252c0560f98874c77454068525447581252c079b768b74c774540bb67b85c581252c077bf65a9507745405930f147511252c071169bfb50774540ad45555d511252c0bd1704fb54774540d30847da571252c06abd84af547745408654f602581252c0d4e3086355774540
  bbox:
  - -72.2876281
  - 42.931628
  - -72.286211
  - 42.9322933
publishable: false
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100005161 — Faulkner & Colony Woolen Mill

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate). Status held, awaiting
independent judge; no judge scores claimed.

## Evidence (read/seen)

NPS Text+Photos NOT digitized (placeholder PNG in cache). Web evidence read: Faulkner & Colony Woolen Mill, main brick mill 1838 enlarged 1859 (120x42ft, four stories+attic in 1885 gazetteer, dye/picker/store houses), later 3-story then +2-story additions, massive brick structure with giant smokestack lettered F&C, Colony Mill Marketplace/apartments conversion. Footprint named Colony Mill.

## Match decision

Top candidate 6196e852 score104.5 dist0 point-in-footprint name Colony Mill area4545m2; Silk Mill 238m rejected. Complex footprint modelled as main mill + lower east/south additions inside outline; stack position approximate. Identity: confident (point-in-footprint + name). Chosen GERS `6196e852-1bc6-431d-8a94-6e2214fde293` v2,
score 104.5, dist 0.0 m, area 4544.7 m², sources
OpenStreetMap, Microsoft ML Buildings. Anchor = footprint ring vertex-mean
(-72.2868187, 42.9319661), never the NRHP point
(-72.28677419399997, 42.93213880900004).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on u axis at 0° from east, roof
   forms per evidence above.
2. Openings/features: bay rhythm, doors and windows per evidence; unseen
   elevations follow the documented rhythm.
3. Refinement: cornices/bands, chimneys, porch/portico/tower/steps as
   documented; lettering not modelled.

Heights eave 13.0 m / total 15.5 m. Eave 13.0m/total 15.5m roof from four-story mill form; smokestack modelled to 27m, excluded from total_height roof note.

Stage 5 (fix, = candidate): refit/differentiated inside 115x73m complex -- main mill at 120x42ft NW with 12x4 arched bays and stair tower, central connector, east 3-story addition with +2-story setback (rectangular sash), low SE dye/picker and SW store-house/south-central blocks (sparse rectangular sash), stack moved to central/SE junction with lettering band (letters not modelled). Nomination still not digitized; proportions remain web-evidence based.

## Judge reviews

# Judge review — 100005161 Faulkner & Colony Woolen Mill
Judge agent: separate judge (df83f92b-be6f-4e93-af26-228412b29af8)
Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Complex underfilled and generic: model spans ~104x52m inside a 115x73m, 4545m2 footprint with invented uniform arched windows — differentiate main mill/additions from real elevations.
footprintProblem: complex
Identity is confident (point-in-footprint, named Colony Mill) and brick massing with a tall smokestack captures the mill at map scale.
Nomination is not digitized, so the 18-bay x 4-story arched rhythm, stair tower and stack position are unverified inventions, not evidence.
East/south additions are plain gable/shed bars; dye/picker/store-house differentiation and F&C stack lettering are absent.
No photo comparison was possible from the cache; scores are capped by evidence, not just geometry.

## Re-judge after stage 5
Re-judge scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Zone proportions remain invented — nomination not digitized, so main-mill/addition/dye-picker/store-house placement, stair tower and stack position are unverified against real elevations.
footprintProblem: complex
Improvement vs prior 3.00: refit spans ~112x68m of the 115x73m complex, main mill at gazetteer 120x42ft with 12x4 arched bays, east addition/setback and low blocks differentiated with rectangular sash; window rhythms stay regular.
Differentiation is plausible form, not evidence; F&C lettering is only a pale band and scores stay capped by the missing nomination.
