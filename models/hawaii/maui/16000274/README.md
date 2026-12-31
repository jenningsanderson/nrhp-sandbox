---
nrhp_ref: 16000274
name: Kahului Railroad Administration Building
state: hawaii
county: Maui
city: Kahului
address: 101 E. Kaahumanu Ave.
gers_id: 6c3565b2-a545-4b7c-ba79-df3bc04b04dc
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; east 1954 L wing absent from matched footprint, not modelled
lon: -156.46453178571429
lat: 20.892842357142857
eave_height_m: 3.8
total_height_m: 4.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000274.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000274.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000274
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues; east 1954 L wing absent from matched footprint, not modelled
  sculptor_agent: 739971ce-923f-49bb-b736-c5f39e3deea4
  judge_agent: 22116aa5-2b3f-445b-9e5f-928d12ab45b0
  fix_agent: 2f9b3629-368e-4f51-b300-581e83dbc870
  rejudge_agent: 8809c482-49cc-459d-8920-5d81735bc59b
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -156.46453178571429
  lat: 20.892842357142857
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000b2648ee5dd8e63c05e81e84999e434403543aa28de8e63c0503750e09de43440f31fd26fdf8e63c0643e20d099e43440705b5b78de8e63c08ac745b588e43440be8575e3dd8e63c01edd088b8ae43440ca332f87dd8e63c09911de1e84e43440a8ab3b16db8e63c0ad3594da8be434405437177fdb8e63c05b94d92093e434405a677c5fdc8e63c05dfc6d4f90e434401e3526c4dc8e63c0e884d04197e4344053e9279cdd8e63c0ccd3b9a294e43440d6e1e82add8e63c017b83cd68ce4344029af95d0dd8e63c000c45dbd8ae434401d740987de8e63c0897c975297e43440b2648ee5dd8e63c05e81e84999e43440
  bbox:
  - -156.464775
  - 20.892641
  - -156.464244
  - 20.893034
publishable: false
---

# 16000274 - Kahului Railroad Administration Building

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly, with a
`FOOTPRINTS` literal carrying GERS ID, Overture version 4 and
lon/lat outline). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the
nomination photos. No generic generator, no photo textures. Index/county
README are the coordinator's; not touched here.

Evidence label: Text Section 7 read; Photos PDF is not a valid PDF (1,965-byte placeholder), photos viewed in Text PDF pp.27-28 (Photos 1-2, facade) + photo log/plan p.19.

## Evidence (nomination Section 7, read; photos, viewed)

- "single-story, reinforced concrete building with a plaster finish, rendered in a classical revival style. The T-shaped 1924 section ... shallow-pitched, corrugated metal, hipped roof with overhanging closed eaves ... 16\"-high raised foundation"
- "104'-2\"-long facade ... five bays wide, each bay demarcated by Doric pilasters ... architrave"; centre bay outset 6 ft, infilled entry 7-ft window flanked by 22-in windows with transoms; paired 4-ft 1/1 sash; right corner bay side-entry lanai with 30-in masonry balustrade
- "main body ... 29'-4\"-wide"; "rear central wing extends backward 45'-4\" ... three bays ... rear bay, which contains a vault, has no windows"
- "In 1954, two L-shaped wings were added ... 89'-4\" long, foot of L 52'-4\" ... shallow corrugated metal, hipped roofs ... inset 6-ft lanai wraps courtyard facades"; covered walkways on chamfered posts
- Photo 1: tan plaster facade, white pilasters, teal window/eave trim, centre bay taller, lanai opening at right

## Match decision

Chosen `6c3565b2` (2.8 m, polygon-overlap 0.87, 936.3 m2): merged footprint containing the 1924 T (front bar 33.7 m in model frame vs documented 31.7 m facade, rear wing) and the west 1954 L wing (B). The east L wing (C) is absent from this footprint outline; it is NOT invented outside the footprint and is flagged held for coordinator/judge - if C is a separate GERS it needs a multi-footprint decision.

## Stages

1. Massing: footprint-locked volumes and roof forms per Section 7/photos (see sculpt.py comments).
2. Openings/features: documented bay/window/door counts and identity features.
3. Materials/refinement: palette, bands/trim and signature details; candidate judged next by a separate agent.
5. Stage 5 fix (judge HELD 3.00): centre bay outset corrected to documented 6 ft (1.83 m) by recessing the flanking front to v=-18.37 with centre front on the footprint front; shallow hip roofs lowered; east corner lanai opened (balustrade + post at front plane, 4 ft + 2 ft + 2 ft sash on recessed back wall); paired facade sash and centre infill/flankers as regular boxes, pilasters/architrave proud of the wall; walkway posts and B-wing inset lanai posts/shed added; plaster (stucco) texture, teal eave trim tight to wall, wall panelization. East 1954 L wing still absent from the matched footprint and not invented outside it; flag retained.

