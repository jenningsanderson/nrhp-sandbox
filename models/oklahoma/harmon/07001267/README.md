---
nrhp_ref: '07001267'
name: Hollis City Hall and Jail
state: oklahoma
county: harmon
city: Hollis
address: 101 W. Jones St.
gers_id: 7a9495ce-76a1-4270-a186-1645a2473df4
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; below judge pass bar (mean 2.8, verdict HELD); ships with quality
  noted, iteration continues; identity_held: footprint too-small/truncated vs long
  north elevation; awaiting judge'
lon: -99.91750623
lat: 34.68262647
eave_height_m: 7.2
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07001267.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07001267.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07001267
sculpt: sculpt.py
anchor:
  lon: -99.91750623
  lat: 34.68262647
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000037dec25fb8fa58c027b792c26157414054ac1a84b9fa58c0aa398abd61574140adaf647db9fa58c09a50d20d5e5741400d1d9661b7fa58c0944be3175e57414055fa0967b7fa58c0b78b1f1961574140d7be805eb8fa58c0390e17146157414037dec25fb8fa58c027b792c261574140
  bbox:
  - -99.917573
  - 34.6825578
  - -99.9174427
  - 34.6826709
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality
    noted, iteration continues; below judge pass bar (mean 2.8, verdict HELD); ships
    with quality noted, iteration continues; identity_held: footprint too-small/truncated
    vs long north elevation; awaiting judge'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 07001267 — Hollis City Hall and Jail

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix).
Status held: identity_held: footprint too-small/truncated vs long north elevation; awaiting judge. No judge scores claimed.

## Evidence

1939 WPA two-story stone flat-roof Modern Movement city hall/jail, east front with recessed limestone-surround entry, CITY AND COUNTY JAIL panel, corner pilasters, single 6/6 windows flanking entry and three second-floor windows, long north elevation with eight second-floor 6/6 windows, parapet with limestone caps. Photos viewed (east front, north side).

## Match decision

Chosen nearest candidate 0 (score 30.6, dist 9.4m, area 134.1m2); front width fits photo but footprint depth is truncated vs documented long north elevation (ML split/too-small), so identity_held and footprint too-small flagged. Candidate 1 west (364.7m2 L-shape, wrong orientation) rejected. Chosen GERS `7a9495ce-76a1-4270-a186-1645a2473df4` v4, score 30.6, dist 9.4 m, area 134.1 m², sources Microsoft ML Buildings. Anchor = footprint ring vertex-mean (-99.91750623, 34.68262647), never the NRHP point (-99.91767581899995, 34.68264612300004).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (angle 0°), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos as coded explicitly in `sculpt.py`.
3. Refinement: bands/cornices, chimneys, porch/steps, parapets/signage slabs as documented; lettering not modelled.

5. Fix (judge 2/3/3/4/2 HELD, footprint too-small): extended massing west to documented long north elevation, eight 2nd-floor windows at ~6ft spacing plus east-end pair, north door/boarded window, full-length parapet cap. East front stays rooted in chosen GERS; footprint remains truncated/too-small and identity_held — geometry now follows nomination, rematch still owed.

Heights eave 7.2 m / total 7.6 m from story count and photo proportion. Palette wall [0.78, 0.72, 0.62, 1], roof [0.5, 0.48, 0.45, 1], accent [0.3, 0.27, 0.23, 1], texture ashlar. Gaps/inference flagged in held_reason and evidence above; unseen elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 07001267

Scores: 2/3/3/4/2 = 2.8
Verdict: HELD
Largest discrepancy: footprint is truncated: long north elevation with eight second-floor windows is compressed onto a ~12m facade, so building depth/length are wrong
footprintProblem: too-small

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3. Separate judge, not sculptor; candidate.gltf rendered with pipeline/render_gltf_png.py and compared with nomination Section 7/photos in cache-ok1-1 (wall texture renders washed in PNG; materials scored from sculpt palette/texture).

East front (recessed entry, flanking singles, three upper windows, corner pilasters, inscription panel) matches photo, but chosen 134.1m2 ML footprint cannot carry documented long north elevation; render is near-square. Fix requires rematch/merged footprint, not window tweaks. Regression/detail: openings regular, no invented silhouette features; parapet caps only token band.
