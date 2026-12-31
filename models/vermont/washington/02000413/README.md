---
nrhp_ref: '02000413'
name: Jones Brothers Granite Shed
state: vermont
county: Washington
city: Barre
address: 720 N. Main St., VT 302
gers_id: 520a2dc4-81ee-475c-b733-c6b7e668a1d8
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Stage-5 fix lands:
  ell connected, four louvred cupolas and clerestory band legible, paired windows/sliding doors enlarged.
  Still a simplified long shed inside a merged 91x54m footprint; 25-bay rhythm and 6/6-9/9 transom detail
  are only approximated and wing/ell partition remains inferred.'
lon: -72.521111905
lat: 44.211654440000004
eave_height_m: 5.5
total_height_m: 9.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000413.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000413.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000413
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 3
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Stage-5 fix lands:
    ell connected, four louvred cupolas and clerestory band legible, paired windows/sliding doors enlarged.
    Still a simplified long shed inside a merged 91x54m footprint; 25-bay rhythm and 6/6-9/9 transom detail
    are only approximated and wing/ell partition remains inferred.'
  sculptor_agent: 5a3ece80-c156-45e5-a04b-326a7284145a
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3.5
  - 3
footprint_problem: merged/complex footprint (91x54m bounding) includes wings/ell and later appendages;
  main shed modelled at documented 290ft length inside footprint, wings/ell as sub-blocks
sculpt: sculpt.py
anchor:
  lon: -72.521111905
  lat: 44.211654440000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001500000089bd06335c2152c008f53e9f121b4640208ce953582152c07ec34483141b4640aa8c3512572152c08d2782380f1b4640b6ca5d95552152c00a8be5f10f1b4640f7297dd7562152c0fb26a83c151b4640fe310807562152c0e973ffa2151b46400ff91d79562152c00c44aa83171b464077ed77cd502152c052a280481a1b4640dcaf4c09522152c0678aef7a1f1b46406b3986b6522152c0aff435261f1b46408e0f690a532152c072045f87201b4640bfd364c65b2152c00f6503441c1b4640060dfd135c2152c0cd412b8b1d1b464035b6d7825e2152c05759805b1c1b4640c4e688215e2152c09f2523c21a1b4640b53a94fc632152c0a692a6e6171b46404bd2904c622152c0331e00cc101b46406fdf5971602152c03e6a5db4111b46406331a0cd602152c06de8c138131b4640183037ce5c2152c0efeeb72c151b464089bd06335c2152c008f53e9f121b4640
  bbox:
  - -72.5217277
  - 44.211402
  - -72.5205568
  - 44.2119302
publishable: false
---

# 02000413 — Jones Brothers Granite Shed

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement; no
stage-4, judge gate), `stage-5.gltf` (judge-fix round). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30. Nomination Text/Photos PDFs fetched sequentially cache-first from NPS into
`cache-washington` (84 files, no 429); Section 7 read and photos viewed where
digitized - placeholder PDFs and substitute sources are labelled in Evidence.
**Stage-5 fix applied — awaiting independent re-judge; no score claimed.**

## Evidence (Section 7 + photos)

- 1895 straight granite shed, 290x75ft, 25-bay, clapboard, gable roof with 4 ventilating cupolas, shed-roof wings along eavesides, clerestory windows above wing roofs (Section 7).
- Paired 6/6 and 9/9 windows with 9-light transoms; oversized sliding double doors on three sides for rail movement of granite blocks; east gable front with sliding door and 5 upper windows.
- 1923 one-story gable-on-hip ell (recreation room/office) projecting south, 9x2 bays, square 9-light windows; blacksmith shop and demolished Building No.3 not modelled. Photos viewed.

## Match decision

reassigned within NRHP polygon: 520a2dc4 (2493m2) is the long straight shed; smaller polygon footprints are blacksmith shop/appendages, rejected. Chosen 520a2dc4-81ee-475c-b733-c6b7e668a1d8 score 30.0, dist 179.8m,
area 2493.2m2, Overture height 6.8, name None,
evidence ['polygon-overlap 1.00']. Anchor = footprint ring vertex-mean
(-72.521111905, 44.211654440000004), never the NRHP point [-72.52375745661135, 44.21236396531266].
Footprint problem: merged/complex footprint (91x54m bounding) includes wings/ell and later appendages; main shed modelled at documented 290ft length inside footprint, wings/ell as sub-blocks.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 5.5m/ridge 9.5m from lofty single-story shed + photos; cupolas to 11.4m; Overture height 6.8m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage-5 judge fix (2026-12-30)

Independent stage-3 judge: HELD, mean 2.7 (massing/roof 2.5, openings/bays 2.5, features 2.5, materials/color 3, footprint fit 3). Largest discrepancy: Long shed mass reads, but roof planes are warped/triangulated, the 1923 ell sits detached with a gap, four cupolas are tiny flat blocks, and paired tall 6/6-9/9 windows with transoms and oversized sliding doors shrink to sparse small openings. Beige clapboard/grey roof are plausible; clerestory above shed wings is barely legible.

Fix applied in `sculpt.py` (stage-5 = `candidate.gltf` = `rounds/stage-5.gltf`): Connected the detached 1923 ell to the south wing with a matching gabled link, enlarged the four cupolas with louvred sides, added a continuous clerestory band above both shed wings, widened paired windows and oversized sliding doors, and gave the east gable its sliding door with five upper windows; wing roof slabs rebuilt as oriented prisms (no warped box slabs). Rendered and checked against the stage-3 candidate for regression (massing, footprint partition and window rhythm retained except where the fix deliberately changed them). Awaiting independent re-judge; no score claimed by the fixer.
