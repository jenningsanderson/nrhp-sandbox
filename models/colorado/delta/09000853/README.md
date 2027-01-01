---
nrhp_ref: 09000853
name: Hotchkiss Methodist Episcopal Church
state: colorado
county: delta
city: Hotchkiss
address: 285 N. 2nd St.
gers_id: c43de600-0247-4563-8740-19698d91e05e
overture_version: 4
status: finished
held_reason: null
lon: -107.71911688750001
lat: 38.8005248
eave_height_m: 7.4
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000853.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09000853.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09000853
sculpt: sculpt.py
anchor:
  lon: -107.71911688750001
  lat: 38.8005248
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000008ecc5ab07ee5ac06aa4a5f27666434044a852b307ee5ac006ff113c74664340bce7c07204ee5ac07d49192774664340b6cbc86a04ee5ac0220c4d237766434045f9ddcf04ee5ac0e14ad12577664340c25fddc204ee5ac0de944d147c6643406853bf1c07ee5ac0550d67237c6643407fac962a07ee5ac016a64aef7666434008ecc5ab07ee5ac06aa4a5f276664340
  bbox:
  - -107.71922
  - 38.8004197
  - -107.7190196
  - 38.8006634
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 5.0
  footprint_fit: 5.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 09000853 — Hotchkiss Methodist Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read (65pp, photos embedded in Text; Photos endpoint placeholder))

West-facing two-story cross-gabled church 84 ft long × 50 ft greatest width, raised basement/tall main floor, basaltic rubble stone grey-black, concrete quoins at corners/tower, concrete stringcourse between basement/main floor. Prominent two-and-a-half-story bell tower over narthex: round-arch double entry, louvered vents, paired round-arch belfry openings, stone parapets at corners. Side-gabled roof overhanging eaves sculptured rafters.

## Match decision

Score 39.8 at 0.2 m; footprint dimensions match text. Close rivals (35.6/34.9) are smaller sub-footprints, rejected by size.
Chosen GERS `c43de600-0247-4563-8740-19698d91e05e` v4, score 39.8, dist 0.2 m,
area 380 m², sources Microsoft ML Buildings, Overture height 5.457640647888184.
Anchor = footprint ring vertex-mean (-107.71911688750001, 38.8005248), never the NRHP point [-107.71901700199999, 38.800508240000056].

## Model / stages / palette / heights

1. Massing: footprint-rooted 25.6×15.2 m block (u at 89.1°, front N), cross-gable stone nave + west bell tower.
2. Openings/features: round-arch entry/belfry, tall main + basement windows.
3. Refinement: quoins/stringcourse bands, tower parapets.

Heights eave 7.4 m / total 11.2 m — Eave 7.4m/total 11.2m ridge, tower 14m features; Overture 5.46m low.
Gaps/inference: Choir/coal extensions simplified. Mapillary not used.

## Judge reviews

# Independent judge — delta/09000853

Judge did not sculpt this building. Compared candidate.gltf render (pipeline/render_gltf_png.py) against README Section 7 evidence and NPS photos cache where available.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 4/4/4/4/5 = 4.20
Verdict: PASS
Largest discrepancy: Cross-gabled plan and choir/coal extensions simplified; tower parapets/quoins coarse.
footprintProblem: none
Pass bar: mean>=3.5, no category<3, footprint>=3.
