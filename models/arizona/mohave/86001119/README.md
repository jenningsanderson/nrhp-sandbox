---
nrhp_ref: '86001119'
name: Dennis, Foster S., House
state: arizona
county: mohave
city: Kingman
address: Second and Park
gers_id: ac0a9f96-37d8-4aa7-bdc3-1566e4db7f34
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.05677697
lat: 35.1872947
eave_height_m: 4.1
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001119.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001119.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001119
sculpt: sculpt.py
anchor:
  lon: -114.05677697
  lat: 35.1872947
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000a2b60da3a0835cc0f9eb5fa3f697414084413e8da0835cc033f8a00cfa9741405a01744ea2835cc021e9d32afa974140a7e3d649a2835cc0af8916eafa974140e88711c2a3835cc020fd4003fb974140b81a7edca3835cc05850bddaf6974140a2b60da3a0835cc0f9eb5fa3f6974140
  bbox:
  - -114.0568763
  - 35.1872143
  - -114.0566743
  - 35.1873478
publishable: false
footprint_problem: none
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

# 86001119 — Dennis, Foster S., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting re-judge after stage-5 fix (judge HELD at stage 3; see JUDGE.md).

## Evidence

1889 Queen Anne Cottage adobe house 45x55ft 1 story, plaster+various shingles decorative shingles, steep gable corrugated-metal roof open jerkinheads on gable ends, discrete rectangular windows (boarded 1984), entry through enclosed wood-frame porch single 1-lite/3-panel door, rock foundation, c.1916 frame additions south+west. Form+photo read/viewed.

## Match decision

Chosen GERS `ac0a9f96-37d8-4aa7-bdc3-1566e4db7f34` v4, score 90.0, dist 0.0 m,
area 227.0 m², sources Microsoft ML Buildings.
Point-in-footprint score90 dist0 area227m2 (45x55ft=230m2); margin 76.8.
Anchor = footprint ring vertex-mean (-114.05677697, 35.18729470), never the NRHP point
(-114.05670389999995, 35.18723395500007). Identity confidence: defensible (point-in/name/score).

## Model / stages / palette / heights

1. Massing: footprint-rooted 17.9×14.0 m block on footprint axes (u at -2.3°,
   front at +v unless noted), roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence, on modelled walls.
3. Refinement: documented porch/arcade/dormer/chimney/cornice/signage-band features
   as in sculpt.py stage-3 comments; lettering not modelled.

5. Fix round (stage 5, addressing judge largest discrepancy): odd jerkinhead slivers replaced by clipped hip caps at both gable ends, decorative shingle bands on gable ends and upper walls, rock foundation, south addition delineated. Regression check vs stage 3: openings kept on modelled walls, no unevidenced complexity added; identity/footprint flags above unchanged where noted.

Heights eave 4.1 m / total 7.4 m from form stories + photo proportion.
Palette wall [0.62, 0.56, 0.48, 1] / roof [0.55, 0.54, 0.52, 1] / accent [0.34, 0.29, 0.24, 1], texture clapboard, from evidence materials.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
the documented rhythm. Mapillary not used — NPS text/photos/form were sufficient
(or, where noted, text-only with photos not digitized).

## Judge reviews

# Judge — 86001119 Dennis, Foster S., House (Mohave County, az3-2)

Independent judge (did not sculpt this model). Evidence: nomination text/form + photos in cache-az3-2 (text-only/not-digitized where README notes it), candidate.gltf render via pipeline/render_gltf_png.py, sculpt.py feature code.
Scores order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: open jerkinheads and decorative shinglework are suggested by odd roof planes, not resolved
footprintProblem: none

## Critique
Point-in footprint area matches 45x55 ft almost exactly; steep gable, enclosed porch and chimney present. Queen Anne cottage character (jerkinhead silhouette, plaster/shingle variety, rock foundation, south/west additions) is weak and roof geometry looks regressed/complicated without evidence gain.

## Regression / detail check
Window/opening regularity checked in render and code: no irregular overlapping window regression beyond generic sparse rhythm noted above. Silhouette details checked against evidence (roof form, dormers, chimneys, porch/turret/canopy/portico as applicable; no statue-vs-spire or signage-lettering issue — lettering not modelled, acceptable at this scale). Complexity present is evidence-based; main defects are simplification/identity/footprint as scored, not added ornament.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt or fix this model). Evidence: nomination text/form + photos in cache-az3-2, prior JUDGE.md + README, candidate.gltf (= rounds/stage-5.gltf, hash-checked) rendered via pipeline/render_gltf_png.py vs rounds/stage-3.gltf, sculpt.py stage-5 code. Scores order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: clipped jerkinhead caps render as protruding wing slabs; Queen Anne shingle/plaster variety still weak
footprintProblem: none

### Critique
Odd jerkinhead slivers replaced by clipped hip caps, decorative shingle bands on gable ends/upper walls, rock foundation and delineated south addition address the prior critique in intent, and point-in footprint area matches 45x55 ft. In render the caps and bands complicate the steep-gable silhouette without resolving jerkinheads/open eaves convincingly.

### Regression / detail check
Vs stage-3: silhouette regression—caps read as wings, shingle bands as stripes. Windows regular; chimney/enclosed porch retained, no signage/statue issue.
