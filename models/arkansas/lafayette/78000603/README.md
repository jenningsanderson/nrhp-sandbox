---
nrhp_ref: '78000603'
name: King-Whatley Building
state: arkansas
county: lafayette
city: Lewisville
address: 2nd and Maple Sts.
gers_id: c44ea7dc-0e18-4b45-932b-1c75961b98e1
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; chosen merged L footprint score 35.9 vs rejected southern candidate
  37.7 across 2nd St; negative margin, NW corner convergence
lon: -93.57738082
lat: 33.3566205
eave_height_m: 5.4
total_height_m: 6.45
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000603.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000603.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000603
sculpt: sculpt.py
anchor:
  lon: -93.57738082
  lat: 33.3566205
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000003adbedc4f66457c006a1bc8fa3ad40404956348cf16457c06bf69be4a2ad40400767a66af16457c0f948efc0a5ad404066f3dd52f36457c09369d9ffa5ad40407e1ea33cf36457c0f2f510e8a7ad404046b7b98cf66457c0f17f4754a8ad40403adbedc4f66457c006a1bc8fa3ad4040
  bbox:
  - -93.5775616
  - 33.3565336
  - -93.5772349
  - 33.3566995
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues; chosen merged L footprint score 35.9 vs rejected southern
    candidate 37.7 across 2nd St; negative margin, NW corner convergence
  sculptor_agent: 2678b1e5-7222-416c-bdad-dc553b07aa6d
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78000603 — King-Whatley Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: judge Scores: 3/4/3/3/2 = 3.0, Verdict: HELD, footprintProblem: merged;
stage-5 fix done, awaiting independent re-judge (no final scores claimed).
Footprint identity remains held regardless of the fix.

## Evidence (nomination description read; B/W photos 1-3 in Text PDF viewed; Photos PDF not digitized)

1977 nomination description read; photos 1-3 embedded in the Text PDF viewed
(south+east from SE, south, north+west). Photos PDF endpoint returns a ~2 KB
placeholder PNG (not digitized). c.1902 single-story native red-brick building,
approx. 25×75 ft, NW corner of Second and Maple, facing south; curved metal
canopy across both front (south+east) sides, walls extending several feet
above the flat roof, brick pilasters capped with concrete, main corner
double-door entrance, large beveled-glass storefront windows, stepped/peaked
SE-corner parapet, small high north windows, west-end windows + later door.

## Match decision (identity_held)

Chosen GERS `c44ea7dc-0e18-4b45-932b-1c75961b98e1` v1, score 35.9, dist 4.1 m,
area 409.4 m², sources OpenStreetMap — an L-shaped **merged** footprint whose
southern strip is the King building row. The higher-scoring southern candidate
`d3f503e2-3edf-444a-b5b8-ae1e7c90f521` (37.7, 2.3 m, 379.6 m², 26.2×14.5 m) is
explicitly rejected: it lies south of the NRHP point across 2nd St (SW corner,
contradicting the documented NW corner) and is far deeper than the documented
25 ft. Modelled King portion only, trimmed to documented size from the SE
corner: u-10.86..12.0 × v-6.5..1.1 m (22.86×7.6 m = documented 75×25 ft;
stage 3 was 21.4 m, extended west in stage 5, still inside the footprint
strip which extends to u-16.2), canopy within the footprint
to v-8.6/u13.5 (sculpt frame u at -4.4°, east along south front); merged
northern/western neighbour mass not modelled. Margin is negative (-1.8), hence
identity_held. Anchor = footprint ring vertex-mean
(-93.57738082, 33.35662050), never the NRHP point
(-93.577405499, 33.35650673).

## Model / stages / palette / heights

1. Massing: King strip block, flat roof behind parapet, south+east canopy slabs.
2. Openings: corner double door, large south/east storefronts, narrower south
   bays, small high north windows, west windows/door.
3. Refinement: parapet pilasters with concrete caps, decorative bands,
   stepped corner pediment, canopy edge.
4. Judge gate (stage 3): HELD 3.0; largest discrepancy — footprint
   identity unresolved, 21.4 m strip ~1.5 m short of documented 75 ft.
5. Fix: west end extended to documented 22.86 m (75 ft); peaked pyramidal
   SE pediment replacing stepped blocks; recessed dark parapet panels
   between pilasters replacing the pale decorative band; pilasters made
   full-height (ground to cap) and re-spaced between bays; canopy thinned
   to a stepped curve (0.10-0.12 m slabs + dropped edge); wall
   baseColorFactor (light texture) so native red brick renders red.
   Regression check vs stage 3: opening counts/rhythm unchanged (corner
   door and west bay nudged clear of pilasters), no invented features.
   Footprint identity/length verification remains held — west trim is
   inferred from documented length, not a footprint edge.

Palette native red brick / dark flat roof / dark metal canopy+glass. Heights
parapet 5.4 m, total 6.45 m at pediment, from photo proportion (nomination
gives plan only). Gaps/inference: canopy curve approximated by stepped
slabs, exact west-end trim point inferred from 75 ft length,
merged-footprint identity held for re-judge. Mapillary not used — NPS
text/photos sufficient for form; identity flag is a footprint problem, not
an evidence gap.

