---
nrhp_ref: '86000355'
name: Gras House
state: wyoming
county: Sweetwater
city: Rock Springs
address: 616 W. Elias
gers_id: 9ca001a4-5ec9-4e22-95a8-1186669684b9
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; reassigned by exact-address convergence; rear stepped mass
  invented, no nomination evidence for rear extent
lon: -109.220695
lat: 41.590102
eave_height_m: 3.5
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000355.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000355.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000355
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues; reassigned by exact-address convergence; rear stepped mass
    invented, no nomination evidence for rear extent
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
footprint_problem: wrong-shape (judge), reassigned accepted — chosen footprint reverse-geocodes
  exactly 616 Elias Ave; 9.8x16.6 m rectangle deeper than the compact bungalow in
  photos. Stage 5 keeps the footprint but stops carrying the full depth as main mass.
  Anchor unverified.
anchor:
  lon: -109.220695
  lat: 41.590102
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 010300000001000000050000009cdf30d1204e5bc0e560360186cb444067d2a6ea1e4e5bc0e560360186cb444067d2a6ea1e4e5bc0faec80eb8acb44409cdf30d1204e5bc0faec80eb8acb44409cdf30d1204e5bc0e560360186cb4440
  bbox:
  - -109.220753
  - 41.590027
  - -109.220637
  - 41.590177
publishable: false
---

