---
nrhp_ref: '87002568'
name: House at 611 Third Avenue
state: arizona
county: graham
city: Safford
address: 611 Third Ave.
gers_id: 84b9ed0d-e8ae-4abc-b840-5d38bdd9bc6b
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -109.70969614
lat: 32.83283695
eave_height_m: 3.4
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002568.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002568.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002568
sculpt: sculpt.py
anchor:
  lon: -109.70969614
  lat: 32.83283695
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000051cc8b5d6c6d5bc099ad06729a6a404015527e526d6d5bc02e6ddd729a6a4040e0b1e9526d6d5bc0d00eb8ae986a40408e8e50d86a6d5bc03b4fe1ad986a40408e8e50d86a6d5bc088765fdf986a4040644051346a6d5bc088765fdf986a40409ae0e5336a6d5bc08d89833a9b6a4040348b06df6a6d5bc08d89833a9b6a4040348b06df6a6d5bc0da684afc9b6a4040bd9987026c6d5bc06f2821fd9b6a4040bd9987026c6d5bc016116a2b9b6a4040876c205d6c6d5bc016116a2b9b6a404051cc8b5d6c6d5bc099ad06729a6a4040
  bbox:
  - -109.7097976
  - 32.8327844
  - -109.7096071
  - 32.8328854
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: d44a6203-e6d6-4d74-bece-5fa9bde325aa
  judge_agent: 4ed2db9d-40f5-4327-9caa-6b3abcc2f9c2
  fix_agent: 06ce13d5-a08c-4f0a-98dd-c65bfccd565b
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87002568 — House at 611 Third Avenue

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied; awaiting re-judge (stage-3 judge HELD, see JUDGE.md).

## Evidence

1900 Queen Anne adobe stucco 30x25ft, gable with cross gable asphalt shingle, plain boxed cornice, 2/2 windows in pairs, single-light door, small shed roof over corner entry, decorative vents/shingle pediment, central brick chimney; form+photo viewed (Text not digitized). Mapillary not used — NPS form/photos sufficient (or labelled not-digitized above).

## Match decision

Chosen GERS `84b9ed0d-e8ae-4abc-b840-5d38bdd9bc6b` v2, score 86.2, dist 18.8 m,
area 152.5 m², name 'House at 611 Third Avenue', sources OpenStreetMap, Microsoft ML Buildings.
nearest point-in candidate is Woman's Club (87002586) explicitly rejected; named footprint chosen
Anchor = footprint ring vertex-mean (-109.70969614, 32.83283695), never the NRHP point
(-109.70967219599999, 32.83305564200003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.0×11.6 m block on footprint axes (u at -1.8°),
   gable_v roof, eave 3.4 m / total 6.0 m.
2. Openings/features: 3-bay front rhythm, 1 floor(s), central door,
   side/rear windows following documented rhythm (unseen elevations inferred).
3. Refinement: porch/portico/arcade/false-front as documented (partial),
   1 chimney(s), cornice band, crossgable; lettering not modelled.
5. Fix round (stage-5): shrunk to 30x25 ft; steep front gable + perpendicular cross gable, paired 2/2 windows, shed roof over corner entry on one post, central chimney, gable vent. Modelled block 9.1x7.6 m centred on footprint bbox centre; openings/porch on modelled walls. Regression check vs stage-3: no added complexity without evidence; unevidenced chimneys/dormers/signage removed where noted.

Palette wall [0.78, 0.7, 0.58, 1] / roof [0.45, 0.4, 0.34, 1], texture stucco, from form material + B/W photo
tone (colour inferred where photo is monochrome — flagged gap).

## Judge reviews

# Judge — 87002568 House at 611 Third Avenue (Arizona tranche az1-1, Graham)

Independent judge (did not sculpt). Evidence: nomination Text/Photos from cache-az1-1
(form+photo for Safford MRA refs; Section 7 text where digitized), README evidence/match
summary, and render of candidate.gltf via pipeline/render_gltf_png.py. Note: that renderer
ignores the wall base-colour texture, so materials are judged from the README palette/
texture and form material, not the render's default tan walls. Pass bar: mean>=3.5,
none<3, footprint>=3. Categories: massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 2/2/2/3/2 = 2.20
Verdict: HELD
Largest discrepancy: steep front cross-gable in the photo is modelled as a low squat roof on an 18.0x11.6 m block (form 30x25 ft), with detached porch posts
footprintProblem: too-big

Evidence: 1900 Queen Anne adobe/stucco, gable with cross gable, paired 2/2 windows, shed roof over corner entry, decorative vents/shingle pediment, central brick chimney; nearest point-in candidate (Woman's Club) was explicitly rejected for this named footprint. Render loses the tall front gable and entry shed. Stucco palette plausible. Detail: chimney/vents/pediment not readable; footprint 152.5 m2 vs form c.70 m2.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix). Evidence: prior JUDGE.md, README, cache-az1-1
nomination form/photo sheets, render of candidate.gltf (= rounds/stage-5.gltf, verified
identical) via pipeline/render_gltf_png.py vs rounds/stage-3.gltf. Renderer ignores wall
base-colour texture, so materials judged from README palette/texture + form material.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 4/3/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: documented-size steep cross-gabled block sits centred inside a footprint roughly twice the form area (152.5 m2 vs c.70 m2)
footprintProblem: too-big

Steep front gable, perpendicular cross gable, paired windows, corner-entry shed on one post and central chimney are the strongest massing fix in the tranche. Footprint/placement mismatch alone keeps it below the bar; stucco palette plausible.
Regression check vs stage-3: detached/floating posts and oversized bbox massing are
removed and no unevidenced dormers/signage/statue-vs-spire complexity was added;
window regularity is not worse than stage-3, though several openings remain sparse or
oversized as noted. Silhouette details (chimneys, dormers, vents, signage, porch roofs)
were checked against the nomination summary/photo; token or far-elevation-only features
were not credited as readable.
