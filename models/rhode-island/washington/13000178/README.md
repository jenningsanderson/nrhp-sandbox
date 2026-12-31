---
nrhp_ref: '13000178'
name: Anthony-Kinney Farm (Kinney Bungalow)
state: rhode-island
county: Washington
city: Narragansett
address: 505 Point Judith Rd.
gers_id: 477fdc3a-5a27-4b2c-8564-e12428be980f
overture_version: 3
status: held
held_reason: reassigned by name outside NRHP-point candidates; footprint too-big (veranda/terrace
  included); identity held per reassignment
lon: -71.4791906
lat: 41.4068692
eave_height_m: 6.0
total_height_m: 9.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000178.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000178.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000178
sculpt: sculpt.py
anchor:
  lon: -71.4791906
  lat: 41.4068692
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006659e663adde51c0d0590b5817b444401ed896a6adde51c0f7a3f2c011b44440156d33baa8de51c01b66683c11b444405cee8277a8de51c0f41b81d316b444406659e663adde51c0d0590b5817b44440
  bbox:
  - -71.4793488
  - 41.406776
  - -71.4790324
  - 41.4069624
publishable: false
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: reassigned by name outside NRHP-point candidates; footprint too-big
    (veranda/terrace included); identity held per reassignment
  sculptor_agent: 039833b5-dffa-4420-9a94-be4f2a0ec7d1
  judge_agent: 8b92961b-60cf-4937-ada9-0eb31a838951
  fix_agent: 7c617cc0-3541-46a4-ad18-d4e1b983e6bb
  rejudge_agent: 19d40331-2455-459a-94b0-b17276e6395d
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 13000178 — Anthony-Kinney Farm (Kinney Bungalow)

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` and compared
with the nomination photos. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- East Indian-style Bungalow (1900-01) principal building: rectangular 2-storey 60x42ft, facing north, hip-on-hip roof, external cobblestone chimney centred on east elevation, low granite foundation (Section 7).
- Second storey 4ft overhang on chamfered posts/granite footings forming broad veranda; shingled first-storey walls, north double-leaf entry flanked by full-length windows, second-floor low balustrade wall with large square paired 4/4 windows, clock centred in north balustrade, louvre banks above windows to roof, wide eaves/projecting rafters, asphalt shingles.
- Photo in Text PDF viewed: veranda posts, glazed upper band, wide hip roof. Farmhouse north across driveway, barn complex west, outhouse not modelled (complex, matched building only).

## Match decision

REASSIGNED by name: candidates at NRHP point (-71.480763,41.411806) are ~550m north of the farmstead (faac8511/bfc6b266 polygon-overlap only, rejected). Named Overture footprint 477fdc3a 'Kinney Bungalow' v3 area 475.5m2 at 41.40687,-71.47919, south of farmhouse across driveway as described, 25.2x19.0m rectangle incl. veranda/terrace vs documented 18.3x12.8m core. Identity confident by name/position; footprint too-big (terrace included).
Chosen GERS 477fdc3a-5a27-4b2c-8564-e12428be980f (Overture version 3, area 475.5m2).
Anchor = footprint ring vertex-mean
(-71.47919060, 41.40686920), never the NRHP point (-71.48076303845325, 41.41180609565756).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.8m/hip top 9.6m from 2 storeys + glazed upper storey in photo; Overture ML height 7.21m consistent as roof mean.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering/clock numerals are plain bands/discs, not modelled text.
Complexes model the matched/principal building only, rest flagged above.

## Stage-5 fix (2026-12-31)

Judge fixes applied: modelled core shrunk to the documented 60x42 ft (18.3x12.8 m) rectangle centred in the terrace-inclusive footprint, veranda kept as the 4 ft overhang zone only (not inflated to fill the outline); hip-on-hip roof with wide eaves and rafter-tail brackets; veranda posts attached directly under the overhang on granite footings; cobblestone chimney on the exterior east face full height; north double-leaf entry with full-length flanking windows, low balustrade wall, centred clock disc, regular paired 4/4 upper windows with louvre banks; shingled lower walls, pale upper walls (explicit base colour) and granite foundation differentiated; segmented walls, proud openings.

Verified: `uv run python sculpt.py` exit 0; `rounds/stage-5.gltf` copied from `candidate.gltf` (hash match); `render.png` re-rendered facing the principal facade and visually compared with the nomination photo(s). Status remains held, publishable false, no scores set by the fix agent. JUDGE.md unchanged.

## Stage-7 fix (2026-12-31)

Glazed upper storey lowered (eave 6.7->6.0 m, windows/balustrade/louvre/clock re-proportioned); hip-on-hip roof rebuilt in documented tiers -- wide truncated lower hip skirt, inset louvre clerestory band, smaller upper hip -- instead of one dominant flat slab; east chimney recoloured gray cobblestone with coursed bands. Footprint/GERS/anchor unchanged; identity flag remains.

Verified: `uv run python sculpt.py` exit 0; `rounds/stage-7.gltf` copied from `candidate.gltf` (hash match); `render.png` re-rendered facing the principal facade and visually compared with the nomination photo(s). Status remains held, publishable false, no scores set by the fix agent. JUDGE.md unchanged.

## Judge reviews

# 13000178 — Anthony-Kinney Farm (Kinney Bungalow) — Independent Judge

Final scores: 3/3/2.5/2.5/2.5 = 2.70
Verdict: HELD
Largest discrepancy: The terrace-inclusive footprint makes the bungalow far larger than the documented 60x42 ft core, so a vast flat hip roof on detached posts overwhelms the glazed upper storey and veranda.
footprintProblem: too-big

Independent critical judge (did not sculpt this model). Compared `render.png`
against nomination Section 7 text and the main exterior photo(s) in the
evidence cache, with the README match decision/identity flags noted.

## Justification

- Massing 3: Two-storey hip-roofed block with overhanging upper storey is recognisable against Section 7 (rectangular 2-storey, hip-on-hip roof, facing north) and the exterior photos, but proportions are stretched by the oversized outline and the roof reads as one flat pyramid rather than hip-on-hip with wide eaves/projecting rafters.
- Openings 3: The glazed upper band of large square paired 4/4 windows and louvre banks is partly present; the north double-leaf entry flanked by full-length windows and the clock centred in the north balustrade do not read.
- Features 2.5: Veranda posts on footings exist but stand detached/floating around a recessed lower storey instead of carrying the 4 ft second-storey overhang; the external cobblestone chimney centred on the east elevation renders as a black block punching through the roof slope, not a stone stack against the wall.
- Materials 2.5: Uniform tan walls miss the shingled first storey, pale upper walls/balustrade and granite foundation/cobblestone chimney contrasts in the photos; asphalt roof colour is plausible.
- Footprint 2.5: Identity is reassignment-convergent but confident (named 'Kinney Bungalow' footprint south of the farmhouse across the driveway, per README) — flagged; the 25.2x19.0 m outline includes veranda/terrace versus the documented 18.3x12.8 m (60x42 ft) core, so too-big; farmhouse/barn/outhouse omitted as one-of-several complex.

## Regression / detail pass

Regular paired upper windows are rendered as an irregular dark band with triangular artifacts; posts are over-multiplied and evenly detached where photos show them integrated under the overhang. Silhouette error: hip-on-hip roof flattened, chimney misplaced into the roof plane.

## Concrete fixes

1. Shrink the modelled core to the documented 60x42 ft rectangle inside the terrace-inclusive footprint, keeping the veranda as the 4 ft overhang zone only.
2. Rebuild the roof as hip-on-hip with wide eaves and projecting rafter tails; attach veranda posts (chamfered, on granite footings) directly under the overhang.
3. Move the chimney to the exterior face of the east elevation in cobblestone colour, full height against the wall.
4. Restore the north entry with flanking full-length windows, low balustrade wall, centred clock disc and regular paired 4/4 upper windows with louvre banks above.
5. Differentiate shingled lower walls, pale upper walls and granite foundation.

## Independent re-judge — stage-5

Re-judge scores: 3.5/4/3.5/3/3 = 3.40
Verdict: HELD
Largest discrepancy: The hip-on-hip roof still renders as one dominant flat hip slab over a too-tall glazed storey, flattening the wide-eaved bungalow profile in photos 40/41.
footprintProblem: too-big

Justification: Massing 3.5: core shrunk to the documented 60x42 ft rectangle inside the terrace outline and the overhanging upper storey reads, but the roof is a single heavy hip slab rather than hip-on-hip with projecting rafters, and proportions are taller than photos 40/41. Openings 4: paired 4/4 glazed upper band, centred clock disc, north double-leaf entry with full-length flanking windows all implemented vs stage-3. Features 3.5: veranda posts now attached under the overhang on granite footings and the chimney stands full-height on the east face, but it is plain brown, not cobblestone, and louvre banks read as a dentil strip. Materials 3: pale upper walls and dark asphalt are right; dark-brown lower panels overstate the shingled first storey against the photos' pale recessed veranda wall. Footprint 3: identity confident by named 'Kinney Bungalow' footprint, but the outline remains terrace-inclusive (25.2x19.0 m vs 18.3x12.8 m core), so too-big; farmhouse/barn omitted. Clear improvement on stage-3 (2.70), held on mean. Candidate hash verified equal to rounds/stage-5.gltf (md5 match) by the re-judge; render.png compared with nomination Section 7 and main exterior photo(s) in the evidence cache. Independent re-judge did not sculpt or fix this model.

## Independent re-judge — stage-7
Re-judge scores: 3.5/4/3.5/3.5/3 = 3.50
Verdict: PASS
Largest discrepancy: The tiered hip-on-hip roof is exaggerated into two heavy slabs with an oversized flat upper hip, where photos 40/41 show a subtler wide-eaved hip over the glazed storey.
footprintProblem: too-big

Justification: Massing 3.5: lowered glazed upper storey and tiered hip (wide lower skirt, inset clerestory band, smaller upper hip) fix stage-5's single flat slab and tall storey against Section 7 (60x42 ft, hip-on-hip, facing north) and photos 40/41, but the tiers are over-articulated and the upper hip remains too large/flat. Openings 4: regular paired 4/4 upper windows, centred clock disc, north double-leaf entry with full-length flanking windows read clearly. Features 3.5: veranda posts on granite footings carry the overhang and the east chimney now stands full-height in gray cobblestone with coursed bands; louvre banks still read as a dentil strip and the chimney is oversized. Materials 3.5: pale upper walls/balustrade, dark asphalt tiers and gray stone chimney match photos; dark-brown lower panels still overstate the shingled first storey. Footprint 3: identity confident by named 'Kinney Bungalow' footprint south of the farmhouse, but outline remains terrace-inclusive (25.2x19.0 m vs 18.3x12.8 m core), so too-big, farmhouse/barn omitted as one-of-several complex. No regression vs stage-5 (3.40); pass bar met exactly. Candidate hash verified equal to rounds/stage-7.gltf (md5 match); render.png compared with Section 7 and main exterior photos. Independent re-judge did not sculpt or fix this model.