# 86000355 - Gras House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself;
clean final script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf`
(judge fix round); candidate hash equals stage 5 (verified). Rendered with `pipeline/manual/render_fit.py` from the nomination
photo viewpoint (`render.png`) and visually compared. No generic generator, no photo textures.
Index/county README/JUDGE are the coordinator's; not touched here. Status: **HELD (stage 3) / stage 5 PENDING-REJUDGE**.

## Evidence

Evidence: Section 7 read; Photos viewed (front from south, side/rear, side detail,
SW front+side). 1914 California bungalow, one storey, frame, poured-concrete foundation,
clapboard, low hipped roof with short ridge perpendicular to street, entrance at corner at
right angle to facade, entrance porch room-size with intersecting gambrel roof on battered
pedestals + square piers, knee-brace brackets, stucco/stickwork gambrel faces with wide
louvered panels, two interior chimneys either side of ridge, one gable dormer facing street,
asymmetrical 1/1 sash single/double/triple with canted bays, wide watertable, exposed rafters/
purlins/bargeboards, corbelled fireplace-chimney cap, small rear stoop.
Match REASSIGNED (flagged): match-file top candidate 5f2d0f7f (87 m2, reverse-geocodes
630 Elias Ave) and next candidates (624 Elias etc.) rejected by address. Chosen 9ca001a4
(9.8x16.6 m axis-aligned, 163 m2) reverse-geocodes exactly 616 Elias Ave, 9 m from its
centroid; address+size+frontage convergence. It was outside the match file top-5 because
the NRHP point sits ~35 m east. footprintProblem=reassigned-address. Compass note: text says
entrance SE corner; photos show porch on the left of the south front (SW); modelled per photos.

NPS Text + Photos PDFs fetched cache-first (were missing) sequentially into the shared Wyoming
NPS cache; Section 7 read and photos viewed as contact sheets. No Mapillary/substitute photos used.

## Match decision / footprintProblem

reassigned-address — match-file candidates reverse-geocode 624/630 Elias Ave, rejected; chosen footprint reverse-geocodes exactly 616 Elias Ave (9 m). NRHP point ~35 m east.

Chosen GERS `9ca001a4-5ec9-4e22-95a8-1186669684b9` version 2 (Overture 2026-12-16.0), anchor =
footprint-ring vertex-mean (-109.220695, 41.590102), never the NRHP point. Anchor unverified.

## Stages

1. Massing/roof rooted in the Overture footprint.
2. Openings/features from nomination text + photos.
3. Materials/refinement: bands/cornices/ornament/chimneys as specified in `sculpt.py`.
   Candidate was stage 3 at the judge gate.
4. Judge gate: independent judge scored stage 3 unchanged — HELD, mean 2.8 (massing 2.5, openings 3.0, features 2.5, materials 3.5, footprint 2.5).
5. Fix round addressing the judge's largest discrepancy (below). Candidate = stage 5,
   PENDING-REJUDGE; footprint(s) unchanged.

## Palette / heights

Pale clapboard, dark hip/gambrel roofs, cream trim/watertable, dark glazing.
One storey bungalow: eave 3.5 m, low hip ridge 5.9 m, gambrel porch roof to 5.2 m, from nomination and front/side photos.

## Gaps

- Porch compass conflict (text SE vs photos SW) modelled per photos; canted bays simplified to one east projection; stickwork/louvers simplified.
- Heights are proportion-derived where the nomination gives no dimension; re-judge to verify.

## Stage 4 judge (HELD, mean 2.8) / Stage 5 fix — PENDING-REJUDGE

Scores: massing 2.5, openings 3.0, features 2.5, materials 3.5, footprint 2.5; mean 2.8, verdict HELD (pass bar mean >= 3.5, no category
< 3, footprint >= 3 not met). Ship-everything: ships held with quality noted.

Stage 5 fixes: Re-massed within the unchanged reassigned footprint: compact 9.8x9.5 m main body at the street with the porch integrated at its SW corner (wide street-front composition: gambrel porch west, triple window + dormer east), rear extent stepped down and inset as a lower secondary mass with its own hip roof, labelled as absorbed depth. Porch rebuilt as a true gambrel (steep lower + shallow upper slopes) with a gambrel-shaped stucco face, stickwork, wide louvered panel with slats, battered pedestals, square piers with capitals and stepped knee braces. Street dormer enlarged and seated clear of the eave; chimneys reduced to modest light-brick stacks either side of the ridge with a corbelled fireplace cap; sash made 1/1 (single meeting rail, triple front window as three 1/1 units); east canted bay given angled faces with sash on each face.

Regression/detail check: opening regularity and bay rhythm checked against the
nomination/photos (no irregular overlapping openings introduced); silhouette
details (signage/lettering, chimneys, dormers, crenellation/ornament) verified
against Section 7 and the cached photos; complexity added only where evidenced.
Embedded FOOTPRINTS unchanged. Rendered from the nomination photo viewpoint
(`render.png`) and visually compared with the cached photo sheet.

Remaining gaps: Cross-gambrel west face simplified to the main south gambrel + open west porch side; rear stepped mass is an interpretation of the absorbed footprint depth (no nomination evidence for a rear addition of that form — labelled, re-judge to assess); porch compass conflict (text SE vs photos SW) still modelled per photos; stickwork/louvers simplified. Footprint remains wrong-shape/reassigned — address convergence strong, plan fit weak.

## Judge reviews

# 86000355 Gras House — Stage 3 Judge

Independent judge (not the sculptor), stage-4 gate scoring stage 3 unchanged.
`candidate.gltf` verified byte-identical to `rounds/stage-3.gltf`
(sha256 32abe594f1299676705cd33c3282a8cf54ff9a5f2f6f136c7e26f747c5e00e7b).
Ship-everything/honest-quality rules apply: this ships held, with scores recorded.

## Evidence summary
Section 7 and cached photos (front from south, side/rear, side detail, SW
front+side). 1914 California bungalow: one storey, frame, poured-concrete
foundation, clapboard, low hipped roof with short ridge perpendicular to the
street, corner entrance at right angle to the facade, room-size entrance porch
with intersecting gambrel roof on battered pedestals and square piers, knee-brace
brackets, stucco/stickwork gambrel faces with wide louvered panels, two interior
chimneys either side of the ridge, one gable dormer facing the street,
asymmetrical 1/1 sash as single/double/triple windows with canted bays, wide
watertable, exposed rafters/purlins/bargeboards, corbelled fireplace-chimney cap,
small rear stoop. Render/`sculpt.py` checked: pale clapboard WALL
[0.86,0.80,0.68] and dark roof are as coded; the warped porch-roof band and
black chimney caps are real geometry/material choices, not render artifacts.

Identity flag: reassigned — assessed on convergence: match-file candidates
reverse-geocode to 624/630 Elias Ave and were rejected, while the chosen
footprint reverse-geocodes exactly to 616 Elias Ave (9 m), with the NRHP point
~35 m east explaining its absence from the top candidates. Address convergence
is strong, but the chosen 9.8x16.6 m / 163 m2 rectangle is much deeper than the
compact bungalow in the photos, so identity does not rescue footprint fit.

footprintProblem: wrong-shape

## Scores
| Category | Score |
|---|---:|
| Massing | 2.5 |
| Openings | 3.0 |
| Features | 2.5 |
| Materials | 3.5 |
| Footprint | 2.5 |
| Mean | 2.8 |

Verdict: HELD

Pass-bar assessment: mean 2.8 < 3.5, Massing/Features/Footprint < 3, and
footprint 2.5 < 3 — bar not met.

## Largest discrepancy
Massing/plan: the model is an elongated 9.8x16.6 m house with the porch tacked
onto the short south end, whereas the photos show a compact bungalow whose wide
street front is dominated by the gambrel porch on one side and the main
window/dormer composition on the other. The deep rectangle (porch plus rear
extent absorbed at full width) makes it read as a long narrow house, not the
photographed California bungalow.

## Other discrepancies
- Gambrel porch roof geometry is broken/warped in the render: three shed slopes
  plus flat stucco segments produce a beige band and a collapsed gambrel face,
  without the photographed intersecting gambrel, stickwork, wide louvered panel,
  exposed purlins/bargeboards or knee braces reading clearly.
- Street dormer is tiny and half-buried in the hip slope; hip roof ridge/eaves
  and exposed rafter tails do not match the low, wide-eaved roof in the photos.
- Chimneys are oversized black blocks with slab caps, not modest interior stacks
  either side of the ridge with a corbelled fireplace cap.
- Windows read as gridded panes rather than 1/1 sash; the east canted bay is a
  boxy projection with its own hip cap, not a canted bay; front triple window
  and corner entrance relationship are not legible from the render viewpoint.
- Porch compass conflict (text SE corner vs photos) is noted in the README and
  modelled per photos; that choice is defensible, but the porch still does not
  sit convincingly at the house corner.

## Fixes
- Reconcile plan with photos within the reassigned footprint: shorten/step the
  rear extent or otherwise stop carrying the full 16.6 m depth as main house
  mass, and widen the street-front composition so porch and main facade read as
  in the south-front photo; if the footprint truly includes a rear addition,
  model it lower/stepped and labelled as such.
- Rebuild the porch as a true intersecting gambrel with stucco/stickwork faces,
  louvered panel, battered pedestals, square piers and knee braces; fix dormer
  size/placement on the street slope.
- Reduce/recolour chimneys to brick stacks with a corbelled cap, make sash 1/1,
  and model canted bays with angled faces.

## Re-judge (stage 5)

Independent critical re-judge (did not sculpt or fix this model). Read README,
stage-3 JUDGE, `sculpt.py` and `render.png` against the cached nomination
evidence summarised there; no new NPS fetch was needed.
`candidate.gltf` verified byte-identical to `rounds/stage-5.gltf`
(sha256 ccf25e0aaa46ab63916e0b492cce7d50751f640b21eba41fa64f53fdc18f1f2f).

Identity: reassigned, convergence accepted — the chosen footprint
reverse-geocodes exactly to 616 Elias Ave while match-file candidates were
rejected by address (624/630 Elias Ave), and the NRHP point ~35 m east
explains its absence from the top candidates. Identity is not the hold
reason; plan fit is. The principal bungalow is modelled and recognisable in
the render (gambrel porch west, triple window and dormer east).

footprintProblem: wrong-shape

| Category | Score |
|---|---:|
| Massing | 3.5 |
| Openings | 3.5 |
| Features | 3.5 |
| Materials | 3.5 |
| Footprint | 2.5 |
| Mean | 3.3 |

Verdict: HELD

Pass-bar assessment: mean 3.3 < 3.5 and footprint 2.5 < 3, although no other
category is < 3 — bar not met. Footprint does not honestly reach 3: the
9.8x16.6 m / 163 m2 rectangle remains much deeper than the compact bungalow
in the photos, and unlike a documented absorbed section, the stepped rear
mass that now occupies the extra depth is an interpretation with no
nomination evidence for a rear addition of that form; the east canted bay
also projects beyond the footprint line. Strong address convergence does not
rescue shape fit.

## Largest remaining discrepancy

Plan/footprint reconciliation: stage 5 correctly stops carrying the full
16.6 m depth as main mass (compact 9.8x9.5 m body at the street, porch
integrated at its SW corner, rear extent stepped down and inset), so the
street front now composes as photographed — but the price is an invented
lower rear house-form mass, and the overall plan still does not match the
compact bungalow the nomination and photos describe. Secondary: the gambrel
porch face reads in the render more as a plain gable triangle with a dark
louvered rectangle than as stucco/stickwork with a wide louvered panel;
stickwork and knee braces are coded but barely legible; the dormer window is
gridded rather than 1/1; the corner entrance door under the porch is not
clearly legible; cross-gambrel west face is simplified.

Improved/regressed per fix:
- Re-massing within the footprint (compact body, integrated porch, stepped
  rear): improved — wide street-front composition restored, long-narrow
  read gone; the invented rear mass is the honest cost, recorded above.
- True gambrel porch roof/face with stickwork, louvered panel, battered
  pedestals, square piers, knee braces: improved — warped beige band and
  collapsed face eliminated, pedestals/piers read; stickwork/louvers still
  weak at render scale.
- Enlarged street dormer seated clear of the eave: improved — no longer
  tiny/half-buried, though its sash is gridded.
- Chimneys reduced to modest light stacks either side of the ridge with
  corbelled fireplace cap: improved — black oversized blocks gone.
- 1/1 sash (triple front as three 1/1 units) and angled canted bay with
  sash per face: improved in code and front elevation; canted bay barely
  visible from the render viewpoint and protrudes past the footprint.

Regression/detail check: opening regularity is maintained with no irregular
overlapping openings; sash simplification to 1/1 correctly removes muntin
grids rather than complicating regular windows; silhouette detail (gambrel,
dormer, chimneys, piers) is evidenced, with the rear mass the one labelled
invention. No stage-5 regression found beyond that labelled interpretation.

Next fixes: resolve the footprint itself (a footprint matching the compact
bungalow, or documentary evidence for the rear extent) — modelling alone
cannot lift footprint fit to 3 while the rear mass is invented; make
stickwork/louver and knee braces read, give the dormer 1/1 sash, and pull
the canted bay inside the footprint line or evidence its projection. Ship
held with quality and the reassigned/wrong-shape footprint noted honestly.
