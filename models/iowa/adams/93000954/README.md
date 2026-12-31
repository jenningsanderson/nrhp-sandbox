---
nrhp_ref: '93000954'
name: Corning Opera House
state: iowa
county: Adams
city: Corning
address: 800 Davis Ave.
gers_id: c5db4551-9e04-4035-b691-685298c0890d
status: held
held_reason: independent re-judge stage-5 mean 2.90; see JUDGE.md Re-Judge
lon: -94.73391993
lat: 40.99022060
eave_height_m: 10.6
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000954.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000954.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000954
quality:
  verdict: HELD
  score: 2.90
  mean: 2.90
  scores: {massing_roof: 3.0, openings_bays: 3.0, features: 2.5, materials_color: 3.5, footprint_fit: 2.5}
  footprint_fit: 2.5
  footprint_problem: too-big
  held_reason: independent re-judge mean 2.90; see JUDGE.md
  review_status: "independent re-judge (did not sculpt/fix), 2026-12-31 stage-5; see JUDGE.md"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -94.73391993
  lat: 40.99022060
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 0103000000010000000b000000ee71f096f5ae57c03e0fa441c07e444005b4be92f5ae57c05b087250c27e444082148612f7ae57c01a47f652c27e4440cc51369bfdae57c073785270c27e4440cbdb6c07feae57c085b53176c27e4440a273c817feae57c03c50a73cba7e44407cfec57df5ae57c02a13c836ba7e4440059db580f5ae57c09fef0280be7e4440e77dd23ff7ae57c07b754474be7e4440c91f0c3cf7ae57c07acb3049c07e4440ee71f096f5ae57c03e0fa441c07e4440
  bbox:
  - -94.7342586
  - 40.9900578
  - -94.7337336
  - 40.9903095
publishable: false
---

# 93000954 - Corning Opera House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round, held pending re-judge). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **HELD** (independent judge mean 2.80). Nomination
Text+Photos PDFs digitized and read/viewed (cache-first in iowa nps-cache,
sequential fetch, no 429); Mapillary not needed.

## Evidence (nomination Section 7 read; photos viewed)

1902, 45x100 ft (13.7x30.5 m), 2.5-story brick + raised ashlar limestone basement, hipped roof behind low parapet, west facade 3 bays (north narrower, theater door), south facade 5 bays, pedimented cut SW corner with semicircular 2nd-floor metal bay, conical roof+ball, Opera House pediment, west 3-sided hip-roofed bay center, storefronts cast-iron pilasters, segmental brick hoodmolds 1/1 sash, clerestory diamond hopper windows, corbelled brick cornice, brick pilasters stone capitals, garlands above corner bay. Photos 1-3 exterior W/S/corner, rest interior.

## Match decision / footprintProblem

Top candidate c5db4551 accepted on point-in-footprint, BUT footprintProblem: 1156.8 m2 outline (~44x28 m) merges opera house (45x100 ft = 418 m2) with city hall east and commercial block north. Opera modelled in SW portion anchored on west+south public facades (30.5 m deep E, 13.7 m wide N, cut SW corner); east/north remainder of outline is not opera house and is left unmodelled. Coordinator: record footprintProblem/merged in index.

## Stages

1. Massing: footprint-locked volumes, roof forms, towers/porches/bays as evidenced.
2. Openings/features: doors/windows/bays/dormers at nomination bay counts.
3. Materials/refinement: bands, coursing/clapboard lines, brackets, sign/date ticks, foundation. Candidate = stage 3, independently judged HELD (see JUDGE.md); stage 5 fix built, held pending re-judge.

## Palette / heights

Red brick, ashlar limestone basement, metal corner/west bays, dark hipped roof behind parapet. Eave 10.6 m, total 13.4 m (nomination dimensions where given, else photo proportion).

## Gaps

- Storefront plywood infill not modelled as such; lettering as ticks; east party wall blank (no evidence); interior theater not modelled.
- Independent judge run 2026-12-31; see quality scores above, not fabricated.

## Independent judge (2026-12-31, did not sculpt)

Scores: massing 3.0, openings 2.5, features 2.5, materials 3.5, footprint fit 2.5; mean 2.80. Verdict HELD. footprint_problem: too-big — Merged 1156.8m2 footprint includes city hall/commercial block; opera modelled only in SW portion, position/extent approximate. Full critique/fix instructions in `JUDGE.md`: Long brick block and raised basement are present, but identity features fail: cut SW corner semicircular bay is tiny/at edge, no conical cap+ball, no Opera House pediment/sign, no west 3-sided bay/storefront pilasters legible, east end blank. South windows are bowtie/X distortions, basement openings triangular. Roof is an overhanging flat slab rather than hipped roof behind low parapet with corbelled cornice. Fix: model cut corner+bay at full scale with cone/ball and pediment, regular segmental-arch sash, storefronts, parapet/cornice/pilasters; fenestrate east/rear.

## Stage 5 fix (2026-12-31, held pending re-judge)

Cut SW corner rebuilt at full scale: semicircular 2nd-floor bay projecting SW with regular sash, conical cap and ball, triangular Opera House pediment with sign band/letter ticks over the cut corner; west 3-sided bay enlarged with sash on all faces; all openings regular segmental-arch sash / storefronts with cast-iron pilasters (no bowtie/X, basement regular); hipped roof set behind low parapet with corbelled cornice brackets and pilasters; east and north elevations fenestrated. Largest judge discrepancy addressed first; regular windows throughout, no bowtie/X openings. Not yet re-judged: status remains **HELD** with the stage-3 independent scores above; candidate = stage 5 (`rounds/stage-5.gltf`, `render.png` re-rendered).

## Re-Judge update (2026-12-31, independent, did not sculpt/fix)

Verdict **HELD**, mean 2.90 (massing/roof 3.0, openings/bays 3.0, features 2.5, materials/color 3.5, footprint fit 2.5); footprint_problem: too-big; status: held; publishable: false. Prior mean 2.80 (+0.10). Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Largest discrepancy: Regular segmental sash, clerestory ticks, parapet/cornice and east fenestration improve the long brick block, but identity still fails in render: cut SW corner semicircular bay is a small pale drum at the far edge, conical cap/ball and Opera House pediment/sign are not legible, west 3-sided bay/storefront pilasters do not read, and the dark hipped roof remains an oversized flat slab. Merged 1156.8 m2 footprint (opera+city hall+commercial) keeps footprint fit below gate. Fixes: Re-render/rebuild from SW corner viewpoint with bay at photographed scale flush in cut corner, legible cone/ball and arched Opera House pediment sign, west bay + storefronts; set hip lower behind parapet. Resolve merged-footprint split in index. Regression/detail: Improved openings (+0.5, regular sash/basement); features unchanged at 2.5 because corner identity remains token. No window-irregularity regression; storefront glazing reads as blue blob. Evidence: nomination Text+Photos from iowa nps-cache, prior JUDGE.md, stage-5 render.png/candidate.gltf (candidate hash = rounds/stage-5.gltf). Full review in `JUDGE.md` (Re-Judge section). This supersedes the stage-3 judge scores and held-pending-re-judge note above. No sculpt edits made by re-judge.
