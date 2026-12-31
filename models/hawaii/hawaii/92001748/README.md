---
nrhp_ref: '92001748'
name: Volcano Block Building
state: hawaii
county: Hawaii
city: Hilo
address: 27-37 Wianuenue Ave.
gers_id: 67cf8ab7-3ba1-4890-875e-e49ccac3598b
status: finished
held_reason: null
lon: -155.08699896
lat: 19.725766659999998
eave_height_m: 8.6
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001748.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001748.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001748
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: 9e281fb2-3f73-4f80-92dd-f4452e5ef1b5
  judge_agent: aa78388c-b528-442d-ab2e-ed74fe41e4d8
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -155.08699896
  lat: 19.725766659999998
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000fed2a23ec96263c0a70f13c3c4b93340ac394030c76263c09d8aafd1cdb93340c66f65e4c76263c02136fd7ed6b9334054ae4be8c96263c0b5424761cdb93340fed2a23ec96263c0a70f13c3c4b93340
  bbox:
  - -155.0871469
  - 19.7256586
  - -155.086815
  - 19.7259292
publishable: true
---

# 92001748 - Volcano Block Building

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 2,
and lon/lat outline at line start). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with nomination
evidence. No generic generator, no photo textures. Index/county README are
the coordinator's; not touched here. Quality verdict PENDING-JUDGE.

## Evidence

Volcano Block Building (92001748), 27-37 Waianuenue Ave, Hilo. Evidence: two-story reinforced
concrete Italian Renaissance (1914), approx 60x90 ft, three retail spaces + stair entry between
first/second retail at east side, large show windows over bulkhead with transoms between concrete
columns, pairs of tall glazed doors, five large round-arched second-floor windows, five-segment
upper cornice with arched centre name/date panel, two circular attic grilles, metal canopy on
wrought-iron brackets, lava-stone bulkhead veneer. Photos: front looking SW + canopy detail (1992)
viewed. REASSIGNED from queue top candidate 88b502a6 (28x6 m strip, contradicted) to 67cf8ab7:
30.5x17.2 m rectangle matching 90x60 ft, NE-end adjacency and SW corner in photo; OSM floors=1
contradicts two stories. Facade = NW long edge v=10.4. Anchor = ring vertex-mean. No args.

## Match decision / identity caveats

REASSIGNED to 67cf8ab7 (30.5x17.2 m) from queue top strip candidate; OSM floors=1 contradicted; identity high by dimensions + photo corner/adjacency. Overture footprint version 2 (hawaii-versions.json).

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py).
2. Openings/features: documented doors/windows/porch-lanai features.
3. Materials/refinement: trim bands, awning/canopy/columns/steps, palette.

## Palette / heights

Eave 8.6 m, total 9.6 m. Parapet/cornice 8.6 m, low roof/vents to 9.6 m; two tall commercial stories.

## Gaps

See identity caveats above; undocumented rear/side fenestration is regular
inference, labelled as such for the judge. Photos digitized and viewed
for all five tranche-F buildings (see sculpt.py docstring).

## Judge reviews

# Judge review — 92001748 Volcano Block Building

Independent judge (did not sculpt). Evidence re-read: nomination
Section 7 (cached Text PDF) and Photos PDF (digitized, not text-only:
1992 front looking SW and canopy/storefront detail), `render.png`,
plus 4-azimuth views re-rendered from `candidate.gltf` — the supplied
render shows the rear, so the Waianuenue facade was judged from the
opposite azimuth. `sculpt.py`/`README.md` reassignment caveat read.
Note: the PNG renderer ignores the wall base-color texture, so wall
color was judged from the sculpt palette plus roof/trim/accent.

## Scores (0–5, pass = mean ≥ 3.5, none < 3, footprint ≥ 3)

| Category | Score |
|---|---|
| Massing / roof | 3.5 |
| Openings / bays | 4.0 |
| Features | 3.5 |
| Materials / color | 3.5 |
| Footprint fit | 4.5 |
| **Mean** | **3.80** |

**Verdict: PASS.**

## What matches

- Five large round-arched second-floor windows with the photo's size
  pattern (two large, largest centre, two smaller), two circular
  attic grilles, five-segment cornice with raised arched centre
  name/date panel, concrete piers, three retail show windows with
  glazed door pairs and a separate stair entry, lava-stone bulkhead,
  and the bracketed metal canopy — the facade is immediately
  identifiable against the 1992 photo.
- Block dimensions 30.5 × 17.2 m match the text's ~90 × 60 ft; the
  reassigned footprint (67cf8ab7) is convincingly this building
  (dimensions, NE-end adjacency, SW corner in photo), despite the
  OSM floors=1 contradiction noted in the README.

## Largest discrepancy

Parapet/roof silhouette: the photo shows a parapet band rising above
the cornice (five segments, centre panel) hiding a flat roof, with
round roof vents just visible. The model has no parapet above the
8.6 m cornice except the centre panel, so the low hip roof
(8.55–8.95 m, inset 8.0) sits exposed at the facade line and reads as
a shallow pyramid from above/street angles rather than a flat roof
behind a parapet. Only two roof vents are modelled; three are
visible in the photo.

## Regression / detail pass

- Window regularity: arched windows regular, correctly sized/grouped;
  no irregular-window regression. However the light panel band
  (4.45–5.35 m) crosses in front of the lower ~0.65 m of the arched
  windows (sills at 4.7 m), and the cornice box (8.05–8.6 m) covers
  the top of the circular grilles (7.75–8.6 m) — trim over-painting
  openings, visible in the facade azimuth.
- Silhouette details: centre panel is a stepped box, not arched, and
  carries no name/date relief; canopy brackets present but plain
  vs the scrollwork iron brackets in the detail photo (acceptable
  simplification). Transoms over show windows are not modelled.
- Undocumented rear (6×2 regular windows) and side windows are
  regular inference, labelled as such; the photographed side wall is
  essentially blank, so side windows are likely invention.

## Footprint / identity caveats

Reassignment from the queue's strip candidate is well evidenced in
the README and confirmed by dimensions/photo; anchor unverified.
Canopy projects beyond the footprint over the sidewalk, as built.

## Specific fix instructions (improvement round, not required to pass)

1. Add a parapet band above the cornice across all five segments
   (centre segment arched), and flatten/hide the roof behind it
   (flat cap at ~8.7 m instead of the exposed hip); add the third
   roof vent.
2. Lower the light panel band top to the window sills (~4.7 m) and
   raise/shrink the cornice box so the circular grilles read whole.
3. Add transom strips over the show windows; remove or justify the
   side-wall windows against the blank side in the photo.
