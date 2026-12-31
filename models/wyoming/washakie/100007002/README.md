---
nrhp_ref: '100007002'
name: West Side School
state: wyoming
county: Washakie
city: Worland
address: 100 South 3rd St.
gers_id: 6c5f14ac-7371-45c2-b535-80d2d9010a62
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; provisional: nomination not digitized; identity from point-in
  footprint + Mapillary'
lon: -107.9655346888889
lat: 44.01653844444444
eave_height_m: 7.4
total_height_m: 8.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100007002.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100007002.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100007002
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 2.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality
    noted, iteration continues; provisional: nomination not digitized; identity from
    point-in footprint + Mapillary'
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -107.9655346888889
  lat: 44.01653844444444
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 01030000000100000009000000c2f63878cbfd5ac0fb438e08210246400fd99b73cbfd5ac0082692431f0246403883bf5fccfd5ac08ba8893e1f024640d3478556ccfd5ac0b0a481c41b024640aa9d616acbfd5ac02d228ac91b024640f77fc465cbfd5ac0463c7e141a024640335992f2c9fd5ac016b8e11c1a024640fecf0605cafd5ac037001b1021024640c2f63878cbfd5ac0fb438e0821024640
  bbox:
  - -107.965599
  - 44.0164209
  - -107.9654509
  - 44.016634
publishable: false
---

# 100007002 - West Side School

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the evidence
below. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **PENDING-REJUDGE** (sculptor did not
judge this model).

## Evidence (nomination NOT digitized; substitute imagery viewed)

- NPS Text and Photos PDFs are both 1,965-byte placeholders = not digitized.
- Living New Deal / Wikipedia: 1936 PWA-funded WPA Art Deco brick school by
  Leon Goodrich, built for grades 1-4 of Worland's Mexican American community,
  segregated until 1956; later district offices / commercial use, extant.
- Mapillary panorama **1258018521989336**, creator **rking**, CC BY-SA 4.0,
  viewed from the northeast: two-storey red-brick flat-roof block, stepped
  parapet, paired tall windows with light sills on the long east facade,
  entrance at the north end, lower west wing, lower red wing to the south.

## Match decision

Point-in candidate `6c5f14ac` (220.7 m2, 11.9 x 23.6 m, NW notch, score 90)
**accepted**: NRHP point and published coordinates 44.016484,-107.965465 fall
inside it and its long NS brick mass matches the panorama. The 639.7 m2 block
29.5 m south is rejected as a later/larger commercial mass, not the 1936 school.
Footprint fit concern: west wing / entrance-tower split inside the notched
outline is inferred from one panorama; anchor unverified.

## Stages

1. Massing: east main block 7.1 x 23.4 m flat roof/parapet, lower west wing,
   stepped entrance tower at NW.
2. Openings/features: six paired-window bays x two floors east, north and
   west-wing windows, north entrance + tower window.
3. Materials/refinement: brick texture, light stone string/sill bands,
   plinth, entrance steps. Candidate = stage 3, PENDING-JUDGE.

## Palette / heights

Red-brown brick, dark flat roof, dark glazing, light stone bands. Eave/
parapet 7.4 m, stepped parapet 8.0 m (panorama proportion, no nomination).

## Gaps

- No digitized nomination: interior plan, exact bay count on west/south,
  and parapet stepping are inferred; judge should weight evidence quality low.

## Stage 5 fix round (pending-rejudge)

Judge mean 2.80 HELD; largest discrepancy = no Art Deco identity.
Candidate saved as `rounds/stage-5.gltf`; render.png from the NE
panorama viewpoint (render_fit az -65, elev 13, z-buffered;
flat-shaded colours, wall texture averaged so brick reads pale in
the render only). Evidence remains substitute-only (nomination not
digitized); every inferred element below is labelled as such.

- Stepped parapet modelled as stepped: three setbacks centred over
  the north entrance tower, with stone coping cap (inferred profile).
- Roof-slab lid removed: flat roofs inset behind parapet rims with
  stone coping on main block and lower west wing.
- East windows now read as pairs: 6 bays x 2 floors of paired narrow
  sash with shared light sills/lintels; north facade paired likewise.
- North entrance + tower legible: stepped stone pilasters, lintel
  band, vertical Deco fin to the parapet, wider steps (surround
  detail inferred from Art Deco idiom + panorama, not documented).
- Brick tone lightened/desaturated.
- Skipped with reasons: judge fix 1 (obtain digitized nomination /
  more imagery) and fix 4 (verify west-wing extent, lower south red
  wing, rejected southern block) cannot be settled from the cache;
  no new evidence was fetched in this round, so form changes are
  limited to the panorama-supported items above and identity remains
  provisional. Regression check: bay rhythm regular, no irregular
  openings; nothing reverted.

