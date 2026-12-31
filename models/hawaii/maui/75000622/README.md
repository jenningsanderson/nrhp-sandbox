---
nrhp_ref: 75000622
name: Kaahumanu Church
state: hawaii
county: Maui
city: Wailuku
address: S. High St.
gers_id: 2e75356b-bd9c-4311-9103-b671a618e26b
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; merged footprint; annex/connector identity unverified
lon: -156.49738017272728
lat: 20.89350590909091
eave_height_m: 5.2
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75000622.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75000622.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75000622
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; merged footprint; annex/connector identity unverified
  sculptor_agent: 739971ce-923f-49bb-b736-c5f39e3deea4
  judge_agent: 22116aa5-2b3f-445b-9e5f-928d12ab45b0
  fix_agent: 2f9b3629-368e-4f51-b300-581e83dbc870
  rejudge_agent: 8809c482-49cc-459d-8920-5d81735bc59b
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -156.49738017272728
  lat: 20.89350590909091
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001700000034886aa5eb8f63c07dfdb561b9e434401994c4edeb8f63c08e00135dbce4344099d71187ec8f63c018946934b9e4344025fac621ec8f63c0152b5904b5e434408841aa72eb8f63c0c5ddc5a0b8e43440910f7a36eb8f63c0149bea24b6e434402c05ee8aea8f63c0fad6e2aeb9e434406df47bacea8f63c053a6e210bbe43440088b2f7fea8f63c09aaecc00bce434400e620c51ea8f63c03c229518bae4344074fc06dce98f63c0f96e4e80bce4344074cef4b7e98f63c0dc2dc901bbe43440bed3090de98f63c045ecb886bee43440d03efb36e98f63c0688e5143c0e434401ef34b0ee98f63c03e23111ac1e4344097d58569e98f63c02ac01ce2c4e434404d2f3196e98f63c037b68df5c3e43440d3ed36b9e98f63c0307d5468c5e434401a2433cdea8f63c00fd3beb9bfe43440975c209cea8f63c06f57f9afbde43440b4160be8ea8f63c0889fff1ebce43440643db5faea8f63c0e7bba5e6bce4344034886aa5eb8f63c07dfdb561b9e43440
  bbox:
  - -156.497623
  - 20.8933871
  - -156.4971986
  - 20.8936372
publishable: false
---

# 75000622 - Kaahumanu Church

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly, with a
`FOOTPRINTS` literal carrying GERS ID, Overture version 1 and
lon/lat outline). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the
nomination photos. No generic generator, no photo textures. Index/county
README are the coordinator's; not touched here.

Evidence label: Text Section 7 read (OCR scan); Photos PDF 1 photo viewed (front three-quarter, facing southwest from South High Street, Feb 1974).

## Evidence (nomination Section 7, read; photos, viewed)

- "large blue stone structure with wall more than two feet thick ... high-pitched gable roof with no overhang"; "gable ends enclosed by wood frame ... clapboard siding ... single window in the gable wall at both front and rear"
- "four bays in depth with each bay having a single tall Gothic arched window"; "two-stage batted [battered] stone buttresses" between windows, diagonal corner buttresses, rusticated quoins
- "open entry porch with a similar pitch small gable roof ... supported by three columns ... Gothic arch form cut from the wood gable wall"; "exterior finished in plaster"
- "elaborate three-stage wooden belfry": square stage with pilasters + small hip, smaller square clock stage (face in each of three sides), octagonal louvered Gothic stage, low octagonal hip "pierced by a central high pitched octagonal wooden spire capped by a sphere"
- Photo 1: white plaster gable front, dark steep roof, tall white belfry/clock/spire over front, entry stairs at left

## Match decision

Chosen nearest `2e75356b` (29.3 m, 416.4 m2, irregular merged outline, long axis 35 deg NE-SW matching Photo 1 'facing southwest from South High Street'): nave modelled on its NE portion, low annex/connector blocks fill the SW merged remainder (identity unverified - possibly parish hall). Second candidate `d64b733f` (30.4 m, 600.3 m2, plain 30.7 x 20.1 m rectangle west) rejected: 20.1 m width is far wider than a four-bay nave and it has no church-like subdivision.

## Stages

1. Massing: footprint-locked volumes and roof forms per Section 7/photos (see sculpt.py comments).
2. Openings/features: documented bay/window/door counts and identity features.
3. Materials/refinement: palette, bands/trim and signature details; candidate judged next by a separate agent.
5. Stage 5 fix (judge HELD 2.80): nave pulled inside the footprint church rectangle (u 0..17, rear no longer overhanging the connector notch), four Gothic bays at regular rhythm; entry porch opened (solid side walls removed; platform, steps, three columns, Gothic arch in porch gable); clock faces reduced, louver stage slimmed, spire lengthened/slimmed to 23.8 m; annex/connector lowered, corner quoin boxes removed, plaster (stucco) walls, wall panelization. Annex/connector identity still unverified and flagged; nothing invented outside the footprint.

