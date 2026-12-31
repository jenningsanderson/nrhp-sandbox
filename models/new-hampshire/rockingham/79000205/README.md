---
nrhp_ref: 79000205
name: Larkin--Rice House
state: new-hampshire
county: rockingham
city: Portsmouth
address: 180 Middle St.
gers_id: 9f1b08db-c90c-493d-a765-8dfb1fb84f51
overture_version: 3
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held (rockingham-6): assumptive nearest 339.6m2 footprint
  score 33.7 below threshold, identity_held; triple-light Palladian units render as
  dark overlapping blobs (JUDGE, mean 3.40 HELD)'
lon: -70.7615929
lat: 43.0735242
eave_height_m: 9.5
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000205.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000205.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000205
sculpt: sculpt.py
anchor:
  lon: -70.7615929
  lat: 43.0735242
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000008d9eb6a1bdb051c0193fe834668945403a72497abdb051c0fbaf73d3668945402f6ea301bcb051c09c93cd0b6689454071d696f0bab051c0e7f05a536a89454040d35cb8bdb051c01c74aecd6b894540b12f7ebfbdb051c0c34252b06b894540aa52697abfb051c0228d0a9c6c894540a405c314c0b051c0e7c2482f6a894540fe8172dbbeb051c0ca95308969894540dad60572bfb051c00744882b678945408d9eb6a1bdb051c0193fe83466894540
  bbox:
  - -70.7617237
  - 43.0734267
  - -70.7614099
  - 43.073627
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity_held (rockingham-6): assumptive nearest 339.6m2
    footprint score 33.7 below threshold, identity_held; triple-light Palladian units
    render as dark overlapping blobs (JUDGE, mean 3.40 HELD)'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79000205 — Larkin--Rice House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1813-15 three-story square brick house, east front facade: five Palladian windows in brick relieving arches (three second story, two flanking central door with circular fanlight), small square third-story windows, simple classical cornice, low roof with four chimneys and widow walk, rear covered walk/stable-carriage house (NumCBldg 2). Photo 1 eastern elevation viewed.

## Match decision

Chosen 9f1b08db score33.7 dist6.3m area339.6m2, nearest; 15.3x14.6m square main block + rear ell converges with square-house description and 180 Middle St position south of Langley Boardman/Middle St Baptist candidates. Below 34: assumptive, identity_held. Rejected 64127408 Middle Street Baptist Church (named, 62.6m) and 82a9a249 Langley Boardman House (named, 34.9m); 6f508115 at 15.2m north is a neighbouring house, not the square Palladian block nearest the NRHP point.
Anchor = footprint ring vertex-mean (-70.7615929, 43.0735242), never the NRHP point
(-70.76134782799994, 43.07351455400004).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof/tower on footprint axes (u at 70°).
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Refinement: bands/cornices, chimneys, porches/columns, steps as documented;
   lettering not modelled.
5. Fix round: side wing suppressed and rear stable/carriage house modelled detached with a clear gap (covered walk removed) instead of attached hip-roofed ells, so the square house reads alone; Palladian windows rebuilt as triple-light units; invented arched side tiers replaced by regular sash; dark window accent. Merged-footprint match still flagged. Awaiting re-judge; held.

Heights eave 9.5 m / total 12.6 m from nomination form, documented
dimensions and photo proportion. Unseen elevations follow the documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 79000205 Larkin--Rice House
Judge agent: 891d1276-8edf-4126-ae13-c0c7e7f6ea33 (separate judge)
Final scores: 3/4/3/4/3 = 3.4
Verdict: HELD
Largest discrepancy: Footprint side wing and rear ell are modelled as attached hip-roofed blocks, although nomination describes square house plus separate stable/carriage house and removed covered walk; separate/suppress non-house wings
footprintProblem: merged
Section 7/photo: three-story square brick house, five Palladian windows in relieving arches (three second story, two flanking central door with fanlight), small square third-story windows, classical cornice, low roof, four chimneys, widow's walk.
Front facade rhythm, fanlight, cornice band, four chimneys and widow-walk deck/rails are present; Palladian windows are single arches, not triple-light units.
Side elevations invent two tiers of arched windows, and the extra footprint wings compete with the square main block in the render.
Assumptive match scrutinised: nearest square block at 6.3m with named church/house neighbours rejected is plausible, but the 339.6m2 footprint clearly merges more than the historic house.

## Re-judge after stage 5
Re-judge scores: 4/3/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Triple-light Palladian units render as dark overlapping blobs, less legible than stage-3 single arches; separate the lights and lighten/relieve them
footprintProblem: merged
Massing improves: side wing suppressed, stable/carriage house detached with a gap (covered walk removed), square 3-storey brick house with four chimneys and widow's walk reads alone; side arched tiers replaced by regular sash.
Regression vs stage 3 in openings/detail: added Palladian complexity without clear separation makes regular arches irregular/dark, openings 4→3, offsetting the massing gain.
Mean unchanged 3.40; merged/assumptive footprint still flagged.
