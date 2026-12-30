---
nrhp_ref: '93001448'
name: House of the Good Shepherd Historic District
state: montana
county: Lewis and Clark
city: Helena
address: Area surrounding jct. of 9th Ave. and N. Hoback St.
gers_id: 2272e46d-b8dc-4efd-9ae8-ed2338888052
status: held
publishable: false
held_reason: Rebuild judge held 2026-12-29; see sculpting/93001448/JUDGE.md
lon: -112.026067
lat: 46.587517
eave_height_m: 4.82
total_height_m: 7.51
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001448.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001448.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001448
quality:
  verdict: held
  held_reason: Rebuild judge held 2026-12-29; see sculpting/93001448/JUDGE.md
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
package: stages.html (zip/S3, not in git)
anchor:
  lon: -112.026056
  lat: 46.587530599999994
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 010300000001000000050000006d533c2eaa015cc0614f3bfc354b474031ed9bfbab015cc0614f3bfc354b474031ed9bfbab015cc0b1886187314b47406d533c2eaa015cc0b1886187314b47406d533c2eaa015cc0614f3bfc354b4740
  bbox:
  - -112.026122
  - 46.587449
  - -112.026012
  - 46.587585
  index_anchor_offset_m: 1.72
---

# 93001448 House of the Good Shepherd Historic District — sculpting candidate (rebuild from scratch, tranche A)

Area surrounding jct. of 9th Ave. and N. Hoback St., Lewis and Clark County. Candidate only —
`models-by-gers/` and `index.yaml` untouched; judge/coordinator promotes.
Agent: daca2d77-0bf2-45e0-8194-379bd69eef83 (subagent session).

## Files
- `sculpt.py` — NEW bespoke script (not copied from `pipeline/manual/93001448.py`;
  old script read only as evidence docstring). Stage parameter:
  `python3 sculpt.py --stage 1|2|3 --out <path>` (1=massing/roof,
  2=+openings/features/materials, 3=+sculptor refinement; default stage 3
  to `candidate.gltf`).
- `iteration-1.png` / `iteration-2.png` / `iteration-3.png` — renders via
  `pipeline/render_gltf_png.py` (small isometric; wall texture not shaded).
- `candidate.gltf` — stage 3, 1098 triangles, 166118 bytes.

## Evidence
Index `materials.evidence` + nomination text/photos fetched sequentially
2026-12-29 to `.cache-nrhp-text/93001448.pdf` / `.cache-nrhp-photos/93001448.pdf`
and viewed (contact sheets) where digitized. Text and Photos PDFs digitized; photo pages viewed.
- "convent... 1 1/2-story brick residence with Second Empire influences, rectangular massing with projecting bays, open porches wrap the corners on the main facade"
- "first story composed of brick, brick-relieving arches, rosettes above window heads, plain stone sills, field stone foundation"
- "second story windows interrupt a mansard roof line, now capped with a hipped roof with adorned projecting eaves"
- "east elevation dominated by a one-story square bay, pair of double-hung windows on the east with a single window in each side; side porch at southeast corner balances main entry porch on northeast"
- "porch features free-standing and engaged turned columns with squared posts; front entry door paneled with glazing bordered with small paned multi-colored glass"
- "west rear porch expanded, flat single-story brick addition, clapboard porch, windows double-hung 1-over-1 main, 2-over-2 and 6-over-1 upper"

