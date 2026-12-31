---
nrhp_ref: 13000458
name: Kaluakini, William K., House
state: hawaii
county: Maui
city: Lahaina
address: 450 Front St.
gers_id: 6115f630-0b05-4058-a818-3316a79a79e8
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; text-only (photos not digitized); Lahaina 2023 fire survival
  unverified at 450 Front St
lon: -156.67110250000002
lat: 20.864635999999997
eave_height_m: 3.45
total_height_m: 5.45
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000458.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000458.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000458
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 2.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; text-only (photos not digitized); Lahaina 2023 fire survival
    unverified at 450 Front St
  sculptor_agent: 1b6508ac-f0b3-4e9c-bf7a-0af04f91191c
  judge_agent: b7a66d08-68f4-40d4-926b-0289bb9b0c3d
  fix_agent: afa0264f-cea8-4f9e-9dec-f6ef815800a5
  rejudge_agent: 59c320d9-0290-41da-8594-38fc6daad973
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -156.67110250000002
  lat: 20.864635999999997
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000744353767a9563c0b9895a9a5bdd344086c8e9eb799563c0170d198f52dd34406f2d93e1789563c0bc5983f755dd34405da8fc6b799563c05ed6c4025fdd3440744353767a9563c0b9895a9a5bdd3440
  bbox:
  - -156.671199
  - 20.864541
  - -156.671006
  - 20.864731
publishable: false
---

# 13000458 - Kaluakini, William K., House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 4,
and lon/lat outline at line start). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with nomination
evidence. No generic generator, no photo textures. Index/county README are
the coordinator's; not touched here. Quality verdict PENDING-JUDGE.

## Evidence

Section 7 read in detail; Photos NOT digitized (placeholder page: "The PDF file for this National Register record has not yet been digitized") - TEXT-ONLY. Quotes: "one story in height, four bays in width and four bays in length, and measures 50 x 48.4 ft"; "gable-on-hip roofs...circular-sawn wood shingles and two large cross gables whose ends are fenestrated with louvered wood vents"; "wide porch on two sides...9.5 and 8.6 ft in depth...paired, tapered square box columns...knee wall 2.375 ft"; "nine-light wood sash over single light wood sash"; "five concrete risers"; bay window in west wall of master bedroom.

## Match decision

Chosen nearest 6115f630 (3.0 m, 241.6 m2, 16.7 x 14.4 m, Overture height 3.73 m): dimensions fit documented 50 x 48.4 ft (15.2 x 14.7 m, 225 m2) plus porch, height fits one story. 96c0ff11 (8.1 m, similar size but height 6.54 m) rejected - two-story neighbour, contradicts documented one story. LAHAINA 2023 FIRE FLAG: 450 Front St is in the fire-affected Front St corridor; IS_EXTANT=Unknown, listed 2013. The Overture footprint may be pre-fire geometry retained in source data or a rebuild; survival of the historic house is UNVERIFIED from available evidence. Model shows documented historic form; judge/coordinator should flag destroyed/uncertain.

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py).
2. Openings/features: documented doors/windows/porch-lanai features.
3. Materials/refinement: trim bands, vents/columns/steps, palette.

## Palette / heights

Eave 3.45 m, total 6.05 m (evidence in sculpt.py/README above;
Overture height where available noted in match decision).

## Gaps

No photos - colours, exact bay rhythm, and cross-gable placement from text only. Fire survival unverified (above). Scroll-sawn rafter tails hinted, not detailed.

## Stage 5 fix round (judge HELD 3.20, TEXT-ONLY)

No new evidence invented; invented colours and Lahaina-fire survival flag
unchanged. Only judge-named form defects: cross gables shrunk (west
4.6 m wide, ridge 5.0 m; north likewise, outer gable ends only) and main
roof lowered (total 6.05 -> 5.45 m) so roof no longer dominates the
one-storey bungalow; louvered vents shrunk to fit; bay window rebuilt as
cant bay with sash rail; paired porch columns given stepped taper; wall
panelization against facet-clipped windows. Saved rounds/stage-5.gltf,
re-rendered render.png. Front-matter verdict/heights left for
coordinator/re-judge.

## Judge reviews

# Independent judge review — 13000458 Kaluakini, William K., House

