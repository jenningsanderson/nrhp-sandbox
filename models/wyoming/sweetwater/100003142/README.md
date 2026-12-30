---
nrhp_ref: '100003142'
name: Outlaw Inn
state: wyoming
county: Sweetwater
city: Rock Springs
address: 1630 Elk St.
gers_id: aa55c2c6-0253-4e20-82de-75968e031086
status: held
lon: -109.22967634285715
lat: 41.612352921428574
eave_height_m: 4.9
total_height_m: 9.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100003142.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100003142.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100003142
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 2.5
  - 2.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
    iteration continues; merged/oversize outline
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -109.22967634285715
  lat: 41.612352921428574
  method: footprint-ring-vertex-mean (primary footprint)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 0103000000010000000e000000aa2c0abba84e5bc08721286d60ce4440d324c2d0b44e5bc08953f71274ce44408be255d6b64e5bc04323337271ce4440b8fbc165ba4e5bc0c102983270ce444001cb0006b84e5bc02ed6260461ce44407726d98fb94e5bc0e8a562635ece44400da7cccdb74e5bc01f97827f5bce444008910c39b64e5bc0e863e3665dce4440923534afb44e5bc0a1b71dbf5cce44409e9ed21cb44e5bc0ba8f920d5ace44403392f3b4b24e5bc0c509021a5bce44401935046cac4e5bc07fd93d7958ce444049320631ab4e5bc0e2a6abe05cce4440aa2c0abba84e5bc08721286d60ce4440
  bbox:
  - -109.2301268
  - 41.612075
  - -109.2290485
  - 41.6129173
publishable: false
held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues; merged/oversize outline
---

# 100003142 - Outlaw Inn

Bespoke sculpt.py, no arguments, final = stage 5 exactly (clean standalone, no args). rounds/stage-1/2/3/5.gltf,
candidate = stage 5 (hash-identical to rounds/stage-5.gltf), render.png photo viewpoint. No generator/textures.
Index/county README/JUDGE not touched.

## Evidence

1965-66 Whitaker & Hall, 100 rooms, triangular 3 wings around covered atrium/skylights, rear NE 287x46ft, NW/SE 176/168x46ft, entry SW, 2-story shed roofs 2:12 eaves 8ft, brown lomastone rubble, aluminum glass, massive gable porte-cochere on 5 stone piers/trusses, glass entry central stone pier, drive-up door+full glass rooms, south kitchen/liquor projection. Text photos/figures viewed; Photos PDF not digitized.

## Match decision / footprintProblem

aa55c2c6 v2 named BEST WESTERN Outlaw Inn, point-in, overlap 1.00, 4760m2 triangle vs 3080m2 building. footprintProblem: merged/oversize incl porte-cochere/shelters; Overture height 5.85 understates peak; anchor unverified. Laundry/garage excluded/unmodelled.
Chosen GERS: aa55c2c6-0253-4e20-82de-75968e031086 v2.

## Stages

1 massing in footprint; 2 openings/features; 3 materials/refinement (=candidate).

## Palette / heights

Wall [0.48, 0.34, 0.24, 1] roof [0.70, 0.56, 0.40, 1] accent dark glass/timber [0.16, 0.20, 0.25, 1] texture stone;
eave 4.4m total 9.5m (documented where stated, else photo estimate).

## Gaps / unmodelled

Atrium interior/pool simplified to raised roof; bay rhythm approximated; sign unmodelled. Anchor unverified, never NRHP point.

## Stage 5 fix round (HELD stage3 mean 2.20, PENDING-REJUDGE)

Judge largest discrepancy: modelled triangle ~55% larger than documented
building, two-level section illegible. Fixes: massing rebuilt as documented
46 ft (14 m) deep wing strips inside the oversize outline (rear 287 ft,
NW 176 ft, SE 168 ft, west drive-up wing, south kitchen/liquor solid-stone
stretch), FOOTPRINTS unchanged and outline recorded as including
porte-cochere/shelters; shed-roof section low outer eave 2.7 m (8 ft) rising
2:12 to 4.9 m courtside, extended eaves + exposed beam ends, pale
tar-and-gravel roof; regular full-height aluminium/glass drive-up room fronts
outside and two courtside levels inside; atrium as three slopes to a central
point with two skylight rows per slope (not a slab); porte-cochere rebuilt
with five massive stone piers, dark exposed trusses/king posts, glazed entry
with central stone pier; brown lomastone wall palette (wall texture carries
colour, white baseColorFactor). Regression/detail check: room rhythm regular,
no signage invented, no chimneys/dormers. footprintProblem: too-big
(merged/oversize outline; laundry/garage excluded). Gaps: atrium interior/
pool not modelled, bay count approximated from wing lengths, anchor unverified.

## Judge reviews

# 100003142 — Outlaw Inn — Stage 3 Judge Review

Independent judge: this review was written by a separate critical judge who did not sculpt this model, scoring stage 3 unchanged against the cached nomination Section 7 text and photos (or labelled substitute evidence where noted). `candidate.gltf` was verified byte-identical to `rounds/stage-3.gltf` (md5 match) before scoring. Ship-everything / honest-quality rules apply: a HELD verdict records quality, it does not withhold the model.

## Evidence summary

