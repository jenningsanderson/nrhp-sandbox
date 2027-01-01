---
nrhp_ref: '94000086'
name: Saints Peter and Paul Catholic Church
state: iowa
county: Pocahontas
city: Pocahontas
address: 16 Second Ave. NW
gers_id: 8d0a9f12-4abd-4d1b-8bd5-7826ae1b7b9a
status: held
held_reason: "IDENTITY GATE despite passing scores: outline 627.7 m2 is ~double documented 32x90 ft church (267 m2), merged with eastern neighbour; church placed in west half by inference, east half empty."
footprint_problem: too-big
lon: -94.67125600
lat: 42.73469500
eave_height_m: 6.8
total_height_m: 17.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000086.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000086.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000086
quality:
  verdict: HELD
  mean: 3.70
  scores: {massing_roof: 4.5, openings_bays: 4.0, features: 4.0, materials_color: 4.0, footprint_fit: 2.0}
  footprint_problem: too-big
  held_reason: "IDENTITY GATE despite passing scores: outline 627.7 m2 is ~double documented 32x90 ft church (267 m2), merged with eastern neighbour; church placed in west half by inference, east half empty."
  review_status: "independent re-judge (did not sculpt/fix), 2026-12-31 stage-5; see JUDGE.md"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -94.67125600
  lat: 42.73469500
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 010300000001000000050000002aaa7ea5f3aa57c015580053065e4540b936548cf3aa57c08d4127840e5e45400af5f411f8aa57c0cf30b5a50e5e45407b681f2bf8aa57c056478e74065e45402aaa7ea5f3aa57c015580053065e4540
  bbox: [-94.671397, 42.734568, -94.671115, 42.734822]
publishable: false
---

# 94000086 - Saints Peter and Paul Catholic Church

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **held, HELD**. Nomination
Text+Photos PDFs digitized and read/viewed (cache-first, NPS pdfhost);
Mapillary not needed.

## Evidence (nomination/inventory description read; photos viewed)

- Section 7: 1883/moved 1894/enlarged 1895, 1.5-storey wood frame 32x90 ft, narrow clapboards, concrete foundation, light-green asphalt shingles, three-storey projecting belfry tower, paired brackets, elliptical coloured fanlight over double doors, circular tower window, six 2'10"x7'1" round-hooded side windows per side, sheet-metal lantern top, concrete steps, rear chimney.
- Photos: white clapboard nave, tall tower with louvre arch, sunburst fan, bracketed cornice, octagonal lantern/dome + cross, round-arch side windows.

## Match decision

Top candidate `8d0a9f12` accepted on point-in-footprint identity. **footprintProblem: outline 627.7 m2, ~23x28 m — roughly double the documented 32x90 ft (9.75x27.4 m, 267 m2) church, i.e. merged with the neighbouring building to the east; church modelled in the west half of the outline (centreline u=-5.6), east half left empty. Which half is the church is inferred, not surveyed. Anchor unverified.**

## Stages

1. Massing: White clapboard nave 9.75x24.7 m + projecting tower, gable roof 10.3 m, lantern/dome/cross to 17.5 m, in west half of merged outline.
2. Openings/features: doors, windows, entrance features per evidence above.
3. Materials/refinement: bands/cornice/trim, palette below. Candidate = stage 3, HELD.

## Palette / heights

Wall [0.93, 0.92, 0.89, 1], roof [0.42, 0.5, 0.44, 1], accent [0.55, 0.42, 0.3, 1], texture clapboard.
Eave 6.8 m, total 17.5 m (photo proportion / documented size).

## Gaps

- East/west half assignment inside merged footprint inferred.
- Coloured-glass fanlight/circular window as accent discs, no tracery.

## Independent judge (2026-12-31, did not sculpt)

Verdict **HELD**, mean 3.70 (massing/roof 4.5, openings/bays 4.0, features 4.0, materials/color 4.0, footprint fit 2.0); footprint_problem: too-big; status: held. Largest discrepancy: IDENTITY GATE despite passing scores: outline 627.7 m2 is ~double documented 32x90 ft church (267 m2), merged with eastern neighbour; church placed in west half by inference, east half empty. Model itself (nave, 3-storey belfry, lantern/dome/cross, round-arch windows) matches Section 7/photos well. Fixes: Verify which half is the church (imagery/address) or rematch to split footprint before finishing; add fanlight tracery/brackets detail. Regression/detail: Six round-arch side windows regular; silhouette tower/lantern/cross verified, not a spire substitution. Full review in `JUDGE.md`.

## Stage 5 fix round (2026-12-31, held pending re-judge)

Fanlight tracery mullions/transom bar added, tower cornice brackets strengthened on front and both sides. Regression: round-arch windows regular, lantern/dome/cross silhouette unchanged. Identity gate unchanged — merged double-size outline, church-in-west-half still inferred; split/rematch verification still owed. Saved `rounds/stage-5.gltf` (= candidate), re-rendered `render.png`. Status remains **held** pending independent re-judge; quality scores unchanged.

## Independent re-judge (2026-12-31, stage-5 candidate; did not sculpt/fix)

Verdict **HELD**, mean 3.70 (massing/roof 4.5, openings/bays 4.0, features 4.0, materials/color 4.0, footprint fit 2.0); footprint_problem: too-big; status: held; publishable: false. Prior mean 3.70 (+0.00). Largest discrepancy: IDENTITY GATE despite passing scores: outline 627.7 m2 is ~double documented 32x90 ft church (267 m2), merged with eastern neighbour; church placed in west half by inference, east half empty. Fixes: Verify which half is the church (imagery/address) or rematch to split footprint before finishing. Regression/detail: Fanlight tracery/brackets added (features already 4.0, no score change); round-arch windows regular, lantern/dome/cross silhouette unchanged, no regression. Identity gate unchanged. Full review in `JUDGE.md` (Re-Judge section). This supersedes the stage-3 judge scores and held-pending-re-judge note above.
