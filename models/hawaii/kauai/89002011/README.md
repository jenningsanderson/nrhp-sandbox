---
nrhp_ref: 89002011
name: US Post Office--Lihue
state: hawaii
county: Kauai
city: Lihue
address: 4441 Rice St.
gers_id: 108e6e84-6272-45fa-9e5a-156dc790e01f
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; merged 7682.8m2 civic-complex footprint; post-office sub-massing
  only, footprint fit low by design
lon: -159.36863238333333
lat: 21.975758483333333
eave_height_m: 3.9
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89002011.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89002011.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89002011
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 1.5
  footprint_fit: 1.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; merged 7682.8m2 civic-complex footprint; post-office sub-massing
    only, footprint fit low by design
  sculptor_agent: f7263cb5-3bae-4093-9023-4409a8e3f1db
  judge_agent: 7a02a3cc-9ed3-4c5b-8160-4ef76f6c122b
  fix_agent: 54ab0c24-175b-46dc-a89e-569a23764dac
  rejudge_agent: 7747475d-7935-48aa-8bbd-b0fafa741b25
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -159.36863238333333
  lat: 21.975758483333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000006193eb5cc7eb63c0845f8f2edbf93540fedfc787cfeb63c0091456cfeef935402ada6674d1eb63c0d80fb1c1c2f93540d921fe61cbeb63c056d86729b4f9354012ea33b1caeb63c072721afdc3f93540e1a58a98c8eb63c04576eff2bef935406193eb5cc7eb63c0845f8f2edbf93540
  bbox:
  - -159.3693182
  - 21.9754053
  - -159.3680863
  - 21.9763002
publishable: false
---

