---
nrhp_ref: '97000474'
name: Durrett--Jarratt House
state: north-carolina
county: yadkin
city: Enon
address: 0.35 mi. SW of jct. of NC 1605 and NC 1569
gers_id: 8131bd5e-d46a-41e0-b811-7f3d64f03fce
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -80.49956996
lat: 36.11897847
eave_height_m: 6.2
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000474.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000474.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000474
  nc_hpo_nomination: https://files.nc.gov/historic-preservation/nr/YD0073.pdf
sculpt: sculpt.py
anchor:
  lon: -80.49956996
  lat: 36.11897847
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000bb343454fb1f54c058d647f13b0f42403e16ecd0fa1f54c0b946150f390f4240e61b7684f81f54c0ad7eb61f3a0f4240c88f9d5cf81f54c0482f0f3e390f424046860b2ff71f54c05f2926ca390f42408dbfa37cf71f54c0b24f5b7e3b0f424093793fc9f81f54c0b89c01e43a0f4240b04a3327f91f54c06a55a6f33c0f4240bb343454fb1f54c058d647f13b0f4240
  bbox:
  - -80.4997149
  - 36.1189288
  - -80.4994619
  - 36.1190476
publishable: false
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 2.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 8243f029-3be0-44d7-8209-f03ef0cb9e83 S1
  judge_agent: f952a8a4-8230-4f17-b189-5644d676edf5 J1 independent (did not sculpt)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 97000474 — Durrett--Jarratt House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

NPS Text/Photos PDFs are not-digitized placeholders. Substitute: NC HPO nomination text read, Section 7 (YD0073). Ca.1820 two-story four-bay Federal frame house, molded weatherboard, gable asphalt roof, brick foundation, single east-end and paired west-end brick chimneys, identical north/south facades (two center doors flanked by 9/9 sash, four 9/6 above), full-length shed south porch on square posts, one-story dining/kitchen additions west. No photos viewed; Mapillary not used.

## Match decision

Chosen GERS score 40.0, dist 0.0 m, area 168.7 m2, margin 40.0. ML footprint blob covers main block, south porch and west additions; modelled in those parts, commissary outbuilding not modelled.
Anchor = footprint ring vertex-mean (-80.49956996, 36.11897847), never the NRHP point [-80.49952835599998, 36.118935313000065].

## Model / stages / palette / heights

1. Massing: main two-story gable block (u 8deg), south porch slab, two one-story west gable additions. 2. Openings: four-bay north/south rhythm, east-end sash/attic light, addition sash. 3. Refinement: porch posts, three main chimneys + addition chimney, cornice/foundation bands. Palette cream weatherboard, grey asphalt. Heights inferred; addition subdivision within footprint is inference.

Gaps/inference are flagged in held_reason and above; unseen elevations follow
the documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 97000474 Durrett--Jarratt House (independent judge J1, NC tranche-3)

Scores: 3/3/2.5/2.5/2.5 = 2.7
Verdict: HELD
Largest discrepancy: The modelled house is shifted north against its own footprint — main block north wall at v=4.2 m and NE corner overhang the ML blob (whose east end reaches only v~1.6 m), while the blob's northern lobe (to v~7.7 m) is left empty; the west additions are likewise approximated inside, not fitted to, the blob.
footprintProblem: wrong-shape

Evidence: NPS Text/Photos are not-digitized placeholders; judged against substitute NC HPO nomination text (YD0073), Section 7, no photos. Section 7 is detailed on facades/chimneys/porch/additions, so those scores are firm; heights, addition sizes and wall colour are inference.

Critique (massing/roof, openings/bays, features, materials/color, footprint fit):
- Massing/roof 3: two-story four-bay gable main block, full-length south porch and two one-story west gable additions in the right sequence. Porch roof is a flat slab, not the documented shed roof; addition lengths/depths (6.0 m dining, 5.3 m kitchen) are invented subdivisions of the blob; eave 6.2 m/ridge 8.6 m inferred.
- Openings/bays 3: identical north/south facades correctly have two centre doors flanked by first-story sash and four second-story sash. But the east end has one centred attic window placed directly behind the east chimney where Section 7 describes six-light attic windows flanking the chimney (two); the west end's single six-light attic window and the shed-roofed service room between the paired west chimneys are missing; first-story louvered shutters, four-light door transoms and molded surrounds absent.
- Features 2.5: chimney count is right (single east, pair west, dining-room west gable-end) and porch has square posts, but all chimneys use the cream wall material instead of brick, the cellar shed entrance on the east end is omitted, and the kitchen's rear shed rooms are absent.
- Materials/color 2.5: molded weatherboard (clapboard texture) and grey asphalt gable roof are right in kind, cream wall colour is undocumented, brick chimneys rendered cream and the brick foundation rendered near-black accent — both documented materials shown in wrong colours.
- Footprint fit 2.5: identity is defensible (score 40.0, dist 0.0 m, sole candidate, blob covers house+porch+additions), but geometry does not fit the blob (see largest discrepancy); commissary/well-house outbuildings correctly not modelled, yet the blob's north lobe suggests part of the modelled mass belongs further north/west.

Regression/detail check: stage-3 adds posts/chimneys/bands without irregular complexity; facade windows are regular and symmetric as documented, no overlapping shapes. Silhouette: three main chimneys + addition chimney present (correct count, wrong colour), no dormers/signage/spire invented — correct; flat porch slab and centred east attic window behind the chimney are the silhouette/detail faults. Render viewed; colours judged from sculpt.py.
