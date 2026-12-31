---
nrhp_ref: 93000775
name: Kilauea Plantation Head Luna's House
state: hawaii
county: Kauai
city: Kilauea
address: 2457 Kolo Rd.
gers_id: 4d6c47ed-a17a-479a-b2d0-bbf18749cc24
status: held
held_reason: 'identity questionable: pair assignment by address order only (2457=north
  4d6c47ed), near coin flip vs 93000774; pending TMK parcel confirmation'
lon: -159.41007625
lat: 22.205299750000002
eave_height_m: 3.1
total_height_m: 5.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000775.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000775.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000775
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'identity questionable: pair assignment by address order only (2457=north
    4d6c47ed), near coin flip vs 93000774; pending TMK parcel confirmation'
  sculptor_agent: a570287c-9c84-4002-8a5a-a0f400d3b173
  judge_agent: 285a1c70-6c1e-4d53-8ab8-94f674fa5657
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -159.41007625
  lat: 22.205299750000002
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c05c8b1620ed63c01b0de02d90343640af0b3f381fed63c0ccb6d3d68834364038dbdc981eed63c017b83cd68c3436403d0b42791fed63c00806103e94343640c05c8b1620ed63c01b0de02d90343640
  bbox:
  - -159.410167
  - 22.205213
  - -159.409985
  - 22.205387
publishable: false
---

# 93000775 - Kilauea Plantation Head Luna's House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photo. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here.

## Evidence (nomination Section 7, read; Photo p.1, viewed)

- "The William Akana or Head Luna's House at 2457 Kolo Road is a single story bungalow with a hipped roof built in 1931... cost of $6285.21... eighth stone house"
- "walls are constructed entirely of field stone, while the beams are all of redwood"
- "original entry was by a curved driveway through the porte cochere... The porte cochere joins the front porch, which is made of red colored concrete. The living room is entered from the porch by semi-circular steps through 18-pane French doors"
- "living room measures 18' x 29.5' and has a fireplace at the short end"; dining 16' x 18'; three bedrooms, two bathrooms off corridor wing
- Casements "either 12/12 or 6/6 panes"; "To the right of the house is a hip-roofed, stone wall, former garage... converted into a guest house" (separate, not modelled); half-acre lot.
- Photo p.1: porte cochere with chunky stone piers front-left joining porch, main hip roof right, lawn front.

## Match decision - PAIR TRAP (93000774 / 93000775)

Both refs share an identical NRHP point inside southern candidate `c86c60a1` (221.0 m2); northern candidate `4d6c47ed` (171.6 m2, 16.7 x 10.5 m) is 20.8 m away. One GERS each: **93000775 (2457) = northern `4d6c47ed`; 93000774 (2421) = southern `c86c60a1`**, by address order along Kolo Rd (numbering increases northward: school 2440 even-numbered across road north of pair, 2518/2521 further north-west; adjacent TMK parcels 5-2-09:03 Luna, :4 Bookkeeper).
Counter-evidence: Luna's larger rooms/cost would predict the larger (southern) footprint, and its intact 1991 porte cochere might have enlarged a footprint then - but it was later reported destroyed by Hurricane Iniki (1992), so current ML footprints do not discriminate; garage "to the right" position is ambiguous in the candidate set. **Identity-questionable, near coin flip weighted by address order; both flagged held.** Modelled from its own nomination/photo, porte cochere as in 1991 nomination (canonical), later destruction noted here.

## Stages

1. Massing: stone body + NE porch strip under hip roof; porte cochere projecting NE at NW end.
2. Openings/features: stone porte-cochere piers, 18-pane French doors, semi-circular steps, 12/12 casements, end/back windows.
3. Materials/refinement: foundation/eave bands, fireplace chimney at living-room short end, porch piers. Candidate = stage 3.

## Palette / heights

Field-stone walls, dark composition hip roof, red concrete porch (trim approx.). Eave 3.1 m, ridge 5.3 m (photo proportion; Overture ML height 5.14 m, close), chimney 5.95 m.

## Gaps

- Identity vs Bookkeeper house questionable (above).
- Garage/guest house and curved driveway not modelled; porte cochere rebuilt from 1991 photo though since destroyed; unseen elevations inferred.

## Judge reviews

# Judge — 93000775

Sculptor: a570287c-9c84-4002-8a5a-a0f400d3b173
Judge agent: 285a1c70-6c1e-4d53-8ab8-94f674fa5657 (independent)
Method: Section 7 read first from cached nomination text, nomination photos viewed, candidate.gltf rendered with pipeline/render_gltf_png.py plus an opposite isometric view, footprint fit checked against kauai-work/candidates.json, wall texture extracted (render tool ignores textures and shows walls beige — not scored as beige), README claims checked last. No OSM Overpass used.
Pages: Text Section 7 (form p.3 + continuation p.1); Photo p.1 (intact porte cochere with chunky stone piers joining porch, main hip roof).

Assessment: Single-story field-stone bungalow, dark hip roof, intact porte cochere projecting at the NW end on 0.6 m square stone piers joining the front porch, semi-circular steps, French doors, regular 12/12-style casements and fireplace chimney — all as Section 7/photo describe (1991 state; later Iniki destruction noted in README, nomination state is canonical). Stone texture and dark roof match; red concrete porch is approximated by cream trim. Porte-cochere piers read tall/slab-like in render and its flat-plus-hip roof is heavier than the photo's low roof. Model extends beyond the 171.6 m2 footprint (bounds ~20.4 x 23.4 m vs 18.8 x 19.2 m extent) because the porte cochere projects outside the ML footprint — historically correct, but footprint fit is therefore partial. Garage/guest house flagged not modelled.

Regression/detail: Porte-cochere state correct (intact, contra 93000774's bases — pair not confused); semi-circular steps present, a named detail; window regularity good; stone material present on walls and piers; silhouette hip-roofed with projecting porte cochere as photographed, though pier proportions are lanky vs the photo's chunky stone.

Final scores: 3.5/3.5/4/4/3 = 3.60
Largest discrepancy: Porte-cochere piers too tall/thin and roof too heavy vs photo's chunky low stone piers; model overshoots ML footprint on the porte-cochere side.
Identity: QUESTIONABLE, separate from model quality. Northern footprint 4d6c47ed assigned to 2457 Kolo Rd by address order only; identical NRHP point for both refs sits in the southern footprint, size/cost evidence points the other way, and independent address search gave no parcel confirmation. Near-coin-flip weighted by address order; keep flag. Model is faithful to the Luna nomination whichever footprint is truly Luna's.
Verdict: **PASS**
Fix instructions: None required for the model. Optional: thicken/shorten porte-cochere piers, redden porch deck. Coordinator: retain identity-questionable flag pending TMK 5-2-09:03 parcel confirmation.
