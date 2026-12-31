---
nrhp_ref: '11000097'
name: Durlacher House
state: wyoming
county: Albany
city: Laramie
address: 501 S 5th St
gers_id: 6f690694-164c-41be-a97f-4a6e8e204e4f
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: wrong-shape
lon: -105.58568425
lat: 41.314142475
eave_height_m: 6.7
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000097.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000097.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000097
sculpt: sculpt.py
anchor:
  lon: -105.58568425
  lat: 41.314142475
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0 (wyoming-matches.json, named 'Turtle Rock')
  footprint_version: 3
  footprint_wkb_hex: 01030000000100000005000000dfc897ab7a655ac02bee89bf37a84440f6bc76c47c655ac001cb000638a8444043fbfd077d655ac0b09696ec33a844402c071fef7a655ac0ce812f9633a84440dfc897ab7a655ac02bee89bf37a84440
  bbox:
  - -105.5857563
  - 41.3140743
  - -105.5856122
  - 41.3142097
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
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
publishable: false
---

# 11000097 - Durlacher House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf` and `rounds/stage-5.gltf`; `candidate.gltf` equals stage 5, hash-verified; stages 1-3 retained byte-identical as judged). Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with nomination photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING RE-JUDGE** (stage-5 fix), publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text fetched to shared cache 2026-12-30; Section 7 read, photos embedded in Text PDF viewed (Photos PDF placeholder PNG, not used). 1878 two-and-a-half-story Queen Anne residence (nomination: Durlacher Residence), faces west at 5th/Custer, roughly square irregular plan, sandstone foundation, stuccoed-brick first story, coursed wood-shingle upper floors with flared wall and story moldings. Steeply pitched hipped gray asphalt roof, three lower cross gables (west dominant, north Palladian grouping, east smaller), open eave, bracket cornice returns, scalloped shingle gable ends. Wraparound west-to-north porch, turned spindle posts, diagonal NW-corner entrance gable, arched 4-light west window, elliptically arched 2-over-2 first-story windows, Queen Anne stained-glass windows, south stuccoed-brick chimney, east 1-story hipped ell with chimney/porch.

## Match decision / footprintProblem evidence

Top candidate 6f690694 v3 is point-in-footprint, named 'Turtle Rock' (current occupant; nomination notes financial-institution use), OSM+Microsoft ML, 12.1x15.1 m. Identity firm by point+address, but outline is a plain tilted rectangle merging wraparound porch, cross-gable projections and east ell — footprintProblem single value `wrong-shape`. Overture height 3.98 m disregarded (2.5-story house). Anchor ring vertex-mean, never NRHP point.

## Stages

1 Massing: footprint prism to 6.7 m, steep main hip, west/north/east cross gables, west+north porch roofs, NW entrance gable. 2 Openings: arched west window, upper pairs, gable Queen Anne windows, NW door, north 4 bays + Palladian, south 5 bays, east windows/ell door. 3 Materials: spindle porch posts, story molding, cornice band, sandstone foundation, south+east chimneys, shutters. Rendered SW and viewed: hip+cross-gable silhouette, porch wrap, arched south windows, chimney read against photos.

## Palette / heights

Pale sage shingle/stucco (clapboard texture carries colour), gray asphalt roof, dark-green sash. Heights photo-estimated: eave 6.7 m, ridge 10.4 m.

## Gaps / unmodelled

Complex flagged unmodelled: outdoor staircase/landing, shed dormers, Eastlake bargeboard/scroll detail, stained-glass colours, iron fence/sign/non-contributing shed. Diagonal entrance approximated axis-aligned.

## Stage 5 (judge fix, pending re-judge)

Stage-3 judge: HELD, mean 3.00, footprint 2.5, footprintProblem `wrong-shape` (single value retained until the outline itself is corrected; FOOTPRINTS and ring vertex-mean anchor unchanged). Fixes implemented by hand in `sculpt.py` (`stage>=5` branch only; stages 1-3 reproduce byte-identical, stage 3 sha256 `ce97b0c2...`): all three cross gables projected as real wall volumes proud of their facades with gable roofs carried to the projection faces and gable-end windows on those faces (west dominant Queen Anne pair + arched 4-light + upper pair/shutters; north Palladian centre arch with hopper sidelights; east smaller pair above the ell); NW entrance gable joined to the wraparound porch by west+north porch decks, eave plate, fascia and posts to the deck, steps landing on the deck; wall materials split at the story molding -- gray stuccoed-brick first story (incl. projections) below, coursed wood-shingle upper floors above (clapboard texture carries the sage colour) with flared shingle skirt; east ell modelled as a distinct one-story hipped volume inset within the rectangle (stucco walls, own hip roof, eave fascia, flat porch with posts, steel door, ell chimney). Rendered NW (photo viewpoint)/SW/E/SE with `render_fit.py` and viewed against the nomination photo: projected gables, Palladian grouping, porch wrap/deck/steps and stucco/shingle split read; ell hip is largely screened by the east projection from due east and reads best from SE. Caveats: diagonal entrance still approximated axis-aligned, stucco tone renders darker than photo, outline remains the plain merged rectangle. **Pending independent re-judge**; held until then.

## Judge reviews

# Judge review — 11000097 Durlacher House (stage 3)