Cached Text PDF Section 7 + figures/photos in the Text PDF (Photos PDF not digitized). 1965-66 Whitaker & Hall motel: 100 rooms, three wings forming a triangular covered atrium with skylights, two-story shed roofs at 2:12 with 8 ft eaves, brown lomastone rubble veneer, aluminium storefront glazing, massive gabled porte-cochere on five stone piers with exposed trusses, fully glazed entry around a central stone pier, drive-up rooms with full-height glass, south kitchen/liquor projection; documented footprint 33,156 sq ft (about 3,080 m2). The matched Overture outline is a 4,760 m2 triangle including porte-cochere/shelters; laundry/garage are excluded and unmodelled.

Identity flag: merged

footprintProblem: too-big

## Scores

| Category | Score |
|---|---|
| Massing | 2.5 |
| Openings | 2.0 |
| Features | 2.5 |
| Materials | 2.0 |
| Footprint | 2.0 |
| Mean | 2.20 |

Verdict: HELD

Pass-bar assessment: FAIL — mean 2.20 is below the 3.5 pass bar; categories below 3 and/or footprint fit below 3 are noted in the table above (pass bar requires mean >= 3.5, no category < 3, footprint >= 3).

## Largest discrepancy

Footprint/massing scale: the modelled triangle is roughly 55% larger in area than the documented building, so wings read as vast flat slabs and the two-story courtside massing collapses into a single-storey-looking plate — the building's low but distinctly two-level shed-roof section is not legible.

## Other discrepancies

- Walls render flat grey, not brown lomastone rubble; stone piers render as thin grey posts, losing the massive rubble piers and exposed timber trusses of the porte-cochere.
- Openings are sparse, small and dark: no aluminium storefront rhythm, no full-height drive-up room glass, and the glazed entry with central stone pier is not readable behind the porte-cochere.
- Atrium is a raised flat slab with scratch-like skylight lines rather than a covered courtyard volume between the three wings.
- Roof planes read as uniform brown slabs; the intersecting 2:12 shed roofs, extended eaves and exposed beam ends are absent.

## Fixes

1. Shrink the modelled massing to the documented wing dimensions (rear about 287x46 ft, NW/SE about 176/168x46 ft) inside the oversize outline, or rematch/repair the footprint; record the outline as including porte-cochere/shelters.
2. Give wings a readable two-level section with continuous aluminium/glass room fronts on both courtside and drive-up elevations.
3. Rebuild the porte-cochere with five massive stone-clad piers, exposed trusses and a glazed entry wall with central stone pier.
4. Change wall material to brown rubble stone and roof to pale tar-and-gravel shed planes with extended eaves/beam ends; model the atrium as a skylit volume, not a slab.

## Re-judge (stage 5)

Independent critical re-judge (not the sculptor/fixer), scoring stage 5 unchanged against cached Section 7, figures and photos. Verified `candidate.gltf` is byte-identical to `rounds/stage-5.gltf` (md5 2e0f5f82450e8f78870d1b77aa83c9f1).

Identity flag: merged — correct building, but the single Overture outline includes porte-cochere/shelters and exceeds the documented building; laundry/garage excluded.

footprintProblem: too-big

| Category | Score |
|---|---|
| Massing | 2.5 |
| Openings | 2.5 |
| Features | 2.5 |
| Materials | 2.5 |
| Footprint | 2.0 |
| Mean | 2.40 |

Verdict: HELD

Pass-bar assessment: FAIL — mean 2.40 < 3.5, every category <3, footprint 2.0 <3 (bar: mean ≥3.5, no category <3, footprint ≥3).

## Largest remaining discrepancy

The model still reads in render as one vast flat tan roof plate over a thin dark window strip: the documented low two-level shed-roof section, brown lomastone walls, and courtside levels are not legible at building scale, and the atrium slopes merge into the wing roofs with skylights reduced to dark specks. The oversize outline (4,760 m2 vs ~3,080 m2 documented) is unchanged in FOOTPRINTS, so footprint fit cannot rise.

Improved/regressed vs stage 3 (2.20 → 2.40, modestly improved, no clear regression): documented 46 ft wing strips inside the outline — geometrically better, but render legibility barely improves because roofs/atrium form a continuous plate; regular full-height drive-up glass — visible as a regular strip on one wing, courtside two levels not visible in render; atrium three slopes/skylight rows — present in sculpt.py, reads as specks, not a covered courtyard volume; porte-cochere five piers/trusses/glazed entry — piers now present and larger, but render as plain brown posts (not massive stone), trusses and glazed entry/central pier are hidden in shadow under the canopy; brown lomastone/pale roof palette — walls and roof merge into one tan tone, stone character absent.

Regression/detail check: room rhythm regular, no invented signage/chimneys/dormers; silhouette correctly low and triangular, but porte-cochere gable and entry gable are not distinguishable in render, and exposed beam ends are invisible at this scale.

Next fixes if HELD: (1) separate wing shed roofs from atrium roof by height/tone/edge so the triangular courtyard volume and two-level section read; (2) make lomastone walls visibly darker/rubblier than the pale roof and enlarge/lighten stone piers; (3) expose the glazed entry and trusses (canopy proportions/contrast); (4) repair or explicitly re-derive the footprint so modelled area approaches the documented 33,156 sq ft, and verify the anchor.