## Materials
- Text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001448.pdf
- Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001448.pdf
- Asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001448
- Model materials: wall texture + roof/trim/accent colors in `sculpt.py`
  constants (writer's 4-material limit; no photo textures).

## Anchor / footprint
- GERS `2272e46d-b8dc-4efd-9ae8-ed2338888052`, confidence high, provisional False.
- Sculpt origin (anchor): lon -112.026056, lat 46.587530599999994
  (county index.yaml anchor, footprint ring vertex-mean,
  verified=False, source cache:overture-montana.json).
- Footprint bbox metres E/N of anchor: x[-5.05, 3.37],
  y[-9.02, 6.01]; ring embedded in `sculpt.py`.
- Footprint mismatch: none recorded in index.

## What improved each round
- Iteration 1 (massing/roof): Brick convent block, two-stage mansard + hipped cap, east square bay, NE/SE corner porches, west rear addition.
- Iteration 2 (openings/features/materials): Arched relieving-arch windows, bay pair+side singles, mansard-slope windows, paneled entry.
- Iteration 3 (sculptor refinement): Rosette discs above heads, cornice band, porch steps/balustrades, chimney.
  (Foundation-slab and dormer-placement defects seen in first stage-3
  contact sheet were fixed and all stages re-rendered.)

## Gaps / inference (from index, carried forward)
- District has 4 primary buildings; matched footprint is the Convent only. Chapel (adjoined NW), dormitory, church are separate footprints not modeled here - coordinator may need additional GERS matches for district completeness.
- Convent identification inferred: east long facade Photos p.3 (caption p.4) central square bay + corner wrap porches + mansard/hipped cap matches Section 7 convent; church/chapel long axes E-W, dormitory irregular.
- Mansard windows modeled flush on slope base; exact dormer cheek geometry not in photos. West rear addition/porch extent approximate (no west photo zoomed).
- Heights above Overture eave by photo ratio.
- Heights/colors/opening counts not in evidence are labeled inference in sculpt.py HEIGHT_NOTE/docstring; unseen elevations inferred regular where noted.

## Round 5 improvement (sculptor, not judge — 2026-12-29)

Dormers now interrupt the east mansard slope at the mansard-window positions, rosettes/relieving arches enlarged in accent, field-stone foundation band on E/N/S, porch columns/entablatures and east-bay cap frame strengthened so mansard vs hipped cap separate. District incompleteness (convent only) and unverified anchor cannot be fixed inside this footprint and remain held. `candidate.gltf` is now stage 5; `iteration-5.png` rendered.

## Round 6 improvement (sculptor, not judge — 2026-12-29)

Rejudge note (mansard+hip merge tall; convent-only district, unverified
anchor) addressed on the sculpt side: wide projecting eave shelf at mansard
base and deep protruding cornice shelf with dentil row between mansard and
hipped cap, separating wall / mansard / cap into three horizontal zones so
the 1.5-story read holds; larger mansard dormers (E/S/N) with caps;
relieving arches/rosettes enlarged; field-stone foundation all sides with
joints; east bay cap/hip, porch columns/entablatures/balustrades
strengthened; west addition junction band. Chapel/dormitory/church still
not modelled (no dims/offsets in evidence — not fabricated) and anchor
still unverified; both remain coordinator/rematch items, not impossibility
claims. `candidate.gltf` is now stage 6; `iteration-6.png` rendered.
Models-by-gers/index.yaml untouched.

## Round 7 improvement (sculptor, not judge — 2026-12-29)

Judge round-6 largest discrepancy (mansard+hipped cap merge tall,
dormer caps float as slabs, west addition blank, foundation navy)
addressed: hipped cap rebuilt smaller/more inset over a projecting
trim cornice shelf, with a second projecting eave shelf at the mansard
base, so wall / mansard / cap read as three zones (1.5-story); dormers
seated with brick cheeks and roof gable caps covering the floating
trim slabs, dark glass fronts (E/S/N); west rear addition fenestrated
with door, flat-roof parapet and junction band; field-stone foundation
rebuilt in stone grey (stage-7 accent; glass overlays use roof
material) with trim joints; east arches/rosettes, bay and N/S windows
re-glazed dark; porch columns/entablatures/balustrades and east bay hip
cap strengthened. District/rematch attempt: matched footprint is the
convent only (8.42x15.03 m rectangle, anchor still unverified);
chapel/dormitory/church have no candidate anchors in the local
registry (nearest anchor 66 m NE is another NRHP record, not evidence
for this district), so they remain unmodelled rather than fabricated —
district completeness still needs separate matches. `candidate.gltf`
is now stage 7 (4,836 tris, 706,113 bytes); `iteration-7.png`
rendered. Models-by-gers/index.yaml/JUDGE.md untouched; not
self-judged.

## Round 8 fix round (2026-12-29, sculptor not judge) — candidate for re-judge
Round-7 judge: hipped cap overscaled flat dark slab, dormers chunky,
east fenestration sparse/X-glazed, 1.5-story read weak. Stage 8:
cap rebuilt smaller and steeper, inset over a trim eave shelf with
ridge cap (wall / mansard / cap zones separated); dormers slimmed
with narrow glass, trim frames and sash bars; east fenestration
regularised as rectangular glass with sash bars over the X-glazed
arch fans, brick pilasters between bays. Footprint decomposition
explicit in extras and plinths: convent rectangle (anchor still
unverified) vs east bay/porches proud and west rear addition;
convent only of 4 primary district buildings — chapel/dormitory/
church remain unmodelled rather than fabricated.
`candidate.gltf`=stage8, `iteration-8.png` two-panel
standard+opposite. Held pending independent judge; JUDGE.md,
index.yaml, models-by-gers untouched.

## Judge reviews

# Judge — 93001448 House of the Good Shepherd Historic District

- Sculptor agent: `daca2d77-0bf2-45e0-8194-379bd69eef83` (did not judge)
- Judge agent: `e434ac8d-275a-42c6-b403-dc3c6b850020 (independent blind judge; did not sculpt)`
- Method: independent blind critical judge. Initial scores from index evidence/materials + `iteration-3.png` + candidate bounds/footprint, recorded BEFORE reading sculptor README/improvement claims (README not read). Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5.
- Evidence/bounds: District; model is convent only: 1.5-story brick Second Empire, mansard second story with windows interrupting it, hipped cap, east square bay, wrap porches NE/SE, relieving arches/rosettes, field-stone foundation, west rear addition. Footprint 8.4x15.0 m; candidate 13.6x15.2x8.2 m (bay/porches east, addition west); anchor verified=False in sculpt.py.
- Materials: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001448.pdf ; https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001448.pdf
- Scores (massing / openings / features / materials / footprintFit, /5):
  - Initial (iteration-3): 3.0 / 3.0 / 3.0 / 2.0 / 3.0 (mean 2.80)
  - Final (iteration-4-judge): 3.0 / 3.0 / 3.5 / 4.0 / 3.0 (mean 3.30)
- Largest discrepancy: Brick rendered beige; mansard + hipped cap merged into one steep roof slab, house reads taller than 1.5 stories; rosettes/keystones invisible.
- Fix applied: Stage 4: wall baseColorFactor (brick) + light pattern; trim cornice frame separating mansard from hipped cap, west eave band, east relieving-arch keystones. Implemented as `judge_stage4(s)` in `sculpt.py` (stage 4; stages 1-3 unchanged), rebuilt `candidate.gltf` with `--stage 4`, rendered `iteration-4-judge.png`. `models-by-gers/` and county `index.yaml` not overwritten.
- Common material note: iteration-3 wall material carried a coloured pattern texture but no `baseColorFactor`, so the preview renderer defaulted every wall to beige. Stage 4 sets `baseColorFactor` to the wall colour with a light pattern texture, so colour reads in preview and multiplies correctly in texture viewers.
- Verdict: **held — mean 3.30 < 3.5; district incomplete (convent only) and anchor unverified**

## REJUDGE — round 5 (independent re-judge, 2026-12-29)

- Re-judge agent: `21ecf336-9912-4ed8-8361-ca76e05d41be` (did not sculpt/fix this building)
- Viewed: `iteration-5.png` + prior JUDGE evidence/verdict + README round-5 fix/evidence + candidate bounds/materials.
- Scores (massing / openings / features / materials / footprintFit, /5): 3.0 / 3.5 / 3.5 / 4.0 / 3.0 (mean 3.40)
- Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5.
- Note: Mansard dormers/rosettes/foundation/porches improved, but mansard+hip still merge tall; convent-only district and unverified anchor remain.
- Verdict: **HELD**

## Round 6 independent blind re-judge (2026-12-29)

- Judge: independent subagent, blind to prior JUDGE.md entries for this ID (not read); scored from iteration-6.png, an opposite-azimuth judge render of candidate.gltf, README evidence/gaps, and candidate bounds/materials. No sculpt.py, candidate, or index.yaml edit by judge.
- Scores: massingRoof 3.0, openingsBays 3.0, features 3.5, materials 3.5, footprintFit 2.5, mean 3.1
- Pass bar: footprintFit>=3, no category<3, mean>=3.5
- Verdict: HELD
- Largest discrepancy: Mansard+hipped cap still merge into a tall roof mass (1.5-story read weak), dormer caps float as slabs from opposite azimuth, west addition blank, foundation renders navy rather than field stone; porches/bay/arches are the strongest part.
- Impossible / missing evidence: Convent only: chapel/dormitory/church (3 of 4 primary district buildings) not modelled, anchor unverified, candidate width 13.62 m exceeds 8.42 m footprint width (porches/bay proud). District completeness needs separate matches, not fabrication.

## Round 7 independent re-judge (2026-12-29)

- Judge: independent subagent `8468f556-ea87-4829-90b1-c6f34afc6f78` (did not sculpt/fix this building); scored from `iteration-7.png`, opposite-azimuth judge render of `candidate.gltf` where single-panel, README evidence/gaps/round-7 fix, and prior JUDGE verdict. No sculpt.py/candidate/index.yaml edit by judge.
- Scores: massingRoof 3.0, openingsBays 3.0, features 3.5, materials 3.5, footprintFit 2.5, mean 3.10
- Pass bar: footprintFit>=3, no category<3, mean>=3.5
- Verdict: **HELD**
- Largest discrepancy: Wall/mansard/cap zones and seated dormers/foundation improved, porches/bay strong, but hipped cap is an overscaled flat dark slab, dormers chunky, east fenestration sparse/X-glazed, 1.5-story read still weak.
- Impossible / missing evidence: Convent only of 4 primary district buildings; anchor unverified, candidate width exceeds footprint (porches/bay proud). District completeness needs separate matches, not fabrication.

## Round 8 independent re-judge (2026-12-29)

- Judge: independent subagent `73e9697a-95cd-4ee3-b4fa-89853c7bb023` (did not sculpt/fix this building); scored from `iteration-8.png` (two-panel standard + opposite/principal), README evidence/gaps/round-8 fix, and prior JUDGE verdicts. Append only; no sculpt.py/candidate/index.yaml/models-by-gers edit by judge.
- Candidate sha256: `36092c260f6f064a835cd216e462351c45d67443c2be86a233226a90add77684`
- Scores: massingRoof 3.0, openingsBays 3.0, features 3.5, materials 3.5, footprintFit 2.5, mean 3.10
- Pass bar: footprintFit>=3, no category<3, mean>=3.5
- Verdict: **HELD**
- Largest discrepancy: Brick first storey, mansard with dormers, corner porches and east bay are present, but hipped cap is still an overscaled flat dark slab, dormers are chunky red blocks, east fenestration is sparse/X-glazed, and the 1.5-storey Second Empire read is weak.
- Impossible / missing evidence: Convent only of 4 primary district buildings; anchor unverified, porches/bay proud of footprint. District completeness needs separate matches, not fabrication. FootprintFit below bar.