## Palette / heights

Nave eave 5.2 m / ridge 9.2 m, belfry spire to 22.2 m, from Photo 1 proportion; no Overture height. Wall/roof/accent colours in sculpt.py from photos and Section 7 materials.

## Gaps

- Annex/connector identity unverified; clock hands, wood scallops at eaves, Gothic tracery simplified
- Belfry heights from photo proportion only

## Judge reviews

# Judge review - 75000622 Kaahumanu Church

Independent judge (did not sculpt this model). Judge id: 22116aa5-2b3f-445b-9e5f-928d12ab45b0
Date: 2026-12-30. Evidence: README.md, sculpt.py, render.png, nomination Section 7 and photos in .cache-nrhp-text/75000622.pdf / .cache-nrhp-photos/75000622.pdf (pages rendered to PNG and viewed; placeholder/invalid Photos PDFs noted in README where applicable). Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Scores are massing/roof, openings/bays, features, materials/color, footprint fit, each /5 in 0.5 steps.

Final scores: 3.0/2.5/3.0/3.0/2.5 = 2.80
Verdict: HELD
Largest discrepancy: Merged footprint is filled with unverified low annex/connector blocks that stretch the model to ~43 m and dilute the church, while the nave rear overhangs the footprint and the signature belfry/spire is short and crude.

## Justification
- Massing/roof 3.0: steep-gabled nave (20.0 x 11.5 m, eave 5.2/ridge 9.2 m), front entry porch and three-stage belfry are present and recognisable. But low annex (u -23..-13) plus connector (u -13..-3) make a 42.6 m complex in which the church is only the eastern half; annex identity is unverified, so this may be modelling a neighbouring parish hall as part of the church. Belfry spire to 22.2 m still reads short/thick against Photo 1's tall slender spire dominating the front.
- Openings/bays 2.5: four tall Gothic windows per side, front/rear gable windows and front door are coded at correct bay rhythm, but in render.png side windows are distorted triangular shapes, only about two read per side, Gothic arch/tracery does not read, and the clock disc is an oversized black circle. Entry porch is modelled with solid side walls (sides=NES) so the documented open porch on three columns with Gothic arch cut in the wood gable does not read; entry stairs absent.
- Features 3.0: two-stage buttresses, corner boxes, porch columns/pedestal, clock stage, octagonal louvered stage, octagonal hip/spire and sphere cap are all attempted - the right inventory. Execution is crude: buttresses are plain stacked boxes, corner quoins are full-height trim boxes, louver openings are black boxes stuck on the octagon, sphere is a short cylinder.
- Materials/color 3.0: dark steep roof and pale walls match the black-and-white photo in value; beige stone texture does not distinguish plastered blue-stone walls from white clapboard gable ends/belfry, both documented in Section 7.
- Footprint fit 2.5: annex/connector fill the merged SW footprint, but nave u -3..17 / v -5.5..6 overhangs the footprint at its rear (footprint at u -3..0 is only a narrow connector notch, v approx -4.3..1.7), and filling a merged outline with invented-identity blocks is not footprint fit for the church itself. Anchor unverified.
- Regression/detail: candidate.gltf hash-matches rounds/stage-3.gltf. Stage-3 belfry detail added the oversized clock disc and black louver boxes - complexity without silhouette accuracy; spire-vs-photo proportion is the detail failure. Fix first: decide annex identity (model church only or document annex), pull nave inside footprint, lengthen/slim spire, open the porch, make Gothic windows regular.

Ship with quality noted per SKILL.md; HELD here means below the pass bar and queued for another fix round, not withheld.

## Re-judge (independent, stage-5 fix)
Re-judge scores: 3.0/3.5/3.5/3.0/3.0 = 3.20
Verdict: HELD
Largest discrepancy: Low annex/connector blocks of unverified identity still stretch the complex to ~43 m with blank walls, diluting the church; whether they are part of Kaahumanu Church or a neighbouring parish hall is undecided.
Regression check: candidate.gltf hash-matches rounds/stage-5.gltf (9858d661...), differs from stage-3; nave pulled inside footprint (no rear overhang), four Gothic windows per side now read as regular pointed openings between buttresses, porch opened with columns/steps, clock reduced, spire lengthened/slimmed and now dominates correctly, quoin boxes removed — no regression. Below pass bar on mean (3.20 < 3.5); ship with quality noted.