## Judge reviews

# Judge — 78000603 King-Whatley Building

Scores: 3/4/3/3/2 = 3.0
Verdict: HELD
Largest discrepancy: Footprint identity is unresolved — the model is a 21.4 m strip trimmed from a merged L-shaped footprint (negative match margin, identity_held) and is ~1.5 m short of the documented 75 ft length, so the modelled extent/west end cannot be verified against the footprint.
footprintProblem: merged

Independent judge (did not sculpt). Evidence: 1977 nomination description and B/W photos 1-3 embedded in the Text PDF in cache-ar1-0 (south+east from SE, south, north+west; Photos PDF not digitized), README/sculpt.py, and candidate render. Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3 — not met.

- Massing/roof (3): Correct single-story long rectangular strip, flat roof set behind walls extending several feet above it, canopy across both front (south+east) sides. But modelled length 21.4 m vs documented approx. 75 ft (22.9 m), and the curved metal canopy is a thick flat black slab with a dropped edge rather than a curved sheet.
- Openings/bays (4): Corner double-door entrance, two large south storefronts plus narrower south bays, two east storefronts, small high north windows (four, matching the north/west photo), and west-end windows + later door all match the photos/description in count and rhythm.
- Features (3): Parapet pilasters with concrete caps and a stepped SE-corner pediment are present, but pilasters exist only above the canopy, the recessed parapet panels between pilasters visible in the south photo are absent (replaced by a pale decorative band), and the corner pediment is stepped blocks rather than the peaked silhouette in the photos.
- Materials/color (3): Native red brick, dark flat (originally metal) roof and dark metal canopy are correct in the sculpt palette; however walls render pale tan rather than red brick and the trim parapet band is too light/prominent against the all-brick parapet in the B/W photos.
- Footprint fit (2): Chosen candidate (score 35.9, 409.4 m²) is a merged L footprint; the higher-scoring southern candidate was reasonably rejected as across 2nd St (SW vs documented NW corner) and too deep for the documented 25 ft, but margin is negative (-1.8), identity is held, and the King strip/west trim point is inferred from documented dimensions rather than footprint edges.

Regression/detail check: Opening rhythm is irregular in the right way (large storefronts east/south-east, narrower bays west, small high north windows) with no invented regular window grid; silhouette details checked — peaked corner pediment under-modelled as steps, pilaster caps present, no chimney/dormer/spire/signage invented. Fix priority: peaked SE pediment + recessed parapet panels/full-height pilasters and a thinner curved canopy; footprint identity/length remains held regardless.

## Final re-judge (stage 5, independent — did not sculpt)

Final scores: 4/4/3/4/2 = 3.4
Verdict: HELD
Largest discrepancy: Footprint identity remains unresolved — the model is a documented-length strip trimmed from a merged L-shaped footprint (negative match margin, identity_held), so the west-end trim point is inferred from the documented 75 ft length rather than verified against a footprint edge.
footprintProblem: merged

Evidence: 1977 nomination description and B/W photos 1-3 in cache-ar1-0 (k780-10 south+east, k780-13 north+west), README/sculpt.py, and a fresh render of the stage-5 candidate (render5-78000603.png). Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3 — not met (mean 3.4, footprint 2).

- Massing/roof (4): West end extended to the documented 22.86 m (75 ft) x 7.6 m (25 ft); single-story strip, flat roof behind walls extending above it, and a thinner stepped canopy across both front (south+east) sides now read correctly. Canopy is still stepped slabs, not the documented curved metal sheet.
- Openings/bays (4): Unchanged and correct — corner double-door entrance, two large south storefronts plus narrower south bays, two east storefronts, four small high north windows, west-end windows + later door, matching photos/description in count and rhythm.
- Features (3): Full-height pilasters with caps, recessed parapet panels and a peaked SE pediment are now present, but the pediment is a small pyramid rather than the peaked gablet silhouette in photo 1, pilaster caps are flat pale slabs rather than rounded concrete caps, and the recessed panels render as dark grey inserts rather than recessed brick.
- Materials/color (4): Native red brick now renders red (stage-3 pale-tan defect fixed), dark flat roof and dark metal canopy correct; brick is somewhat uniform/saturated and the dark parapet panels are the main colour error, counted under features.
- Footprint fit (2): Unchanged by stage 5 — chosen candidate (score 35.9, 409.4 m2) is a merged L footprint, margin negative (-1.8), identity held; the southern higher-scoring candidate was reasonably rejected as across 2nd St and too deep for 25 ft, but the King strip/west trim cannot be verified against footprint edges.

Regression/detail check: Opening rhythm remains irregular in the right way with no invented regular grid; silhouette checked — peaked corner pediment present if under-modelled, pilaster caps present, no chimney/dormer/spire/signage invented. No stage-5 regression; footprint identity keeps this HELD regardless of the form fixes.
