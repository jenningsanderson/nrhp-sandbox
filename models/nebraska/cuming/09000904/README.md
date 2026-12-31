---
nrhp_ref: 09000904
name: West Point City Auditorium
state: nebraska
county: cuming
city: West Point
address: 237 N. Main St.
gers_id: c496c7cf-194c-4503-b558-3b90c04f5bf9
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -96.71247417
lat: 41.84188472
eave_height_m: 9.5
total_height_m: 15.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000904.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09000904.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09000904
sculpt: sculpt.py
anchor:
  lon: -96.71247417
  lat: 41.84188472
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ef022505962d58c06b9505b8c5eb44401b86ea419c2d58c065be28e6c5eb4440451ca1559c2d58c0dfaa460ac0eb44404e397018962d58c050c24cdbbfeb4440ef022505962d58c06b9505b8c5eb4440
  bbox:
  - -96.7126669
  - 41.8417925
  - -96.7122815
  - 41.8419769
publishable: false
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: a4c4f479-d114-4831-94ff-11531fc3cd57
  judge_agent: 83dfc71f-0236-4fa3-b4ce-aeb8d8f1d7e1
  fix_agent: c897f948-edaa-41f5-9711-25568de17a12
  rejudge_agent: 40be9ec9-1ef6-4ac0-89da-0276ee954ed3
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 09000904 — West Point City Auditorium

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: judge HELD (see JUDGE.md); stage-5 fix applied, awaiting re-judge.

5. Fix round: Judge HELD 3/3/3/3/3=3.0, largest discrepancy: rear fly-loft tower buried at 12.4 m. Stage-5 fix: metal-clad fly-loft tower raised to 15.0 m (cap 15.2 m, well above 11.9 m ridge, ~40 ft tower per Section 7) and widened, sheeting seams on west face; marquee canopy/sign enlarged; stone diamond modelled as a true diamond (was disc).

## Evidence (Section 7 read; Photos PDF viewed)

1911 two-and-half-story Commercial/Tudor Revival auditorium, approx 120x60 ft, east Main St facade 3 bays, dark pressed brick, light-brick pilasters with white stone capitals, pediment parapet with stone diamond+corbelling, castellated side parapets, glass-block balcony infill, chrome marquee, gable main section raised-ridge metal roof, 4-bay sides arched openings, rear fly-loft tower metal-clad approx 40 ft, brick chimney. Photos 1,3,4 in Text PDF viewed (Photos PDF not digitized).

## Match decision

Chosen c496c7cf score107.6 point-in dist0 area628.5 bbox32.0x20.4m name 'West Point Community Theatre'; nomination 120x60ft (36.6x18.3m), ML footprint somewhat short/wide, identity confident.
Chosen GERS `c496c7cf-194c-4503-b558-3b90c04f5bf9` v2, score 107.6, dist 0.0 m,
area 628.5 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-96.71247417, 41.84188472), never the NRHP point
(-96.71244252399998, 41.841862105000075).

## Model / stages / palette / heights

1. Massing: footprint-rooted 32.0×20.4 m frame (u east, v north), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, dormers/chimneys/porch/signage as documented; lettering not modelled.

Heights eave 9.5 m / total 15.2 m from nomination form, story count and
photo proportion (see sculpt.py SPEC note). Palette WALL [0.42, 0.24, 0.2, 1], ROOF [0.62, 0.63, 0.62, 1],
ACCENT [0.84, 0.82, 0.76, 1], texture brick, from evidence/photo tones.
Gaps/inference are flagged in held_reason and match decision above; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient
(or, for 09000904, photos embedded in the Text PDF; Photos PDF not digitized).

## Judge reviews

# Judge — 09000904 West Point City Auditorium (independent judge ne1-1, did not sculpt)

Scores: 3/3/3/3/3 = 3.0
Verdict: HELD
Largest discrepancy: the rear fly-loft tower is buried — modelled only to the 12.4 m total, barely above the 11.9 m gable ridge, whereas the photos show a tall metal-clad tower rising well above the rear roofline.
footprintProblem: wrong-shape

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5).
Evidence compared: nomination Section 7 (approx. 120 ft along Anna Stalp Ave x 60 ft east Main St facade, three-bay east facade, light pilasters, pediment parapet with stone diamond, glass-block balcony infill, raised-ridge metal roof, rear fly-loft tower) and photos embedded in the Text PDF (Photos PDF not digitized), including Photo 4 rear view, from cache-ne1-1, against a fresh render of candidate.gltf. Materials scored from palette/texture (dark pressed brick, light accent, grey metal roof); render wall tint is a texture-default artifact.

Critique: Identity is confident (point-in-footprint, named West Point Community Theatre, score 107.6), and the east facade programme is present: three bays with triple windows, glass-block centre, pilasters with capitals, pediment parapet, castellations, marquee, side arched openings, rear chimney strip. But the footprint is short and wide against the nomination (32.0x20.4 m vs 36.6x18.3 m), the gable roof renders as one dominant slope swallowing the false-front, the marquee is small and low, the stone diamond is a disc approximation, and side windows read sparse/small in the render. The fly loft — the building's rear silhouette — is the largest miss.

Regression/detail check: bay rhythm regular, no overlapping openings; pediment/diamond/castellation details present but simplified; marquee sign block is blank (lettering correctly not invented); chimney strip matches the rear photo.
Fix direction: raise and widen the fly-loft tower above the ridge as photographed, enlarge the marquee, and make the diamond a diamond.

## Re-judge (independent, did not sculpt/fix; stage-5)

Final scores: 4/3/3/3/3 = 3.2
Verdict: HELD
Largest discrepancy: footprint remains short/wide vs nomination (32.0x20.4 m vs 120x60 ft) and the dominant gable slope still swallows the east false-front/pediment parapet, with sparse side openings.
footprintProblem: wrong-shape

Regression/detail check vs stage-3: fly-loft tower now rises to 15.0-15.2 m well above the 11.9 m ridge as in rear photo, marquee enlarged, stone diamond is a true diamond; bay rhythm regular, blank sign lettering not invented, chimney strip retained. No complexity regression, but mean remains below pass bar.
