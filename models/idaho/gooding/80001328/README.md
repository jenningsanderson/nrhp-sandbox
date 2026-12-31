---
nrhp_ref: '80001328'
name: Citizens State Bank
state: idaho
county: gooding
city: Gooding
address: 3rd Ave. and Main St.
gers_id: 0c9b961d-36ba-408b-82d2-7cc02a3b9ded
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.71339567
lat: 42.9422044
eave_height_m: 5.4
total_height_m: 6.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001328.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001328.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001328
sculpt: sculpt.py
anchor:
  lon: -114.71339567
  lat: 42.9422044
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001500000014da28a1aaad5cc0467820578f784540a999ffa1aaad5cc0acd3371f8d784540be501b30a3ad5cc02f562f1a8d78454024754c27a3ad5cc0159ee117a87845402676c828aaad5cc0fd5b131ca8784540bb359f29aaad5cc0e70b10bba5784540b6acb13aa8ad5cc0bd8c62b9a5784540800c1d3ba8ad5cc0f463dd89a3784540d2d3916daaad5cc01de38a8ba3784540fc523f6faaad5cc0328e36339f784540d335ee28a9ad5cc09dce5f329f7845403255302aa9ad5cc0c98dc7b19a784540d4241d8aa7ad5cc09f0e1ab09a78454069e4f38aa7ad5cc088be164f98784540621ee857a9ad5cc01d7eed4f987845408c9d9559a9ad5cc0f66c0cf093784540c3071b43a5ad5cc0372e88ed9378454058c7f143a5ad5cc05c9a119491784540d3c2c0cea8ad5cc01bd99596917845409e222ccfa8ad5cc0b1b849568f78454014da28a1aaad5cc0467820578f784540
  bbox:
  - -114.7135396
  - 42.9418061
  - -114.7130831
  - 42.9426303
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80001328 — Citizens State Bank

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, stage-5 fix).
Status held: assumptive/merged match flagged; awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed)

1916 one-story brick Classical bank, two bays: plate-glass window with three transoms in right bay, inset entry with sandstone pediment in other bay, banded brick pilasters, brick cornice with stone cap, raised foundation with two casement basement windows. Photos viewed from east and northeast (SW corner 3rd/Main).

## Match decision

Chosen b4f1edf5 v4 score29.0 dist11.0m area1266m2, nearest <=25m assumptive flagged; outline is a merged commercial block far larger than the bank, so bank modelled at photo scale inside it and placement within merged footprint is approximate. Rejected 1c65c87a (940m2 north block), 1e8a9cab/f67877c5 (east fragments).
Anchor = footprint ring vertex-mean (-114.71199501666666, 42.94201139999999), never the NRHP point
(-114.71316919799995, 42.942637329000036).

## Model / stages / palette / heights

1. Massing: footprint-rooted 11.0x18.0 m block on footprint axes
   (u at 90°, see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 5.4 m / total 6.3 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.5, 0.3, 0.24, 1], roof [0.3, 0.28, 0.26, 1], accent [0.8, 0.74, 0.64, 1], texture brick.
Gaps: Merged footprint; exact bank position inside block unverified. Side/rear openings inferred. Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix + re-root (2026-12-30)
Match-bug correction: re-rooted to corrected top candidate 0c9b961d v4
(score 39.2, dist 0.8m, area 2648m2 merged block, height 5.39m~eave).
Bank modelled at documented 25x48ft (7.6x14.6m, replacing 11x18m slab) at the
merged block's NE corner (3rd/Main, east front, north side windows per NE
photo), pediment aligned over entry, pilaster bands, accent dark glass /
sandstone trim. Cap remains: merged footprint — exact bank extent inside the
block is placement-by-corner/address, not outline-verified.

## Judge reviews

# Independent judge — 80001328

Independent critical judge (did not sculpt this model). Compared candidate render
(pipeline/render_gltf_png.py) and sculpt.py geometry/materials against nomination
Section 7 text and Photos PDF sheet in the tranche1-0 evidence cache, and the
match record in idaho-matches.json. Note: the renderer's painter ordering and
default wall colour obscure some openings; materials scored from sculpt.py
WALL/ROOF/ACCENT/TEXTURE constants, openings from geometry calls.
Pass bar: mean>=3.5, no category<3, footprint>=3.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 2/3/3/4/1 = 2.60
Verdict: HELD
Largest discrepancy: 1266m2 merged commercial block is ~6x the modelled bank; bank position inside it is approximate/unverified.
footprintProblem: merged

Two-bay front, plate glass, pedimented inset entry, pilasters and brick are present, but the 11x18m slab is far too deep/warehouse-like for the one-story corner bank in photos and side windows are invented.

## Independent re-judge — stage-5 (2026-12-30)

Independent judge (did not sculpt/fix). Rendered stage-3 vs stage-5
(pipeline/render_gltf_png.py; painter ordering obscures some openings, so
geometry/materials also read from sculpt.py) and compared against Section 7
text + Photos sheet in cache-tranche1-0 and corrected idaho-matches.json.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3.
Regression check: documented 7.6x14.6m scale replaces 11x18m slab, pediment/pilasters/basement casements present, no invented side-window regularity beyond two NE-photo side windows; silhouette one-story parapet correct. Three transoms and banded pilaster detail weak.
Final scores: 4/3/3/4/2 = 3.20
Verdict: HELD
Largest discrepancy: Two bays appear reversed vs east photo (model entry north/plate glass south; photo pedimented entry south, plate glass north), and exact bank extent inside 2648m2 merged block is corner-placement only.
footprintProblem: merged — 2648m2 block vs 25x48ft bank; NE-corner alignment to east/north edges is plausible but outline does not verify bank extent
