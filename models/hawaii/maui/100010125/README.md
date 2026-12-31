---
nrhp_ref: 100010125
name: The Bookkeeper's House, Pioneer Mill-Lahaina Ice Co.
state: hawaii
county: Maui
city: Lahaina
address: 271 Front St.
gers_id: 33a749bd-cf2d-4522-a5fd-40c54d65238f
status: held
held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues; nomination not digitized (placeholder Text/Photos 2026-12-30);
  form inferred from footprint only, re-sculpt when digitized
lon: -156.67040216666666
lat: 20.862549333333334
eave_height_m: 3.25
total_height_m: 5.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100010125.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100010125.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100010125
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.0
  - 2.0
  - 2.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
    iteration continues; nomination not digitized (placeholder Text/Photos 2026-12-30);
    form inferred from footprint only, re-sculpt when digitized
  sculptor_agent: 1b6508ac-f0b3-4e9c-bf7a-0af04f91191c
  judge_agent: b7a66d08-68f4-40d4-926b-0289bb9b0c3d
  fix_agent: afa0264f-cea8-4f9e-9dec-f6ef815800a5
  rejudge_agent: 59c320d9-0290-41da-8594-38fc6daad973
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -156.67040216666666
  lat: 20.862549333333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000095607138739563c0f65fe7a6cddc3440f5dbd781739563c0653733fad1dc3440607825c9739563c05abdc3edd0dc344012dbdd03749563c0ff092e56d4dc3440a69718cb749563c00072c284d1dc344089981249749563c0ec4d0cc9c9dc344095607138739563c0f65fe7a6cddc3440
  bbox:
  - -156.670507
  - 20.862454
  - -156.670315
  - 20.862615
publishable: false
---

# 100010125 - The Bookkeeper's House, Pioneer Mill-Lahaina Ice Co.

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 4,
and lon/lat outline at line start). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with nomination
evidence. No generic generator, no photo textures. Index/county README are
the coordinator's; not touched here. Quality verdict PENDING-JUDGE.

## Evidence

NOT DIGITIZED: NPS Text and Photos URLs both returned an identical 1,965-byte PNG placeholder (150x90), not PDFs - no Section 7, no photos available. Evidence is footprint shape/size, Overture height, address, and NRIS extant/listing data only. All form/opening/lanai decisions are INFERRED plantation-house conventions, labelled as such in sculpt.py. Do not treat as documented.

## Match decision

Chosen only near candidate 33a749bd (25.0 m, 193.0 m2, L-shaped, Overture height 3.60 m); all other candidates 230-295 m away rejected. Lahaina 2023 fire: listing date 2025-11 (post-fire) with IS_EXTANT=True in NRIS, so the house was extant at listing and the footprint plausibly is the historic building, not a pre-fire ghost. Still flagged: no nomination imagery to confirm form.

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py).
2. Openings/features: documented doors/windows/porch-lanai features.
3. Materials/refinement: trim bands, vents/columns/steps, palette.

## Palette / heights

Eave 3.25 m, total 5.5 m (evidence in sculpt.py/README above;
Overture height where available noted in match decision).

## Gaps

Everything except footprint/height is inferred. Re-sculpt when nomination digitizes. Fire survival inferred from 2025 listing + IS_EXTANT=True, not independently verified.

## Stage 5 fix round (judge HELD 2.40, NOT DIGITIZED)

No new evidence invented; flags unchanged. Only judge-named form defects:
lanai deck/posts pulled in from 1.35 m protrusion to a shallow 0.55 m
strip, base skirt split to follow the L plan (no side/notch protrusion),
token ridge boxes removed, wall panelization against triangular/bow-tie
window artifacts. Massing, openings and palette remain inferred
placeholder conventions pending digitization. Saved rounds/stage-5.gltf,
re-rendered render.png. Front-matter verdict left for coordinator.

## Judge reviews

# Independent judge review — 100010125 The Bookkeeper's House, Pioneer Mill-Lahaina Ice Co.

Judge agent: b7a66d08-68f4-40d4-926b-0289bb9b0c3d (independent judge, did not sculpt; Maui tranche A)
Evidence judged: README.md, sculpt.py, render.png, nomination Section 7 and photos from cache where digitized (see per-building notes). Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit.

Final scores: 2.5/2.0/2.0/2.0/3.5 = 2.40
Verdict: HELD
Largest discrepancy: No nomination evidence at all: Text and Photos are not digitized (placeholder), so massing, lanai, openings and palette are invented plantation-house conventions; nothing in the model beyond footprint/height can be verified against the historic building.

## Per-category justification

- Massing/roof 2.5/5: Judged against footprint/text only (not-digitized; no Section 7, no photos — stated explicitly). L-shaped single-storey massing with two hips follows the footprint and Overture height 3.60 m plausibly, but hip form, wing heights and full-width front lanai are inferred, and the lanai deck/posts protrude beyond the footprint on the front and side in render.
- Openings/bays 2.0/5: Entirely invented regular windows/door; no documented bay rhythm exists to judge against. Regularity is a placeholder, not evidence, and render windows show triangular/bow-tie artifacts.
- Features 2.0/5: Lanai posts, steps and base skirt are generic inferred features; no documented porch, columns or entry to confirm.
- Materials/color 2.0/5: Cream clapboard and grey roof are invented; no materials evidence available.
- Footprint fit 3.5/5: Only near candidate (25.0 m, L-shaped, 193 m2), all others 230-295 m away, so match is plausible. LAHAINA FIRE FLAG: listed 2025-11 (post-2023-fire) with IS_EXTANT=True, so extant at listing and footprint plausibly the historic house, not a pre-fire ghost — but survival/form not independently verified without nomination imagery. Scores are evidence-confidence scores; re-sculpt when digitized.

## Regression / detail pass
- Window regularity: checked against text/photo bay rhythms above; invented-regular rear/side fenestration and triangular/bow-tie window and wall-facet artifacts in render.png are defects, not detail.
- Silhouette details: roof form, porch/portico, gables, louvers/vents and steps checked against Section 7/photos above; no statues/finials/signage documented for this building.
- Identity/match: see footprint-fit justification above, including reassignment and Lahaina-fire flags where applicable.
- No sculpt.py/README/index edited by judge; stage-3 candidate judged unchanged.


## Re-judge (independent, stage-5 fix; did not sculpt or fix)

Evidence re-judged: JUDGE.md initial scores, README.md incl. stage-5 note, sculpt.py, new render.png; nomination text/photos as cited in initial review (digitized/text-only/not-digitized status unchanged). Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3.

Re-judge scores: 2.5/2.0/2.0/2.0/3.5 = 2.40
Verdict: HELD
Largest discrepancy: No nomination evidence at all (Text/Photos not digitized): massing, lanai, openings and palette remain invented plantation-house conventions, unverifiable against the historic building.

Massing/roof 2.5: L massing follows footprint, lanai pulled to 0.55 m strip and skirt follows L plan, but hip/lanai form is inferred and total 5.5 m sits well above Overture height 3.60 m. Openings 2.0: entirely invented regular windows/door, bow-tie artifacts still visible in render. Features 2.0: generic lanai posts/steps/skirt, no documented porch/entry. Materials 2.0: cream clapboard/grey roof invented. Footprint 3.5: only near candidate, post-fire listing IS_EXTANT=True, match plausible.

Regression check vs stage 3: No regression vs stage 3: protrusions reduced and ridge tokens removed; scores unchanged because evidence gap, not form cleanup, is binding. Re-sculpt when digitized.
