---
nrhp_ref: '98000612'
name: Burton, P.D., House
state: arkansas
county: lafayette
city: Lewisville
address: 305 Chestnut
gers_id: 51fd1ccb-84cd-4295-b56a-7a7f95e76e8f
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; reassigned by convergence score 8.3 dist31.7m; only large 2-story
  house footprint W of Chestnut/S of 4th, orientation matches
lon: -93.57910653
lat: 33.35775148
eave_height_m: 6.2
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000612.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000612.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000612
sculpt: sculpt.py
anchor:
  lon: -93.57910653
  lat: 33.35775148
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000876a4ab20e6557c08dfd1b6acaad4040bdf039660f6557c0f2385673caad4040ce16105a0f6557c0f6a79e16cdad40404a157b1e126557c06116da39cdad404074ab3132126557c05e7fb7e5c8ad4040c326d7b90e6557c0229518bac8ad4040876a4ab20e6557c08dfd1b6acaad4040
  bbox:
  - -93.5792356
  - 33.3576882
  - -93.579022
  - 33.3578255
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues; reassigned by convergence score 8.3 dist31.7m; only large
    2-story house footprint W of Chestnut/S of 4th, orientation matches
  sculptor_agent: b46910bf-3c5a-4f68-97aa-69ed04917085
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 98000612 — Burton, P.D., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`,
`stage-5.gltf` (= candidate).
Status held: judge HELD stage-3 (3/3.5/3/3/2, footprint too-big); stage-5
fix awaiting independent re-judge. Identity held (see Match decision).

## Evidence

Section 7 read; exterior photos embedded in the Text PDF viewed (east front,
north gable/porte-cochere, west/rear views). The separate Photos PDF returned
a 1,924-byte PNG placeholder (not digitized separately), so evidence is
Text PDF text+embedded photos; Mapillary not used.
1916-17 two-story Craftsman weatherboard house, brick foundation, jerkinhead
gable roof (ridge N-S, coursed-shingle gable ends N/S with ribbon casements),
shed dormers east/west, prominent elbow brackets, full east front porch on
four massive ashlared brick columns with decorative balustrade and centered
second-story balcony reached by a french door, central door with sidelights
and 16-light transom, screened porch and gabled porte cochere to the north,
1930s one-story rear (west) addition, ashlared brick chimneys. The two rear
outbuildings (one contributing) are not modelled.

## Match decision

Chosen GERS `51fd1ccb-84cd-4295-b56a-7a7f95e76e8f` v4, score 8.3,
dist 31.7 m, area 252.2 m², Overture height 6.04 m — below the score ≥34 /
nearest ≤25 m thresholds, so identity_held. Reassignment by convergence:
it is the nearest candidate and the only large two-story house footprint
west of Chestnut and south of 4th St.; its 19.9×15.2 m bbox fits main house
+ east porch + rear addition at the documented scale; east-front /
north-porte-cochere orientation matches Section 7; the <2-acre lot
(lots 7-10, Block 18) explains the NRHP point sitting at the NE lot corner
31.7 m from the footprint. Explicitly rejected: the 1035.7 m² church
footprint 34.5 m north (that is 96000639, score 5.5) and the 32-49 m²
sheds (too small for a large two-story house). Anchor = footprint ring
vertex-mean, never the NRHP point.

## Model / stages / palette / heights

1. Massing: main two-story block with jerkinhead roof (ridge N-S; clipped
   shingled gable ends, stage 5), 1930s rear west addition, full east porch
   deck with sloped roof, north screened porch/porte-cochere gable (still
   extends beyond the ML footprint, which truncates it, but pulled in).
2. Openings: central front door with sidelights/transom bar and balcony
   french door with flanking windows, front windows both floors with
   Craftsman upper-sash bars, north/south shingle-gable ribbon casements
   centred in the clipped gable trapezoids, 4-window second stories, rear
   windows/doors, wide east/west shed dormers with paired casements.
3. Materials/refinement: four massive brick porch columns (center pair to
   balcony), porch/balcony balustrades, balcony deck, front steps,
   porte-cochere brick columns, brick foundation, eave band, elbow
   brackets east/west and at the gable corners, two documented brick
   chimneys (north interior + rear dormer). Palette cream weatherboard
   (clapboard texture), dark composition-shingle roof and gable ends, dark
   brick accent.
5. Fix round (judge largest discrepancy): plain gable replaced by a true
   jerkinhead — ridge shortened (v −5.3…6.4 m), north/south gable ends
   clipped to coursed-shingle trapezoids in dark roof material topped at
   8.6 m with triangular clip planes to the ridge ends; gabled dormer
   houses replaced by wide (5.2 m) low shed dormers east/west with paired
   casements and cheek walls; flat porch roof slab replaced by a sloped
   open-eaved porch roof with fascia; porch deck/columns/rails and
   porte-cochere pulled toward the footprint (porte-cochere north extent
   10.9→9.85 m; model extent 21.23×18.70 m → 20.88×17.07 m vs 19.9×15.2 m
   footprint bbox, remainder documented porch/porte-cochere the ML
   outline truncates); undocumented south chimney removed; gable-corner
   brackets added. Identity remains held.

Heights: eave 6.2 m, jerkinhead ridge 9.8 m, chimneys to 10.4 m, from
Section 7 storeys + photo proportion; Overture height 6.04 m ≈ eave.
Gaps/inference: jerkinhead clip dimensions (8.6 m trapezoid top, ridge
inset) estimated from photos; exact rear-addition extent and screened-porch
fenestration inferred; balustrade starburst pattern not modelled;
outbuildings excluded.

## Judge reviews

# Judge — 98000612 Burton, P.D., House, Lewisville

Independent judge (did not sculpt). Evidence: nomination Section 7 and
exterior photos embedded in the Text PDF in cache-ar1-2 (east front,
north gable/porte-cochere, west/rear views; separate Photos PDF is a
not-digitized placeholder), candidate.gltf render via
pipeline/render_gltf_png.py, README/sculpt.py for palette and match data.
Scores are massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 3/3.5/3/3/2 = 2.9
Verdict: HELD
Largest discrepancy: The signature jerkinhead (clipped-gable) roof with coursed-shingle gable ends is modelled as a plain full gable in wall colour, and the wide low shed dormers east/west render as small gabled dormer houses — together the roof silhouette, the house's most recognisable feature in every photo, is wrong.
footprintProblem: too-big

## Critique

- Massing/roof (3): Two-story main block (eave 6.2 m, ridge 9.8 m, ridge
  north-south), full east front porch, north screened porch/porte-cochere
  and 1930s one-story rear west addition are the right volumes in the
  right places. But the plain gable replaces the documented jerkinhead,
  the east/west dormers are gabled rather than shed-roofed, and the porch
  roof is a flat slab rather than the open-eaved porch roof in the front
  photo.
- Openings/bays (3.5): Bay rhythm is well documented and regular —
  central front door with flanking windows, balcony french door with
  narrow flanking windows, 4-window north/south second stories with
  3-casement gable ribbons, rear and addition windows. Windows render as
  plain dark slabs with no Craftsman geometric upper sash, sidelights or
  16-light transom distinction, and the gable ribbons sit in a plain wall
  gable instead of the shingled jerkinhead end.
- Features (3): Four massive brick porch columns with the centre pair
  rising to the second-story balcony, porch/balcony balustrades, balcony
  deck, front steps, porte-cochere brick columns and elbow brackets are
  present. Brackets are only on the east/west eaves (Section 7 also puts
  them at the gable corners and dormers), the balustrade lacks the
  starburst pattern, and three chimneys are modelled where the text
  clearly documents the north interior chimney and the rear-dormer
  chimney.
- Materials/color (3): Cream weatherboard with clapboard texture, dark
  composition-shingle roof and dark brick accent for columns/chimneys/
  foundation match Section 7 in kind. The coursed-shingle gable ends,
  visibly darker than the weatherboard in the north/south photos, are not
  distinguished, and the ashlared/raised masonry patterning is absent.
- Footprint fit (2): Identity is held by the sculptor and remains held:
  chosen GERS score 8.3 at 31.7 m, below the score/dist thresholds,
  reassigned by size/address/orientation convergence. That convergence is
  plausible (only large two-story house footprint west of Chestnut, south
  of 4th; east front, north porte-cochere), and the church footprint to
  the north was correctly rejected, but the model then exceeds even that
  footprint — extent 21.2 x 18.7 m against a 19.9 x 15.2 m bbox, with the
  porte-cochere extending north beyond the ML outline. Two rear
  outbuildings (one contributing) are not modelled, as documented in the
  README.

## Regression / detail check

Window regularity is a strength: even, symmetric bays on all elevations
with no irregular overlapping openings added in stage 3. Silhouette
detail is the failure — plain gable for jerkinhead, gabled dormers for
shed dormers, chimney count/placement partly inferred, and no shingled
gable-end contrast. Fix round should clip the gable ends (jerkinhead),
rebuild the dormers as wide shed dormers with paired casements, darken
the gable ends, and pull the porte-cochere/porch extents back toward the
footprint while identity remains flagged.

## Final re-judge (stage 5, independent — did not sculpt)

Final scores: 4/3.5/3.5/3.5/2 = 3.3
Verdict: HELD
Largest discrepancy: The roof silhouette is fixed, so the remaining defect is identity/footprint — the chosen footprint is identity_held (score 8.3, 31.7 m from the NRHP point, below thresholds) and the model extent (20.88 x 17.07 m) still exceeds its 19.9 x 15.2 m bbox, with the documented north porte-cochere extending beyond the truncated ML outline.
footprintProblem: too-big

Evidence re-checked: Section 7 and exterior photos embedded in the Text
PDF in cache-ar1-2 (east front with full porch, balcony and shed
dormer; north gable/porte-cochere; west/rear views), stage-5 candidate
render (candidate.gltf = rounds/stage-5.gltf, extent 20.88 x 17.07 m,
ridge 9.8 m, chimneys to 10.4 m), README/sculpt.py palette/match data.

- Massing/roof (4, was 3): True jerkinhead now — shortened ridge,
  north/south gable ends clipped to dark coursed-shingle trapezoids
  with triangular clip planes; wide low shed dormers east/west replace
  the gabled dormer houses; sloped open-eaved porch roof replaces the
  flat slab. Two-story block, east porch, north porte-cochere and
  1930s rear addition remain the right volumes in the right places.
- Openings/bays (3.5): Documented regular rhythm kept — central door
  with sidelights/transom bar, balcony french door with flanking
  windows, gable ribbon casements now centred in the shingled
  trapezoids, paired dormer casements. Windows still render as plain
  dark slabs without Craftsman geometric upper sash or 16-light
  transom distinction.
- Features (3.5, was 3): Four massive brick porch columns with centre
  pair to the balcony, porch/balcony balustrades, porte-cochere
  columns and elbow brackets now including the gable corners;
  undocumented south chimney removed, leaving the two documented
  brick chimneys. Balustrade starburst pattern still not modelled.
- Materials/color (3.5, was 3): Cream weatherboard with clapboard
  texture, dark composition-shingle roof and now-dark shingle gable
  ends contrasting the walls as in the north/south photos, dark brick
  columns/foundation/chimneys. Ashlared/raised masonry patterning
  remains absent.
- Footprint fit (2): Convergence argument is plausible (only large
  two-story house footprint west of Chestnut, south of 4th; east
  front, north porte-cochere; church footprint correctly rejected)
  and extents were pulled in from 21.23 x 18.70 m, but identity stays
  below the score/distance thresholds and the model exceeds even the
  chosen footprint. Two rear outbuildings (one contributing) remain
  unmodelled, as documented. This, not modelling quality, keeps it
  HELD.

Regression/detail check: No regression — symmetric regular bays kept,
no irregular overlapping openings, jerkinhead/shed-dormer silhouette
now correct in kind against text and photos, chimney count corrected.
Ship with the identity_held flag honest; do not claim a verified match.
