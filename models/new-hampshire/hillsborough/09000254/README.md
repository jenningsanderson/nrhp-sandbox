---
nrhp_ref: 09000254
name: Wilton Town Hall
state: new-hampshire
county: hillsborough
city: Wilton
address: 42 Main St.
gers_id: 007659ff-e2d5-4b3c-b593-fe4117f54cd1
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity_held (hillsborough-1): assumptive fragmented footprint,
  two strips 171.9+99.5m2 joined by invented narrow link, no defensible single footprint,
  footprint fit 2 (JUDGE stage-5 re-judge)'
lon: -71.73797744999999
lat: 42.84443137
eave_height_m: 10.0
total_height_m: 20.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000254.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09000254.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09000254
sculpt: sculpt.py
anchor:
  lon: -71.73797744999999
  lat: 42.84443137
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000538fd9fe3aef51c00deebdae156c45402425e2523aef51c0fd385096106c45403baccb843aef51c01b800d88106c45408949134a3aef51c0f8dd74cb0e6c454013d731ae38ef51c0c9e30e400f6c4540f4a3e19439ef51c0fb3a1515166c4540538fd9fe3aef51c00deebdae156c4540
  bbox:
  - -71.7381382
  - 42.8442015
  - -71.7378345
  - 42.844705
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; identity_held (hillsborough-1): assumptive fragmented
    footprint, two strips 171.9+99.5m2 joined by invented narrow link, no defensible
    single footprint, footprint fit 2 (JUDGE stage-5 re-judge)'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 09000254 — Wilton Town Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence

NPS Text (photos embedded, viewed): 1883-84 Queen Anne town hall, rusticated Milford granite basement exposed W/S/N, common-face brick, complex gable roof hipped N/S ends slate, paneled brick chimneys, square clock tower horizontal boards standing-seam cushion roof near north end, semicircular/arched windows, Maple St (east) entrance in 2-story hip projection at tower base with pressed-brick arch, library hip projection north of entrance, auditorium south with large semicircular gable-topped windows E/W.

## Match decision

assumptive fragmented: top 007659ff score31.5 dist8.5 area171.9 (south strip) + a7d7f40d score28.2 dist11.8 area99.5 (north/tower strip) align on same N-S axis between Main/Maple, modelled continuous; REJECTED eb51b574 east across Maple (218m2) and d3376a14 north separate building. Anchor = footprint ring vertex-mean (-71.73797744999999, 42.84443137), never the NRHP point [-71.73794718899995, 42.844493700000044].
Primary GERS `007659ff-e2d5-4b3c-b593-fe4117f54cd1` v4, score 31.5, dist 8.5 m, area 171.9 m².

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s)/tower/roof form per evidence (u at 90°).
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/steps, tower/spire detail as documented; lettering not modelled.

Heights eave 10.0 m / total 20.0 m from story count and photo proportion.
Gaps/inference are flagged in held_reason and evidence above; unseen elevations follow the documented rhythm.
5. Stage-5 fix (judge HELD 2.80, fragment): massing shrunk to the two footprint strips (south auditorium block and offset north block, both hipped ends) joined by a narrow lower link instead of a continuous ~56x10m block; tall square board-clad clock tower with cushion roof, clock discs on four faces, raised near the north end; five chimneys reduced to two paneled. Total height 20.0m. Regression/detail check: render viewed, arched auditorium bays regular. Identity remains assumptive-fragmented; awaiting re-judge.

## Judge reviews

# Judge review — 09000254 Wilton Town Hall
Judge agent: 99c0f58b-31e5-4407-a48d-296bf80c8941
Final scores: 2/3/3/4/2 = 2.80
Verdict: HELD
Largest discrepancy: Model is ~56m long x 10m wide, far larger than the two narrow fragmented strips (271m2 total); shrink massing to the strip outlines and raise the square clock tower with its cushion roof.
footprintProblem: fragment
Continuous block invents floor area between/around the south and north/tower strips, so footprint fit fails despite plausible axis between Main and Maple.
Gable roof lacks documented hipped north/south ends; tower reads as a squat pyramid cap, not a tall square board-clad clock tower near the north end.
Arched auditorium windows, granite basement band, brick/slate palette and Maple St projections are present in principle.
Five chimneys are over-regularised along the ridge versus paneled chimneys in photos; verify count/positions.
Identity remains assumptive-fragmented; rejected east/north neighbours were correctly excluded.

## Re-judge after stage 5
Re-judge scores: 3/3/4/4/2 = 3.20
Verdict: HELD
Largest discrepancy: Identity/footprint remains assumptive-fragmented (two strips, 271 m2 total, joined by an invented narrow link); obtain a defensible single footprint or document the strip join.
footprintProblem: fragment
Improvement vs prior 2.80: continuous ~56x10 m block replaced by south auditorium and offset north blocks with hipped ends, tall square board-clad clock tower with cushion roof and clock discs near the north end, five chimneys reduced to two paneled.
Regression check vs stage 3: arched auditorium bays regular, granite basement/brick/slate palette retained, tower silhouette corrected from squat pyramid cap; model span still ~53.8 m across the strips.
Held on footprint fit <3 despite the corrected tower/roof silhouette.
