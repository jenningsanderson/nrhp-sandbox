---
nrhp_ref: '76000010'
name: Narragansett Pier Life Saving Station
state: rhode-island
county: Washington
city: Narragansett
address: 40 Ocean Rd.
gers_id: ca09660c-ec89-48b4-9e08-ee5246585400
overture_version: 2
status: held
lon: -71.45542765
lat: 41.4302635
eave_height_m: 6.4
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000010.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000010.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000010
sculpt: sculpt.py
anchor:
  lon: -71.45542765
  lat: 41.4302635
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000002b0000000b2aaa7e25dd51c0baf59a1e14b74440a505798725dd51c0b5801a0813b74440461449aa25dd51c085ce6bec12b7444028e494ca25dd51c044dfddca12b74440ed551ae725dd51c05cf399a212b744402829b00026dd51c08b49247612b74440b1dea81526dd51c03e22a64412b7444052d66f2626dd51c0093df60e12b7444040b0993226dd51c01519c2d611b74440f2cd363726dd51c0986da7ad11b74440b784d78926dd51c03e6a5db411b7444016bb229d26dd51c009b3bfa211b74440b7b2e9ad26dd51c0567e198c11b7444004ac55bb26dd51c027cc6a7011b744403447fbc426dd51c039db375211b744407b246fca26dd51c08cab803111b74440da43b1cb26dd51c0b6fc1b0f11b7444051a5c1c826dd51c0740d8eed10b74440e048a0c126dd51c05d9dadcd10b74440872e4db626dd51c0036c51b010b74440da159fa726dd51c0fd38509610b74440a55e019626dd51c07583578110b74440ab07cc4326dd51c00f481d7810b744401c64ed4a26dd51c063601dc70fb744402280e55226dd51c099034e000fb7444016a4198b26dd51c081c17f040fb74440816e79f626dd51c0e6fcb90d0fb744408da6690627dd51c08ed195630db744403c72ffec22dd51c0ed7daa0a0db74440d608b3bf22dd51c038375c9a11b744402ad9fb9e22dd51c0378710fc14b744401885138722dd51c0c44f2d6c17b74440c4526eec23dd51c089c1b28817b7444094a0bfd023dd51c0ed9458631ab74440b19c291925dd51c0b106de7f1ab7444017d8632225dd51c01700998c19b7444017ef6c3425dd51c0b26e72ae17b74440b7fd3c5725dd51c035f169a917b7444052d90b6025dd51c0951348e416b7444094b1906f25dd51c00deebdae15b74440bd8c62b925dd51c0b3ea73b515b7444034057cc825dd51c0cc327a2414b744400b2aaa7e25dd51c0baf59a1e14b74440
  bbox:
  - -71.4555069
  - 41.4300855
  - -71.4552324
  - 41.4304962
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
review_status: sculptor only - awaiting independent judge; no score claimed
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 657db26d-d1c2-4e99-81c7-1f9e3141e4a5
  judge_agent: c70a1f7a-0aba-4428-a1e6-4773c57f6d10
  fix_agent: c618abfd-001a-4175-808d-a4c2b98c8a32
  rejudge_agent: 385ebb82-2cbb-4d0c-8b05-94e16685e6b8
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 76000010 — Narragansett Pier Life Saving Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` (`render.png`)
and compared with the nomination photos. **Sculptor only — awaiting independent
judge; no score claimed. Status held.**

## Evidence (nomination Section 7 read; photos viewed)

- 1888 life-saving station, Coast Guard House: original oblong block with semi-circular north end, coursed rock-faced granite ashlar, steep slate roof semi-conical over apsidal section, gable parapet at south end with large arch-shaped anchor stone; tall 1.5-storey exterior, two floors plus garret inside.
- Boathouse first floor reached through four arched openings (west wall + three at apsidal arcade on short masonry columns); three south second-floor windows onto shallow stone balcony with iron railing. Early-1960s flat-roofed L dining/kitchen additions east/south (artificial stone/concrete block, sliding casements), small west/north vestibule/utility additions. Photos p.1 (south gable + dining addition, Towers at left not modelled) and p.3 (apsidal semi-conical roof/arcade) viewed.

## Match decision

Chosen ca09660c score 32.8 dist 7.2m area 654.1m2 named 'Coast Guard House' (documented name), nearest <=25m on Ocean Rd, flagged assumptive; footprint is merged original block + extensive flat additions, modelled with original granite block dominant and additions subordinate. Rejected 5fb000ce Chamber of Commerce 59.3m away.
Chosen GERS ca09660c-ec89-48b4-9e08-ee5246585400 (Overture version 2, score 32.8,
dist 7.2m, area 654.1m2). Anchor = footprint ring vertex-mean
(-71.45542765, 41.4302635), never the NRHP point (-71.45516056699995, 41.43018445200005).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Original block eave 6.4m/ridge 10.8m from tall 1.5-storey exterior (two floors+garret) and photos; additions 3.6m; Overture height 2.96m is addition-scale ML, not used for original block.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering/signage is plain bands, not modelled text. No
Mapillary imagery used, so no Mapillary attribution applies.

## Stage-5 fix round (2026-12-31)

Additions subordinated: lowered to 3.2 m, pulled in, pale concrete-block/artificial-stone trim walls distinct from granite block, wide sliding casements; two-storey east addition section added; three apsidal arches placed on curved arcade with short masonry columns between (west boathouse arch retained); south gable parapet shaped with trim border and arched anchor stone.
Wall material carries explicit base colour; long walls/roofs segmented and openings offset proud to avoid bowtie clipping. `uv run python sculpt.py` exit 0; `candidate.gltf` copied to `rounds/stage-5.gltf` (hash match); `render.png` re-rendered facing principal facade and compared with nomination photo. Status held, publishable false, no score claimed; awaiting independent re-judge.

## Stage-7 fix round (2026-12-31)

South gable parapet given shaped profile (stepped shoulder blocks and apex cap over the trim border) and a carved-anchor cue proud of the anchor stone: ring, shank, stock, arms and upturned flukes in pale trim against the granite. Merged-footprint / assumptive named-match flag unchanged.
Stage-5 colours/panelization/opening offsets, FOOTPRINTS/GERS/anchor unchanged. `uv run python sculpt.py` exit 0; `candidate.gltf` copied to `rounds/stage-7.gltf` (hash match); `render.png` re-rendered facing principal facade and compared with nomination photo. Status held, publishable false, no score claimed; awaiting independent re-judge.

## Judge reviews

# 76000010 — Narragansett Pier Life Saving Station — Independent Judge

Final scores: 3/3/3/3/2.5 = 2.9
Verdict: HELD
Largest discrepancy: Flat-roofed restaurant additions sprawl wider than the original granite apsidal block, reversing the documented hierarchy.
footprintProblem: too-big

Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD. Scores are massing/openings/features/materials/footprint, 0.5 steps, 1-5. Independent judge; sculpt.py/README.md not edited. Evidence: README match decision, nomination Section 7 text and main photo(s) in cache-washington-3, render.png.

## Justification

- Massing 3: oblong granite block with semi-circular north end, semi-conical roof and south gable parapet attempted per Section 7/photos p.1/p.3, but merged additions (654.1 m2 footprint) dominate in plan and render.
- Openings 3: three south second-floor windows, balcony rail, arched anchor window and four arched boathouse openings attempted; apse arches sit on a flat chord in front of cylinder, addition sliding casements are generic large windows.
- Features 3: balcony, anchor-stone slab, chimney and apsidal cone present; gable parapet profile, masonry arcade columns and two-storey section of east addition not legible.
- Materials 3: grey ashlar texture/dark slate roof for original block plausible, but additions share wall colour instead of artificial stone/concrete block distinction.
- Footprint 2.5: ASSUMPTIVE named 'Coast Guard House' match (7.2 m) is credible, but footprint merges original station with extensive additions, hence too-big.

## Regression / detail pass

Apse cylinder/cone over-regularised and additions' flat roofs read as heavy slabs; no invented spire. Regular addition windows overstate documented sliding-casement rhythm.

## Concrete fixes

1. Subordinate additions: lower, set back, distinct concrete-block colour; restore original block dominance.
2. Place three apsidal arches on the curved arcade with short columns; add west arched opening clearly.
3. Shape south gable parapet and anchor stone; add two-storey east addition section.

## Independent re-judge — stage-5
Re-judge scores: 3.5/3.5/3.5/3.5/2.5 = 3.3
Verdict: HELD
Largest discrepancy: The merged footprint still sprawls with flat-roofed restaurant additions east and south of the original granite apsidal block, even though they are now lowered and subordinated.
footprintProblem: too-big
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.

Justification: Massing 3.5 — the oblong granite block with semi-circular north end, semi-conical apsidal roof and south gable now dominates, with additions lowered to 3.2 m, pulled in and a two-storey east section added, a clear improvement on stage-3, though the addition roofs read as heavy black slabs. Openings 3.5 — three south second-floor windows onto the shallow balcony, arched anchor opening in the gable and wide sliding casements in the additions are present, and the three apsidal arches are placed on the curved arcade with short masonry columns (west boathouse arch retained) per Section 7, though the apse is not visible in the south render and addition glazing is generic rather than the photo's continuous band. Features 3.5 — balcony rail, chimney and anchor-stone arch are present, but the south gable parapet profile is a plain inset triangle without the shaped parapet or carved anchor relief. Materials 3.5 — grey granite ashlar and dark slate for the original block against pale concrete-block/artificial-stone additions now distinguishes old from new as documented, though the additions are too cream/pale. Footprint 2.5 — the named 'Coast Guard House' match is credible, but the 654.1 m2 footprint merges the original station with extensive additions, hence too-big and below the pass bar; no regression versus stage-3.

## Independent re-judge — stage-7
Re-judge scores: 3.5/3.5/4/3.5/2.5 = 3.4
Verdict: HELD
Largest discrepancy: The merged footprint still sprawls with flat-roofed restaurant additions east and south of the original granite apsidal block.
footprintProblem: too-big
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.

Justification: Massing 3.5 — oblong granite block with semi-circular north end, semi-conical apsidal roof and south gable dominates, with additions lowered and subordinated and a two-storey east section, as at stage-5 with no regression, though addition roofs read as heavy black slabs. Openings 3.5 — three south second-floor windows onto the shallow balcony, arched anchor opening, apsidal arches on the curved arcade and addition casements are present, though addition glazing is generic rather than a continuous band. Features 4 — the stage-5 fix works: the south gable now has a shaped parapet profile with the anchor stone/emblem legible in its arch, alongside balcony rail and chimney. Materials 3.5 — grey granite ashlar and dark slate against pale concrete-block/artificial-stone additions distinguishes old from new as documented, though additions are too cream. Footprint 2.5 — the named 'Coast Guard House' match is credible, but the 654.1 m2 footprint merges the original station with extensive additions, hence too-big and below the pass bar.
