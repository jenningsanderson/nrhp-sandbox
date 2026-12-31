---
nrhp_ref: '05001152'
name: Lewis-Card-Perry House
state: rhode-island
county: Washington
city: Westerly
address: 12 Margin St.
gers_id: a22b702c-6fb5-4d04-8a67-5f40c96e05d3
overture_version: 3
status: held
lon: -71.83237577
lat: 41.36849258
eave_height_m: 2.9
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001152.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001152.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001152
sculpt: sculpt.py
anchor:
  lon: -71.83237577
  lat: 41.36849258
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000dc4d4b0746f551c0fafe17192eaf4440ff65ad5747f551c05bcb097f2baf44407cb5a33847f551c0851ca55c2baf4440c405459847f551c020fb0f9f2aaf44407740232246f551c05c8fc2f528af444030f081c245f551c02cf180b229af444036de67a645f551c01481a09229af4440f4c0c76045f551c06d3c331c2aaf44409c4dec4644f551c0eb1b98dc28af444078d6c97443f551c04a4cab7c2aaf4440d149a58e44f551c0612c1dbd2baf444013c6055644f551c0b4b4ae2c2caf4440dc4d4b0746f551c0fafe17192eaf4440
  bbox:
  - -71.8324948
  - 41.3684345
  - -71.8322422
  - 41.3685943
publishable: false
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: unsure-match
review_status: stage-7 fix round applied after stage-5 re-judge HELD; awaiting re-judge;
  no score claimed
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: ca755e02-88e1-446f-8fb6-2e58f4400580
  judge_agent: e8f5563c-5c61-4a2e-8f52-980a5b37bd45
  fix_agent: e7cf46c0-c792-431c-a10b-1330e7bd5706
  rejudge_agent: b8b28730-fc83-4666-bd09-a67993f2b0a4
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05001152 — Lewis-Card-Perry House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `uv run python sculpt.py` exit 0 on
2026-12-30. Rendered with `pipeline/render_gltf_png.py` and compared with
the nomination text/photos. **Sculptor only — awaiting independent judge;
no score claimed.**

## Evidence (nomination Section 7 read; photos viewed where digitized)

- Small west-facing 1.5-storey gable house, 3 bays by 5 bays, large centre stone chimney, centre door in gable flank, small kitchen ell at north gable end set back from facade.
- Stone foundation, painted shingles/clapboards, cedar-shingle roof, plain box cornice/flat trim, 6/9 sash, solid plank door with iron strap hinges; oblique to Margin St on Pawcatuck riverbank.
- Photo 1 viewed (looking northeast): white walls, dark shingle roof, centre stone chimney, irregular window spacing, lower ell at left/north.

## Match decision

REASSIGNED: supplied candidates (6e287f24 etc., 105-117m from NRHP point) are an identical 105.6m2 row across the Pawcatuck in Connecticut and are rejected wrong-building. NRHP point (-71.856588,41.368670) is ~2km west of 12 Margin St; published listing coordinate 41.368789,-71.832467. Chosen a22b702c v3 area ~198m2 h6.18, nearest riverbank footprint to that coordinate (32m centroid), oblique outline converging with text; merged house+ell/carriage extent, identity provisional/unsure. Rejected 34a6ec14 (54m, axis-aligned) and east-side Beach St houses.
Chosen GERS a22b702c-6fb5-4d04-8a67-5f40c96e05d3 (Overture version 3, area
196.9m2). Anchor = footprint ring vertex-mean
(-71.83237577, 41.36849258), never the NRHP point
(-71.85658832299998, 41.36866999000006).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 3.1m/ridge 6.0m from 1.5 storeys in Photo 1; Overture height 6.18m corroborates ridge.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is plain bands/discs, not modelled text.

## Stage-5 fix round (2026-12-31)

Independent judge HELD (see JUDGE.md); concrete fixes applied in `sculpt.py`,
candidate copied to `rounds/stage-5.gltf`, `render.png` facing the principal
facade and compared with nomination text/photos. Status remains held,
publishable false, no scores claimed.

- North kitchen ell shrunk, lowered (eave 2.35m) and set back 1.6m from the
  west facade plane; main eave/ridge lowered to 2.9/5.4m per Photo 1.
- West facade legible: centre plank door with strap hinges, 2+2 irregular 6/9
  glass sash, stone steps/foundation, basement light; gable-end and ell windows.
- Large stone centre chimney (stone material), white painted shingle/clapboard
  walls; explicit base colours, segmented walls.
- Deferred (not rejected): independent identity confirmation - unsure-match
  remains, so status stays held.

## Stage-7 fix round (2026-12-31)

Second fix iteration after stage-5 re-judge HELD (3.10; see JUDGE.md, not
edited here). Candidate copied to `rounds/stage-7.gltf` (hash-identical),
`render.png` facing the west facade and compared with Photo 1 / Section 7.
Status remains held, publishable false, no scores claimed. Footprint, GERS
and anchor unchanged; stage-5 colours, panelization and opening offsets kept.

- Kitchen ell roof separated from the main roof plane: ell eave/ridge
  lowered 2.35/3.9m -> 2.05/3.1m against main 2.9/5.4m, plan inset to
  v=-2.3..1.3 and started 0.15m clear of the main gable with a low flashing
  step, so the small set-back ell reads as its own stepped volume.