## Palette / heights

Eave 3.8 m / hip ridge 5.4 m from facade Photo 1 proportion; no Overture height. Wall/roof/accent colours in sculpt.py from photos and Section 7 materials.

## Gaps

- East 1954 L wing (Building C) not modelled - absent from matched footprint
- Flambeaux fixtures, signage lettering, vault interior not modelled; B-wing office fronts simplified

## Judge reviews

# Judge review - 16000274 Kahului Railroad Administration Building

Independent judge (did not sculpt this model). Judge id: 22116aa5-2b3f-445b-9e5f-928d12ab45b0
Date: 2026-12-30. Evidence: README.md, sculpt.py, render.png, nomination Section 7 and photos in .cache-nrhp-text/16000274.pdf / .cache-nrhp-photos/16000274.pdf (pages rendered to PNG and viewed; placeholder/invalid Photos PDFs noted in README where applicable). Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Scores are massing/roof, openings/bays, features, materials/color, footprint fit, each /5 in 0.5 steps.

Final scores: 3.0/2.5/3.0/3.5/3.0 = 3.00
Verdict: HELD
Largest discrepancy: East 1954 L wing is entirely missing, so the documented symmetrical pair of L wings around a courtyard reads as a one-sided complex; the five-bay Classical Revival facade also does not read cleanly in the render.

## Justification
- Massing/roof 3.0: 1924 front bar (31.0 m vs documented 104'-2"=31.7 m; 9.0 m vs 29'-4"=8.9 m), rear central wing and west 1954 L wing with shallow hips are present. But the east L wing (Building C) is absent, the centre bay is outset only 0.7 m from the modelled front (documented 6 ft=1.83 m) and merely flush with the footprint front at v=-20.2 while the flanking front is recessed to v=-19.5, and the centre hip is too prominent against Photo 1's very shallow roofs.
- Openings/bays 2.5: paired 4-ft sash in the correct bays, centre 7-ft infill with 22-in flankers and transoms, and rear-wing windows are coded, but render.png shows only a few distorted triangular teal openings on the facade, the right-corner lanai is a wide window plus balustrade box rather than an open lanai with three back-wall sash (4 ft + 2 ft + 2 ft) and double door, and B-wing courtyard fronts are simplified to five windows with no inset lanai/posts/glass office fronts.
- Features 3.0: pilasters, architrave, balustrade, foundation band and covered walkway are attempted. Pilasters/architrave blend into the wall colour instead of reading white as in Photos 1-2, the walkway is a floating gable slab across the courtyard with no chamfered posts, and flambeaux/signage are absent (minor).
- Materials/color 3.5: tan plaster, brown shallow hip roofs and teal window/eave trim match Photos 1-2 well; ashlar texture label is wrong for plastered concrete and teal eave band floats offset from the wall.
- Footprint fit 3.0: model sits largely inside the merged 41.6 x 43.3 m UV footprint and B-wing/rear-wing alignment is close, but the footprint itself contains only 1924 T + west L, so footprint fit cannot cure the missing east wing; front-bar recess noted above also means the model does not occupy the footprint's front edge except at centre.
- Regression/detail: candidate.gltf hash-matches rounds/stage-3.gltf. Added pilasters/trim in stage 3 do not restore bay rhythm because openings remain triangular/distorted in the render; regular paired sash must render as regular rectangles. Fix first: resolve east wing as separate/multi-footprint or explicitly accept one-wing model, rebuild facade/lanai openings, add walkway and B-lanai posts.

Ship with quality noted per SKILL.md; HELD here means below the pass bar and queued for another fix round, not withheld.

## Re-judge (independent, stage-5 fix)
Re-judge scores: 3.0/3.5/3.5/3.5/3.0 = 3.30
Verdict: HELD
Largest discrepancy: East 1954 L wing (Building C) is still entirely missing, so the documented symmetrical pair of L wings around a courtyard reads one-sided; this is a footprint/multi-GERS decision, not cured by the stage-5 facade fixes.
Regression check: candidate.gltf hash-matches rounds/stage-5.gltf (f72ea8b7...), differs from stage-3; centre bay now outset documented 1.83 m, paired sash/centre infill render as regular teal rectangles, east lanai is open with balustrade and recessed sash, walkway and B-wing lanai posts added, plaster texture and tight teal trim — no regression, roofs remain low-contrast tan against walls. Below pass bar on mean (3.30 < 3.5); ship with quality noted.