# 89002011 — US Post Office--Lihue (Lihue Main Post Office)

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf` plus `stage-5.gltf` (judge fix round).
Stage-5 = candidate, hash-identical to a fresh no-arg run. Judge review
in `JUDGE.md` (HELD, see below).

## Evidence (Section 7 + continuations read; photos viewed in Text PDF)

**Photos PDF is not digitized (placeholder).** Photos used are inside the
100-page Text PDF: site plan p.50, 1988 Photos 1–3 pp.51–55, and 2016
amendment Photos 1–5 pp.71–75 (north/west/east/rear elevations). Labelled
honestly here and in `sculpt.py`.

- "one-story reinforced concrete building on a slightly raised concrete slab
  foundation… central salient with three bays, and flanking wings with one
  window bay in each"
- Lobby "projects four feet beyond the flanking wings"; upper central portion
  "recessed thirteen feet behind the wings"; "red mission tile shed roof…
  rises rearward to the recessed gable end"; "tile-clad gable roof covers the
  central section while the stepped-down wings are covered by tile-clad shed
  roofs"
- Gable end: "circular opening covered by bronze louvers", below it bronze
  letters "United States Post Office Lihue Hawaii"; square columns "painted
  white with red bases"; wings "painted red from grade to the top of the
  foundation slab and white to the sloping edge of the tile roof"; exposed
  outlookers; octagonal bronze lanterns; concrete cheek blocks.
- West side six bays; rear late-1970s addition with flat tar roof and enclosed
  loading dock west.
- Site plan dimensions: building **63.5 ft wide × 65 ft + 54 ft addition**
  (19.4 × 36.3 m), Rice St north, Kele St west — geometry sized from this,
  not from the footprint.

## Match decision / merged-footprint flag (held-candidate, prominent)

Chosen GERS `108e6e84-6272-45fa-9e5a-156dc790e01f` (OSM, point-in-footprint)
is a **7,682.8 m² merged civic-complex polygon** (127×99 m) — it is not the
post office. Second candidate `6f5e00d1…` "Civic Center" (5,300.7 m²) is
likewise merged. The whole merged polygon is deliberately **not** extruded.
Only the post-office sub-massing is modelled, placed at/near the NRHP point
in the NW part of the merged polygon (frame u at −18° along Rice St facade,
front v=42, rear v=5.7, u −64.7…−45.3 in anchor-local metres), anchored at
the merged footprint ring vertex-mean (−159.36863238333333, 21.97575848333333)
for placement only. Footprint fit will score low honestly; identity/form are
from nomination + site plan + photos.

## Model / stages / palette / heights

1. Massing: raised central section + tile gable, projecting lobby + tile shed
   roof, stepped shed-roof wings, rear addition + flat roof + loading dock.
2. Openings: 3 front glass bays + square columns, wing front bays, west
   six bays, east bays, addition door/vents.
3. Refinement: circular gable louver, lettering band (text not modelled), red
   base bands + column bases, cornice, outlookers, side vents, entry
   step/cheek blocks/lanterns. Rendered and compared with 1988 Photo 2 /
   2016 Photo 1; addition roof changed red→flat-tar trim and segmented shed
   roofs replaced with single quads after render review.

Palette: white-painted concrete (stucco), red mission tile, bronze accent.
Heights: lobby/wing eave 3.9 m, central gable total 7.6 m — photo proportion
+ one-story section; plan from site plan above. Gaps/inference: exact
central/wing width split from photos, lettering/sign text not modelled,
interior sculpture excluded. East side is six documented niches (stage 5).

## Judge summary + stage 5

Independent judge (see `JUDGE.md`, unedited): **HELD**, scores 3.0/3.0/3.0/3.0/1.5 = 2.70.
Fix instructions applied in stage 5 as follows; no score is claimed for
stage 5 until independent re-judge.

5. Fix round (stage-5, after judge HELD 2.70): east side rebuilt as six
   equally spaced niches per Section 7 p.6 (second from front
   single-section, others two-section bronze sash, sills; "partly inferred"
   claim removed — it was contradiction, not inference); outlookers rebuilt
   as exposed concrete members extending ~4 ft (1.22 m) beyond both side
   walls under extended wing shed roofs; rear addition stepped (lower
   portion at original eave height on wing planes, upper at shed-roof top
   on central planes) with dark flat tar roofs, four louvered vents in the
   upper east portion (four more in the west workroom wall per text) and
   east metal door, rear left plain; front glass bays subdivided into
   vertically paired six-light sash. Footprint fit remains capped low by
   the merged polygon — held-candidate flag kept, score not inflated.
   Rendered vs 1988/2016 photos. Awaiting re-judge; held/provisional.

## Judge reviews

# Independent Judge — 89002011 US Post Office--Lihue

Sculptor agent id: f7263cb5-3bae-4093-9023-4409a8e3f1db
Judge agent: 7a02a3cc-9ed3-4c5b-8160-4ef76f6c122b (independent)

## Method / evidence

Read Section 7 first (Text PDF p.3 + continuations pp.4–6): one-story
reinforced-concrete Mission Revival, central salient with three bays
projecting 4 ft beyond flanking one-bay wings, upper central portion
recessed 13 ft behind wings, red mission-tile shed roof over the lobby
rising to a recessed gable end with circular bronze-louver opening and
bronze lettering, tile gable over central section, stepped-down tile
shed-roof wings with exposed outlookers extending 4 ft beyond side walls,
square columns white with red bases, wings red to top of slab then white,
west side six bays, east side six equally spaced niches, late-1970s rear
addition with flat tar roof, stepped heights, four louvered vents and a
loading dock. Photos are in the Text PDF (no separate Photos PDF): 1988
Photos 1–3 at pp.51–55 and 2016 amendment photos (p.80 viewed), site plan
p.50 (63.5 ft wide, 65 ft + 54 ft addition). Rendered `candidate.gltf`
with `pipeline/render_gltf_png.py` plus multi-azimuth sheet vs those
photos. Footprint fit vs candidates.json: chosen 108e6e84, OSM,
7,682.8 m² merged civic-complex polygon, 127×99 m extent, point-in-
footprint. README checked only after evidence/render pass.

## Scores

- Massing 3.0/5: front salient/wings/gable read recognizably against the
  1988 front photo, but the rear addition is a plain tall block (4.6 m
  walls + slab) that dominates the model and ignores the documented
  stepped lower/upper addition heights; wing shed roofs and central gable
  intersections are crude.
- Openings 3.0/5: three front glass bays, wing front bays and six west
  bays are present, but the east side has only four bays where Section 7
  is explicit — six equally spaced niches. README/sculpt call this
  "partly inferred rhythm"; it is not inference, it is contradiction.
  Front bays also lack the documented vertically-paired six-light sash
  subdivision.
- Features 3.0/5: circular gable louver, lettering band, red column bases,
  lanterns, cheek blocks and cornice are present in kind; outlookers are
  six 0.5 m tokens on the front edge, not the exposed concrete outlookers
  extending 4 ft beyond the side walls, and are invisible in render.
- Materials 3.0/5: white concrete, red mission tile and red base band are
  right; the addition's flat tar-composition roof is rendered as a cream
  trim slab, the wrong material read for the largest roof plane in plan.
- Footprint fit 1.5/5: low by construction, as flagged. Model plan
  (~19.4×36.3 m, ~704 m²) is ~9% of the merged 7,682.8 m² polygon; it is
  a site-plan-sized sub-massing placed inside a civic-complex footprint,
  not a fit to that footprint. Honest, but it cannot pass a footprint bar.

Final scores: 3.0/3.0/3.0/3.0/1.5 = 2.70

Largest discrepancy: footprint — the modelled building occupies roughly a
tenth of the matched merged polygon, so footprint fit is 1.5 however good
the sub-massing; within the geometry, the four-bay east side against six
documented niches is the largest evidence error.

## Regression / detail pass

- Window/bay regularity: front three equal bays and west six bays keep
  rhythm; east side breaks the documented six-niche rhythm with four
  unevenly spaced panels.
- Silhouette details: tile shed + recessed gable + circular louver read
  correctly from the front; outlookers (a named silhouette detail) are
  effectively absent; addition slab edge overstates a parapet the text
  does not give it.
- Complexity without evidence: lantern/cheek-block approximations are
  documented features, acceptable; the addition's uniform tall block is
  simplification against evidence, not invention.

Identity: building identity is certain (4441 Rice St, point-in-footprint,
site plan and photos agree); the footprint identity is a merged civic
complex, not the post office — noted separately from the geometry verdict.
Even with identity granted, footprint fit and the east-bay error hold it.

Verdict: **HELD**

## Fix instructions for sculptor

1. Rebuild the east side as six equally spaced window niches per Section 7
   p.6 (second from front single-section, others two-section bronze sash);
   remove the "partly inferred" claim.
2. Model outlookers as exposed concrete members extending ~4 ft beyond
   both side walls under the wing shed roofs, visible in side render.
3. Step the rear addition (lower portion at original eave height, upper at
   shed-roof top), add its four louvered vents and east metal door, and
   give it a dark flat tar roof material, not cream trim.
4. Subdivide front glass bays into vertically paired six-light sash.
5. Footprint fit remains low until the merged polygon is split or a true
   post-office footprint is matched; keep the held-candidate flag and do
   not inflate the score.

## Independent re-judge — stage 5

Re-judge agent: 7747475d-7935-48aa-8bbd-b0fafa741b25 (independent; sculpted/fixed none of this tranche)
Method: Section 7 + 2016 amendment front photo re-read/viewed (1988 photos in
Text PDF washed out); candidate (= stage-5, hash-identical) rendered
multi-azimuth beside stage-3; footprint vs candidates.json 108e6e84 (OSM merged
civic complex, 7,682.8 m², 127×99 m, point-in-footprint).

- Massing 3.5/5: front salient/wings/recessed gable read against the photo and
  the rear addition is now stepped (lower at eave height, upper at shed-roof
  top); addition remains a large blank mass and roof intersections are crude.
- Openings 3.5/5: east side is now six equally spaced niches (second from front
  single-section, others two-section) per Section 7, west six bays kept, front
  glass bays subdivided into vertically paired six-light sash; wing front bays
  remain plain panels.
- Features 3.5/5: outlookers now extend ~4 ft beyond both side walls under
  extended wing shed roofs and are visible in side/top views; circular gable
  louver, lettering band (unlettered), red column bases, addition vents and
  east metal door present.
- Materials 3.5/5: white concrete, red mission tile, red base band correct;
  addition roofs now dark flat tar, not cream trim.
- Footprint fit 1.5/5: cap unchanged and honest — site-plan-sized sub-massing
  (~704 m²) inside a merged 7,682.8 m² civic-complex polygon is not a fit to
  that footprint.

Re-judge scores: 3.5/3.5/3.5/3.5/1.5 = 3.20

Largest discrepancy: footprint — modelled building is roughly a tenth of the
matched merged polygon.
Regression vs stage-3: none; east niches, outlookers, stepped tar-roofed
addition and front sash subdivision all improved on stage-3.
Identity: building identity certain (4441 Rice St, point-in-footprint, site
plan/photos agree); footprint identity is a merged civic complex, not the post
office — separate from geometry.
Verdict: **HELD** (footprint fit 1.5 < 3 critical bar; mean 3.20 < 3.5)
Remaining fix: split the merged polygon or match a true post-office footprint;
no geometric fix lifts this cap — do not inflate FP.