Independent judge (did not sculpt; no sculpt/README/index touched).
Evidence re-read: nomination Section 7 (cached Text; Durlacher
Residence, 501 S. 5th St.) + `render.png` + `sculpt.py`/`README.md`.
Bar: mean ≥3.5, no category <3, footprint ≥3. Ship-everything:
shipped either way, verdict recorded honestly.

Identity / footprintProblem: `wrong-shape` — confirmed. Identity is
firm (point-in-footprint `6f690694-164c-41be-a97f-4a6e8e204e4f` v3,
named 'Turtle Rock', current occupant; nomination notes
financial-institution use), but the 12.1×15.1 m plain tilted rectangle
merges the wraparound porch, cross-gable projections and east ell of a
house Section 7 calls "roughly square in plan, but irregularly
shaped" — outline does not match the building's actual plan.
Anchor is footprint ring vertex-mean, never NRHP point.

Verified: `candidate.gltf` == `rounds/stage-3.gltf`, sha256
`ce97b0c220823fd9a9f4a3d1697249d5ba06db53ba00da80c7851f997bd5230d`.

Scores: massing/roof 3.0, openings/bays 3.5, features 3.0,
materials/color 3.0, footprint fit 2.5
Mean: 3.00

Verdict: **HELD** (mean 3.00 < 3.5 and footprint 2.5 < 3; shipped
with quality noted per ship-everything).

What reads: 2.5-story massing, steep hipped gray roof, arched
elliptical first-story windows on the south, regular upper bays,
west porch with spindle posts, story molding + cornice + sandstone
foundation bands, south chimney.

## Largest remaining discrepancy

Cross gables do not project: in the render the west dominant cross
gable is a flat triangle laid on the hip slope with no projecting
gable face or Queen Anne window, the north Palladian grouping and east
smaller gable do not read, and the diagonal NW entrance gable floats
detached from the porch wrap with detached steps. Walls are one
uniform sage — the stuccoed-brick first story vs coursed wood-shingle
upper floors (flared) split in Section 7 is absent — and the east
one-story hipped ell/stair remain unmodelled inside the wrong-shape
rectangle.

Fixes for a stage 4+: project all three cross gables as real volumes
with gable-end windows (west dominant, north Palladian three-window
grouping, east smaller); join the NW entrance gable/steps to the
wraparound porch; split wall materials at the story molding
(stucco below, shingle above); model the east ell as a distinct
one-story hipped volume inset from the rectangle, flagging the
footprintProblem `wrong-shape` until the outline itself is corrected.

## Re-judge (stage 5)

Independent re-judge (did not sculpt; only this JUDGE.md appended).
Evidence: NPS nomination Text Section 7 re-read this pass (1878
two-and-a-half-story Queen Anne, roughly square but irregular plan,
stuccoed-brick first story, coursed wood-shingle upper floors flared,
steep hipped gray asphalt roof with three lower cross gables — west
dominant, north Palladian grouping, east smaller — wraparound
west-to-north porch with diagonal NW entrance gable, arched 4-light
west window, elliptically arched first-story windows, south chimney,
one-story hipped east ell with chimney/flat porch); no photo claim
made this pass. Also `render.png`, `sculpt.py`, `README.md`, stage-3
judge above. Bar: mean ≥3.5, no category <3, footprint ≥3.
Ship-everything: shipped either way, verdict recorded honestly.

Identity / footprintProblem: `wrong-shape` — single allowed value,
confirmed unchanged. Identity firm (point-in-footprint
`6f690694-164c-41be-a97f-4a6e8e204e4f` v3, named 'Turtle Rock'), but
the plain tilted rectangle still merges wraparound porch, cross-gable
projections and east ell; stage-5 inset ell/projections improve the
model inside the outline, they do not correct the outline itself.
Anchor is footprint ring vertex-mean, never NRHP point.

Verified: `candidate.gltf` == `rounds/stage-5.gltf`, sha256
`a13c544d9809f8d9b6577a797aaec7df751d6b50a9fd09ccf1c28552004e95e7`;
stage 3 retained at `ce97b0c2...` as previously judged.

Scores: massing/roof 3.5, openings/bays 3.5, features 3.5,
materials/color 3.5, footprint fit 2.5
Mean: 3.30

Verdict: **HELD** (mean 3.30 <3.5 and footprint 2.5 <3; no category
<3; shipped with quality noted per ship-everything).

What reads now: west and north cross gables project as real volumes
with gable-end windows (Queen Anne pair, Palladian centre arch with
sidelights); NW entrance gable is joined to the wraparound porch by
deck, posts and steps landing on the deck; wall split at the story
molding (stucco below, sage shingle above) is legible; steep hip,
arched first-story windows and south chimney retained; east ell is a
distinct inset hipped volume with porch/door/chimney in script
(screened in this NW render).

## Largest remaining discrepancy

The footprint itself: the plain merged rectangle still does not match
the irregular plan Section 7 describes, so footprint fit stays 2.5
and the model cannot clear the bar until the outline is corrected.
Secondarily, first-story stucco renders dark slate-gray (near roof
tone) rather than stuccoed brick, the diagonal NW entrance remains
axis-aligned, and scalloped shingle/Eastlake/stained-glass detail is
absent.

Regression check vs stage 3: none found. Massing, features and
materials each improved (3.0→3.5: projected gables, joined porch,
inset ell, stucco/shingle split), openings held at 3.5, footprint
unchanged at 2.5 with `wrong-shape` retained.
