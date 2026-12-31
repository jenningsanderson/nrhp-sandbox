---
nrhp_ref: '87002563'
name: Cross, T. D., House
state: arizona
county: graham
city: Safford
address: 918 First Ave.
gers_id: 48ae359a-e245-4a3d-a9c5-188fb19685b8
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -109.70791512
lat: 32.82962662
eave_height_m: 3.4
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002563.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002563.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002563
sculpt: sculpt.py
anchor:
  lon: -109.70791512
  lat: 32.82962662
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000049ff81284e6d5bc0ec6cc83f336a4040ef096d94506d5bc0aaab4c42336a404018891a96506d5bc01e311fb52e6a4040259ccc2e4e6d5bc05ff29ab22e6a40405b3c612e4e6d5bc0cad067f62f6a404056dee9294d6d5bc0351191f52f6a40408b7e7e294d6d5bc0e69b23e1316a4040145fed284e6d5bc07b5bfae1316a404049ff81284e6d5bc0ec6cc83f336a4040
  bbox:
  - -109.7080436
  - 32.8295501
  - -109.7078346
  - 32.8296893
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: d44a6203-e6d6-4d74-bece-5fa9bde325aa
  judge_agent: 4ed2db9d-40f5-4327-9caa-6b3abcc2f9c2
  fix_agent: 06ce13d5-a08c-4f0a-98dd-c65bfccd565b
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87002563 — Cross, T. D., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied; awaiting re-judge (stage-3 judge HELD, see JUDGE.md).

## Evidence

1910 Queen Anne brick 30x30ft, gable with cross gable wood shingle, 1/1 windows in pairs on gable ends, single-light door with transom, brick belt course/keystone voussoirs, decorative shingles in gable; form+photo viewed (Text not digitized). Mapillary not used — NPS form/photos sufficient (or labelled not-digitized above).

## Match decision

Chosen GERS `48ae359a-e245-4a3d-a9c5-188fb19685b8` v2, score 50.0, dist 8.3 m,
area 248.8 m², name 'T. D. Cross House', sources OpenStreetMap, Microsoft ML Buildings.
footprint larger than form dims (rear wood-frame addition)
Anchor = footprint ring vertex-mean (-109.70791512, 32.82962662), never the NRHP point
(-109.70796126499994, 32.829475169000034).

## Model / stages / palette / heights

1. Massing: footprint-rooted 19.7×15.6 m block on footprint axes (u at -1.1°),
   gable_v roof, eave 3.4 m / total 6.2 m.
2. Openings/features: 3-bay front rhythm, 1 floor(s), central door,
   side/rear windows following documented rhythm (unseen elevations inferred).
3. Refinement: porch/portico/arcade/false-front as documented (none),
   1 chimney(s), cornice band, crossgable; lettering not modelled.
5. Fix round (stage-5): shrunk to 30x30 ft main block + low rear addition; tall front gable, perpendicular cross gable, paired windows, belt course, gable vent. Modelled block 9.1x9.1 m centred on footprint bbox centre; openings/porch on modelled walls. Regression check vs stage-3: no added complexity without evidence; unevidenced chimneys/dormers/signage removed where noted.

Palette wall [0.6, 0.36, 0.28, 1] / roof [0.42, 0.36, 0.3, 1], texture brick, from form material + B/W photo
tone (colour inferred where photo is monochrome — flagged gap).

## Judge reviews

# Judge — 87002563 Cross, T. D., House (Arizona tranche az1-1, Graham)

Independent judge (did not sculpt). Evidence: nomination Text/Photos from cache-az1-1
(form+photo for Safford MRA refs; Section 7 text where digitized), README evidence/match
summary, and render of candidate.gltf via pipeline/render_gltf_png.py. Note: that renderer
ignores the wall base-colour texture, so materials are judged from the README palette/
texture and form material, not the render's default tan walls. Pass bar: mean>=3.5,
none<3, footprint>=3. Categories: massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 2/2/2/3/2 = 2.20
Verdict: HELD
Largest discrepancy: 19.7x15.6 m squat hip-reading mass for a 30x30 ft cross-gabled house (footprint 248.8 m2 incl. rear addition, rectangle/footprint = 1.24)
footprintProblem: too-big

Evidence: 1910 Queen Anne brick, gable with cross gable, paired 1/1 windows on gable ends, belt course/keystone voussoirs, decorative gable shingles; photo shows tall gable ends and chimney. Render eave is low, cross gable does not read, openings sparse, belt course/gable detail absent. Brick palette plausible. Detail: raise gable ends, pair windows, add chimney emphasis; do not roof over the rear addition as main mass.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix). Evidence: prior JUDGE.md, README, cache-az1-1
nomination form/photo sheets, render of candidate.gltf (= rounds/stage-5.gltf, verified
identical) via pipeline/render_gltf_png.py vs rounds/stage-3.gltf. Renderer ignores wall
base-colour texture, so materials judged from README palette/texture + form material.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3/2/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: rear addition roof geometry is messy and paired windows/belt course are token; main block centred inside a footprint including the addition
footprintProblem: too-big

Tall front and perpendicular cross gables now read at documented 30x30 ft, a clear gain over the squat hip. Openings sparse, decorative gable shingles/keystones absent; brick palette plausible.
Regression check vs stage-3: detached/floating posts and oversized bbox massing are
removed and no unevidenced dormers/signage/statue-vs-spire complexity was added;
window regularity is not worse than stage-3, though several openings remain sparse or
oversized as noted. Silhouette details (chimneys, dormers, vents, signage, porch roofs)
were checked against the nomination summary/photo; token or far-elevation-only features
were not credited as readable.
