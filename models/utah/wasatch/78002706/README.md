---
nrhp_ref: 78002706
name: Heber Second Ward Meetinghouse
state: utah
county: wasatch
city: Heber City
address: 1st West and Center Sts.
gers_id: 83d3fbcd-9140-445d-91b3-af2a11e28c38
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.414952625
lat: 40.507430575
eave_height_m: 7.2
total_height_m: 11.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002706.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002706.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002706
anchor:
  lon: -111.414952625
  lat: 40.507430575
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000be2720378dda5bc022f54311f7404440c29668da8fda5bc0406a1327f7404440330a93f38fda5bc0a348ade6ef404440f9fab5508dda5bc01a93b4d1ef404440be2720378dda5bc022f54311f7404440
  bbox:
  - -111.4150361
  - 40.5073187
  - -111.4148691
  - 40.5075425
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
  sculptor_agent: 40626d05-e884-42ed-918c-f2e8b0f1f942
  judge_agent: c23d2adf-92e7-4567-a5da-f6f0908af743
  fix_agent: 01048e14-83c3-4b50-a308-2d0134e00b5a
  rejudge_agent: f8166957-c335-4805-9119-f15180410ae1
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78002706 — Heber Second Ward Meetinghouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF p.1 viewed (see Evidence). No Mapillary used;
NPS nomination evidence was sufficient.

## Evidence

1913-15 Heber Second Ward Meetinghouse, now Catholic church: English Gothic parish style, brick trimmed in stone, large square buttressed crenellated vestry tower with corbelled Gothic arches and doorway arch, deep eaves, hammer/collar-beam front gable, large Gothic stained-glass window on north gable, recessed Gothic chapel windows, recessed wall panels and buttresses, rectangle plan. Photos p.1 viewed (west side looking north). Section 7 read.

## Match decision

Top candidate named 'Saint Lawrence Catholic Church' score 36.2, 333 m2, 3.8 m; nomination states now used by Catholic Church, name convergence outweighs small 2.6 margin over unnamed south neighbour. Confident.
Anchor = footprint ring vertex-mean (-111.414952625, 40.507430575),
never the NRHP point [-111.41501069699996, 40.507286745000044]. Footprint 333.3 m2,
dist 3.8 m, score 36.2, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name 'Saint Lawrence Catholic Church'. Duplicate-GERS check within tranche UT-9: chosen GERS
used by this model only (see tranche-ut9.json).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 7.2 m, total 11.9 m. Eave 7.2 m, tower total 11.9 m from photo proportion; Overture height 5.33 m ML rejected.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Stepped buttresses, hammer/collar-beam + king-post detail on north gable, deep-eave brackets, larger tower Gothic window with stepped corner buttresses, stained-glass accent tone. FOOTPRINTS unchanged; candidate regenerated and copied to `rounds/stage-5.gltf`.

## Judge reviews

# Independent judge — 78002706 (wasatch)

Judge did not sculpt this model. Candidate rendered with pipeline/render_gltf_png.py and compared with nomination photos/Section 7 evidence in cache-ut9 and building README. Wall texture is not shown by that renderer (cream default), so materials were also checked against the candidate's wall texture/palette.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 4/5

Final scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Crenellated tower and Gothic windows present, but tower/front gable relationship is obscured, buttresses are plain piers and hammer/collar-beam gable is absent.
footprintProblem: none

Fix instructions: Bring tower and large north Gothic window/door to fore, step buttresses, add deep eaves and hammer-beam gable detail, stained-glass tone.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf rendered with pipeline/render_gltf_png.py (wall texture not shown; sculpt.py palette/texture checked) and compared with cache-ut9 nomination photos/Section 7 and README evidence. Scores are massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Crenellated tower is partly hidden behind roof; buttresses are token piers and hammer/collar-beam gable barely reads vs photo.
footprintProblem: none
Regression check: Gothic windows regular; buttress caps overlap walls; no floating features; tower silhouette obscured.
Justification: Brick/stained-glass accent in palette, footprint confident; massing/features below pass quality.