- Identity/footprint hold unchanged and not claimed resolved: unsure-match,
  reassigned by published coordinate/riverbank outline only; status held.

## Judge reviews

# Judge — 05001152 Lewis-Card-Perry House (Rhode Island, Washington County, tranche W1)

Final scores: 2.5/3/2.5/3/2 = 2.60
Verdict: HELD
Largest discrepancy: The small north kitchen ell renders as a large blank gabled block dominating the house, while the documented west 5-bay facade is not visible.
footprintProblem: unsure-match

Independent critical judge; did not sculpt this model. Evidence: README match decision, nomination Section 7 text in cache-washington-1, main photo(s) where digitized, and render-05001152.png. Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3.

## Justification

- Massing 2.5/5: 1.5-storey gable house with centre chimney and north ell is the right type (Section 7: 'small, west-facing, one-and-one-half-story... three bays by five bays... small kitchen ell... set back'). Render is end-on: ell is too wide/tall and foreground-dominant, main roof too steep/tall for Photo 1's low eaves.
- Openings 3/5: Code has centre plank door flanked by two irregularly spaced windows each side, matching text/Photo 1 (4 tall 6/9 sash + centre door). None read in render; ell and gable ends are blank.
- Features 2.5/5: Centre stone chimney present but small/offset-looking in roof; stone foundation, box cornice, strap-hinge plank door and ell setback do not read.
- Materials 3/5: White/pale walls and dark cedar-shingle roof approximate Photo 1; painted shingle/clapboard distinction and stone chimney/foundation are flat beige/grey.
- Footprint 2/5: README: reassigned, NRHP point ~2km in error, identity by published coordinate/oblique riverbank outline only, 196.9m2 merged house+ell/carriage extent — provisional/unsure-match. That uncertainty caps footprint below pass bar.

## Regression / detail pass

No invented ornament; regression is proportion — a 'small' set-back ell became the largest readable volume, inverting Photo 1 hierarchy. Irregular facade spacing is documented and correctly not regularised in code, but invisible in render.

## Concrete fixes

1. Shrink/lower north ell, set it back from west facade plane, and lower main eave/ridge toward Photo 1 proportions.
2. Verify/render west elevation: centre door, 2+2 irregular 6/9 windows, stone steps/foundation must read; add gable-end windows if documented.
3. Confirm identity independently (address, riverbank oblique, aerial footprint vs 3x5-bay plan) — unsure-match must resolve before PASS; stone-texture centre chimney larger.

## Independent re-judge — stage-5

Re-judge scores: 3.5/3.5/3/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: Identity remains unsure-match on a merged house/ell/carriage outline, and the kitchen ell still merges into the main roof plane rather than reading as a small set-back ell.
footprintProblem: unsure-match

Justification: Massing 3.5: lowered 1.5-storey gable block and shrunk/set-back north ell correct the stage-3 hierarchy inversion against Photo 1 and Section 7 'small, west-facing, one-and-one-half-story... small kitchen ell... set back', though the ell roof still continues the main slope. Openings 3.5: centre door flanked by two irregularly spaced windows each side now reads on the west facade, with gable-end/ell windows and basement light; 6/9 sash subdivision does not read (panes render 2x2). Features 3: large centre stone chimney, stone foundation/steps and strap-hinge bands are present, but the door's pale panel is unexplained, box cornice is a thin line, and the chimney cap renders speckled white. Materials 3.5: white painted shingle/clapboard walls, dark cedar-shingle roof and grey stone match Photo 1 better than stage-3 beige, with no shingle/clapboard texture distinction. Footprint 2: reassigned identity by published coordinate/riverbank oblique only, NRHP point ~2 km in error, 196.9 m2 merged extent, explicitly deferred — unsure-match caps this below the pass bar; no ornament regression.

## Independent re-judge — stage-7
Re-judge scores: 3.5/3.5/3/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: Identity remains unsure-match on a merged house/ell/carriage outline, capping the model below the pass bar.
footprintProblem: unsure-match
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.

Justification: Candidate hash verified identical to rounds/stage-7.gltf. Massing 3.5: the stage-7 fix succeeds — the small north kitchen ell now reads as its own lower, set-back volume with its roof plane separated from the main roof by a clear step, against the 1.5-storey gable main block in Section 7/Photo 1, though the main roof plane still dominates the render. Openings 3.5: centre door flanked by two irregularly spaced windows each side reads on the west facade, with gable-end/ell windows and basement light; 6/9 sash subdivision does not read. Features 3: large centre stone chimney, stone foundation/steps and strap-hinge bands are present, but the chimney cap is an oversized white slab, box cornice is a thin line, and the door panel is schematic. Materials 3.5: white painted shingle/clapboard walls, dark cedar-shingle roof and grey stone match Photo 1, with no shingle/clapboard texture distinction and no regression from stage-5. Footprint 2: reassigned identity by published coordinate/riverbank oblique only, NRHP point ~2 km in error, 196.9 m2 merged extent, explicitly unresolved — unsure-match caps this below the pass bar.