Judge agent: b7a66d08-68f4-40d4-926b-0289bb9b0c3d (independent judge, did not sculpt; Maui tranche A)
Evidence judged: README.md, sculpt.py, render.png, nomination Section 7 and photos from cache where digitized (see per-building notes). Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit.

Final scores: 3.5/3.0/3.5/2.5/3.5 = 3.20
Verdict: HELD
Largest discrepancy: Cross-gable roof scale in a text-only model with unverified Lahaina-fire survival: render cross gables are huge steep triangles overwhelming the gable-on-hip roof, colours are invented (no photos), and the 450 Front St footprint may be pre-fire geometry (IS_EXTANT=Unknown).

## Per-category justification

- Massing/roof 3.5/5: Judged against Section 7 text and footprint only (photos not digitized — text-only, stated explicitly). One-storey, wide porch on two sides (9.5 ft west / 8.6 ft north decks modelled at 2.95/2.6 m), gable-on-hip with two cross gables and deep eaves all follow the text. But cross gables render as oversized steep pyramids and total height 6.05 m makes the roof dominate a one-storey bungalow; asymmetrical massing in text is modelled near-symmetric.
- Openings/bays 3.0/5: Four-bay rhythm, paired west entry doors, single north door, regular sash and west bay window present. Nine-over-one sash, nine-light transoms and Craftsman door glazing (repeated motif in text) are plain dark slots; bay is a flat glass band, and several windows are clipped by triangular wall facets in render.
- Features 3.5/5: Strongest category: paired tapered box columns on a knee wall both porch sides, louvered cross-gable vents, five concrete risers, rafter-tail hints. Knee wall is a blank solid, columns untapered in effect, scroll-sawn tails token-sized.
- Materials/color 2.5/5: No photos, so cream walls/brown wood-shingle roof are invented; wall texture is clapboard not box-frame single-wall, roof shingle character absent. Cannot verify palette from text.
- Footprint fit 3.5/5: Nearest candidate at 3.0 m; modelled 14.4 x 16.7 m versus documented 50 x 48.4 ft (15.2 x 14.7 m) plus porch — close, one axis oversize; two-storey neighbour correctly rejected on height. LAHAINA 2023 FIRE FLAG: 450 Front St, listed 2013, IS_EXTANT=Unknown; footprint may be pre-fire geometry or a rebuild and survival of the historic house is unverified. Model shows documented historic form; identity of footprint as extant building not proven.

## Regression / detail pass
- Window regularity: checked against text/photo bay rhythms above; invented-regular rear/side fenestration and triangular/bow-tie window and wall-facet artifacts in render.png are defects, not detail.
- Silhouette details: roof form, porch/portico, gables, louvers/vents and steps checked against Section 7/photos above; no statues/finials/signage documented for this building.
- Identity/match: see footprint-fit justification above, including reassignment and Lahaina-fire flags where applicable.
- No sculpt.py/README/index edited by judge; stage-3 candidate judged unchanged.


## Re-judge (independent, stage-5 fix; did not sculpt or fix)

Evidence re-judged: JUDGE.md initial scores, README.md incl. stage-5 note, sculpt.py, new render.png; nomination text/photos as cited in initial review (digitized/text-only/not-digitized status unchanged). Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3.

Re-judge scores: 3.5/3.0/3.5/2.5/3.5 = 3.20
Verdict: HELD
Largest discrepancy: Text-only model with invented colours and unverified Lahaina-fire survival; brown roof planes still dominate render and obscure openings/bay.

Massing/roof 3.5: cross gables shrunk (4.6 m wide, ridge 5.0 m), total lowered 6.05 to 5.45 m, gable-on-hip/deep eaves follow Section 7; render roof still overwhelms one-storey bungalow. Openings 3.0: four-bay rhythm, paired doors, cant bay with sash rail coded, but nine-over-one/transom motif still plain slots and windows are obscured/clipped in render. Features 3.5: paired stepped-taper porch columns, knee wall, shrunk louvered vents, five risers. Materials 2.5: no photos, cream/brown palette invented, clapboard not box-frame single-wall. Footprint 3.5: nearest candidate, dimensions close; 450 Front St fire survival unverified.

Regression check vs stage 3: No regression vs stage 3: smaller cross gables/vents, tapered columns and cant bay improve form; materials-evidence and fire-survival flags unchanged and binding.