## Judge reviews

# Judge review — 100007002 West Side School

Independent judge: a separate agent who did not sculpt this model (not the
sculptor, not a same-agent second pass), judging very critically per repo
SKILL.md judge loop against nomination Section 7 + photos and render.png.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Ship-everything rule noted: HELD means below the bar and needing another
fix round, not withheld.

## Scores (0-5)

- Massing/roof: 3.0
- Openings/bays: 2.5
- Features: 2.0
- Materials/color: 3.0
- Footprint fit: 3.5
- **Mean: 2.80**
- **Verdict: HELD**

## Evidence checked

No digitized nomination (both PDFs placeholders, confirmed in cache). Evidence is README's Living New Deal/Wikipedia summary + Mapillary panorama 1258018521989336 (rking, CC BY-SA) description: two-storey red-brick flat-roof block, stepped parapet, paired tall windows east, north entrance, lower west wing. Judge could not independently view the panorama from cache — scores weight evidence quality low.

## Identity check

PROVISIONAL / assumptive: nomination Text+Photos PDFs are 1,965-byte placeholders (not digitized), so identity rests on NRHP point + published coordinates falling in this footprint and a single Mapillary panorama description; a larger 639.7 m2 block 29.5 m south was rejected as later/commercial without nomination evidence. West-wing/entrance-tower split inside the notched outline is inferred. Anchor unverified.

## Largest discrepancy

No Art Deco identity: stepped parapet is a single small block behind a flat dark roof slab that overhangs like a lid, entrance tower/entrance are not legible in render.png, and paired tall windows render as single wide openings with white triangular shards — it reads as a generic brick block, not a 1936 PWA/WPA Art Deco school.

## Regression / detail check

Stage 1 -> 2 -> 3 compared via rounds/ and render.png (candidate =
stage 3). Stage-3 refinement adds bands/trim/features, but a detail
regression is visible across the render: diagonal panelization lines and
white/black triangular shards inside window/door openings make regular
rectangular/arched openings read as irregular broken shapes. Complexity
added without evidence (invented/unevidenced elements noted in fixes) is
counted as a defect even where it raises nominal feature count.
Silhouette details (statues/finials, chimneys, dormers, parapets,
signage/ornament) were checked against Section 7/photos as listed below.

## Specific fixes for next round

1. Obtain better evidence before iterating form: digitized nomination via SHPO, additional Mapillary/street imagery of all elevations (with CC BY-SA attribution), or historic photos; label every inferred bay/parapet step.
2. Model stepped parapet as stepped (multiple setbacks, likely centred over entrance), remove roof-slab overhang, make north entrance + tower legible from a NE render matching the panorama viewpoint.
3. Paired windows must read as pairs with light sills/lintels and regular rhythm; fix white shard geometry.
4. Verify west wing height/extent and the lower south red wing mentioned in evidence but not clearly modelled; confirm the rejected southern block is not part of the listed resource.
5. Brick tone is very dark/saturated; check against panorama.

Judge did not edit sculpt.py or README.md.

## Re-judge (stage 5)

Independent re-judge (not the sculptor/fixer), very critical, per SKILL.md
judge loop against nomination Section 7 + photos, sculpt.py and
rounds/stage-5.gltf/render.png. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Render artifacts are not geometry and were not scored.

| Category | Score |
|---|---:|
| Massing / roof | 3.5 |
| Openings / bays | 3.0 |
| Features | 2.5 |
| Materials / color | 3.5 |
| Footprint fit | 3.0 |
| **Mean** | **3.10** |

Verdict: HELD

## Largest remaining discrepancy

Evidence, not form alone, is the largest discrepancy: with no digitized nomination, the Art Deco entrance surround, vertical fin, stepped-pilaster detail, six paired east bays, three paired north bays and west-wing openings are inferred/invented from a single panorama description and secondary sources, and the stepped parapet/entrance tower are still largely hidden behind the main block in the NE render. Paired windows, parapet rim (no roof-slab lid) and lower west wing are improvements, but they cannot be verified against Section 7/photos because none are digitized. The cream wall wash in render.png is a render artifact; sculpt.py/glTF wall factor is red brick, scored as such.

Identity flag: PROVISIONAL/assumptive — nomination Text+Photos are 1,965-byte placeholders (not digitized); identity rests on NRHP point/published coordinates in this footprint and rejection of the larger southern block without nomination evidence; anchor unverified.

Improved vs round 1 (mean 2.80 HELD): stepped parapet setbacks, parapet rim, legible paired windows with sills/lintels and entrance surround; no geometric regression, but unverifiable invented detail keeps features below the bar.

Re-judge did not edit sculpt.py or README.md.
