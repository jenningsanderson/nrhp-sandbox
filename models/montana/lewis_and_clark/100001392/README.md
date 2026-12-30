---
nrhp_ref: '100001392'
name: Montana Aeronautics Commission Operations Historic District
state: montana
county: Lewis and Clark
city: Helena
address: 2630 Airport Rd.
gers_id: 21366810-88e0-4bf4-91d7-600c119d70d4
status: held
publishable: false
held_reason: Rebuild judge held 2026-12-29; see sculpting/100001392/JUDGE.md
lon: -111.99315398333333
lat: 46.602483299999996
eave_height_m: 5.0
total_height_m: 6.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001392.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001392.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001392
quality:
  verdict: held
  held_reason: Rebuild judge held 2026-12-29; see sculpting/100001392/JUDGE.md
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
package: stages.html (zip/S3, not in git)
anchor:
  lon: -111.99315398333333
  lat: 46.602483299999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000018000000bbe765b991ff5bc007f247ac204d4740f716201b92ff5bc0b4f3eca8204d47402c13d96292ff5bc0f5b468a6204d47401ad6f95c92ff5bc0970e8c721f4d47408541994693ff5bc0c692286a1f4d4740d8840f8093ff5bc0854776001f4d47406728ee7893ff5bc056af6c301e4d4740fca5457d92ff5bc0bb6070cd1d4d474014e8137992ff5bc00f4b5ef81c4d4740aa6807b790ff5bc0b04225091d4d47407acd61ad90ff5bc0e675c4211b4d4740b616c15a90ff5bc0a5b448241b4d47408c97135990ff5bc004615dcb1a4d474040ec962e8eff5bc06397a8de1a4d47409f0bd92f8eff5bc0ce33f6251b4d4740c3126ae18dff5bc08d727a281b4d4740948ecde98dff5bc06249b9fb1c4d47408597e0d487ff5bc06eafbb2f1d4d47409df0b7e287ff5bc05b666c43204d47408f05e0fa8bff5bc0f0f73020204d4740ee2422fc8bff5bc01fd8f15f204d4740c354e9dd8eff5bc0ae64c746204d4740c7084db791ff5bc0a831c62c204d4740bbe765b991ff5bc007f247ac204d4740
  bbox:
  - -111.9933777
  - 46.6023802
  - -111.9926655
  - 46.6025596
  index_anchor_offset_m: 12.7
---

# 100001392 Montana Aeronautics Commission Operations Historic District — sculpting candidate (rebuild from scratch, tranche A)

2630 Airport Rd., Lewis and Clark County. Candidate only —
`models-by-gers/` and `index.yaml` untouched; judge/coordinator promotes.
Agent: daca2d77-0bf2-45e0-8194-379bd69eef83 (subagent session).

## Files
- `sculpt.py` — NEW bespoke script (not copied from `pipeline/manual/100001392.py`;
  old script read only as evidence docstring). Stage parameter:
  `python3 sculpt.py --stage 1|2|3 --out <path>` (1=massing/roof,
  2=+openings/features/materials, 3=+sculptor refinement; default stage 3
  to `candidate.gltf`).
- `iteration-1.png` / `iteration-2.png` / `iteration-3.png` — renders via
  `pipeline/render_gltf_png.py` (small isometric; wall texture not shaded).
- `candidate.gltf` — stage 3, 689 triangles, 107104 bytes.

## Evidence
Index `materials.evidence` + nomination text/photos fetched sequentially
2026-12-29 to `.cache-nrhp-text/100001392.pdf` / `.cache-nrhp-photos/100001392.pdf`
and viewed (contact sheets) where digitized. Photos PDF endpoint returned 1,965-byte PNG placeholder; photographs embedded in Text PDF pp.56-71 rendered/viewed instead.
- "consists of two contributing buildings and one noncontributing building"
- "one-story, irregularly-shaped Modernist style building with a flat roof with deep eaves over the banks of windows"
- "lower L-shaped wing to the front, which houses the offices; a taller L-shaped element to the rear"
- "slightly V-shaped, open, concrete screen wall"
- "pentagon-shaped flat-roof overhang"
- "Three round metal posts"
- "bank of eight one-over-one-light windows"
- "deep overhang with exposed rafters and a wood fascia"
- "hangar bay on the west end is high"
- "central portion on the south facade has sliding doors that fold into one another"
- "bricks are oversized, a deep red color, and have a combed or striated finish"
- "garage, located 70' south of the main building"
- "35' x 85' building"

## Materials
- Text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001392.pdf
- Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001392.pdf
- Asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001392
- Model materials: wall texture + roof/trim/accent colors in `sculpt.py`
  constants (writer's 4-material limit; no photo textures).

## Anchor / footprint
- GERS `21366810-88e0-4bf4-91d7-600c119d70d4`, confidence high, provisional False.
- Sculpt origin (anchor): lon -111.99315398333333, lat 46.602483299999996
  (county index.yaml anchor, footprint ring vertex-mean,
  verified=True, source cache:overture-montana.json).
- Footprint bbox metres E/N of anchor: x[-17.11, 37.36],
  y[-11.4, 8.43]; ring embedded in `sculpt.py`.
- Footprint mismatch: MAJOR district incompleteness: nomination is a district of two contributing buildings (operations building + 1965 garage 70 ft south) and one noncontributing storage building; the GERS footprint is the operations building only (54.5x19.8 m irregular). Model is that building rooted in the footprint; garage and storage omitted rather than fabricated at guessed offsets, so the district is incomplete in this single-model join. Screen wall/pentagon canopy project west of footprint as photographed.

## What improved each round
- Iteration 1 (massing/roof): Three flat-roof components at 3.5/4.7/6.5 m rooted in irregular footprint, V screen wall + pentagon canopy west.
- Iteration 2 (openings/features/materials): Bank of eight office windows, west entry+sidelight, conference entry, south folding hangar doors, north corrugated doors, east steel window.
- Iteration 3 (sculptor refinement): Three canopy posts, plain brass emblem disc, deep-eave fascia bands, roof units.
  (Foundation-slab and dormer-placement defects seen in first stage-3
  contact sheet were fixed and all stages re-rendered.)

## Gaps / inference (from index, carried forward)
- Photos PDF endpoint returned a 150x90 PNG placeholder (not a PDF, 1965 bytes); photographs pp.56-71 embedded in the Text PDF were rendered and viewed instead. Labelled, not text-only.
- Garage (contributing) and storage (noncontributing) omitted: separate buildings outside GERS footprint (see footprintMismatch).
- Heights photo-proportioned: office eave 3.5 m, conference parapet 3.9 m, lower hangar 4.7 m, taller hangar 6.5 m; Overture area-default 5.0 m replaced.
- Massing is rectilinear blocks unioned to approximate the irregular footprint; angled west entry endwall simplified, screen wall/canopy outside footprint.
- Hangar door panel counts/steel-window lights simplified; brass emblem is a plain disc, no lettering/logo fabricated.
- Roof units/vents approximate from photos.
- Heights/colors/opening counts not in evidence are labeled inference in sculpt.py HEIGHT_NOTE/docstring; unseen elevations inferred regular where noted.

## Round 5 improvement (sculptor, not judge — 2026-12-29)

Added the contributing 1965 garage documented 70 ft south of the operations building at its documented 35x85 ft size (east-west alignment labelled inference; text gives offset+dims, no surveyed tie), with flat roof, fascia and segmented garage doors N+S; deep-eave overhang slabs + exposed rafter tails on the operations building. Noncontributing storage building still omitted (no dims/offset in evidence) rather than fabricated, so district completeness is improved but not claimed complete. `candidate.gltf` is now stage 5; `iteration-5.png` rendered. Models-by-gers/index.yaml untouched.

## Round 6 improvement (sculptor, not judge — 2026-12-29)

Rejudge note (canopy/V-screen/bank-of-8 barely legible, storage omitted)
addressed. Cached nomination text does document the storage building
(40x40 ft, ~25 ft east of garage, metal-clad gable roof, facade north, two
bay doors offset east) — now modelled at that size/offset (east-west
alignment labelled inference, as garage in round 5), so all three district
buildings are present. Garage corrected to documented side-gable roof with
five south-slope bubble skylights and four north overhead doors (round-5
south doors covered; facade is north). Bank of eight enlarged/framed with
brick sills; V screen wall taller with battens; pentagon canopy enlarged
with thicker rim and posts; emblem/entry enlarged; hangar doors segmented
with tracks. `candidate.gltf` is now stage 6; `iteration-6.png` rendered.
Models-by-gers/index.yaml untouched.

## Round 7 improvement (sculptor, not judge — 2026-12-29)

Judge round-6 largest discrepancy (flat roofs read as faceted pitched
slabs, pentagon canopy/V-screen small, bank-of-eight small, north
operations wall blank red slab) addressed: panelized flat roof decks
(strips) with trim parapet fascia over every operations block, so roofs
read flat; north operations wall fenestrated with three segmented
hangar doors, office windows, upper hangar windows and brick pilasters;
bank of eight enlarged with continuous sill/header, deep eave overhang
slab and rafter tails; V screen wall rebuilt in concrete trim (per
evidence) with accent battens, taller; pentagon canopy rebuilt as a
flat deck with trim rim on three thicker posts (no centroid-facet cap);
emblem/entry enlarged; garage and storage roofs panelized, north doors
framed, garage/storage side windows added. Complex/rematch attempt:
the single GERS footprint is the operations building only; garage
(70 ft south, 35x85 ft) and storage (40x40 ft, ~25 ft east of garage)
are modelled at documented size/offset with east-west alignment still
labelled inference, and the local anchor registry has no other
candidate near the district — alignment remains unverified, not
falsified. `candidate.gltf` is now stage 7 (3,802 tris, 557,297 bytes);
`iteration-7.png` rendered. Models-by-gers/index.yaml/JUDGE.md
untouched; not self-judged.

## Round 8 (fix loop, stage 8 — sculptor, not judge)

Judge round-7 largest discrepancy (flat roofs read as faceted pitched grey slabs, garage/storage especially; pentagon canopy/V-screen/bank-of-eight small/fragmentary; long north operations wall largely blank red) addressed: operations flat decks re-clad as a pale panel grid with accent joints and parapet caps; north wall fenestrated with solid glass panels, segmented hangar doors, brick pilasters and a string course; bank of eight rebuilt as solid dark glass panels with trim mullions under a bolder deep eave; V screen wall and pentagon canopy enlarged solid (concrete screen, flat pale canopy deck, thicker posts); garage gable panelled with ridge/eave trim, bolder skylights and segmented north doors; storage walls in metal-clad trim panels with panelled gable and ridge. Garage/storage offsets remain documented size/offset with east-west alignment labelled inference. `iteration-8.png` two-panel standard+opposite/principal. `candidate.gltf` = stage 8 (5,792 tris, 843,839 bytes). No self-judge; JUDGE.md, index.yaml and models-by-gers untouched.

## Judge reviews

# Judge — 100001392 Montana Aeronautics Commission Operations Historic District

- Sculptor agent: `daca2d77-0bf2-45e0-8194-379bd69eef83` (did not judge)
- Judge agent: `e434ac8d-275a-42c6-b403-dc3c6b850020 (independent blind judge; did not sculpt)`
- Method: independent blind critical judge. Initial scores from index evidence/materials + `iteration-3.png` + candidate bounds/footprint, recorded BEFORE reading sculptor README/improvement claims (README not read). Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5.
- Evidence/bounds: District of 2 contributing + 1 noncontributing buildings; model is operations building only: 1-story Modernist deep-red brick, flat roof deep eaves, V screen wall, pentagon canopy on 3 posts, bank of 8 windows, hangar wings/doors. Footprint 54.5x19.8 m; candidate 58.7x20.4x7.5 m (canopy/screen west).
- Materials: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001392.pdf ; https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001392.pdf
- Scores (massing / openings / features / materials / footprintFit, /5):
  - Initial (iteration-3): 3.0 / 3.0 / 2.5 / 2.0 / 3.0 (mean 2.70)
  - Final (iteration-4-judge): 3.0 / 3.5 / 3.0 / 4.0 / 3.0 (mean 3.30)
- Largest discrepancy: Deep-red brick rendered beige (wall material had texture but no baseColorFactor, preview default beige); hangar doors in trim were invisible; screen wall/canopy barely read at west edge.
- Fix applied: Stage 4: wall baseColorFactor (deep red) + light brick pattern; accent hangar-door panels south, accent eave fascia bands, accent V screen-wall panels, trim pentagon canopy rim. Implemented as `judge_stage4(s)` in `sculpt.py` (stage 4; stages 1-3 unchanged), rebuilt `candidate.gltf` with `--stage 4`, rendered `iteration-4-judge.png`. `models-by-gers/` and county `index.yaml` not overwritten.
- Common material note: iteration-3 wall material carried a coloured pattern texture but no `baseColorFactor`, so the preview renderer defaulted every wall to beige. Stage 4 sets `baseColorFactor` to the wall colour with a light pattern texture, so colour reads in preview and multiplies correctly in texture viewers.
- Verdict: **held — mean 3.30 < 3.5 and district incomplete: contributing garage (70 ft south) and storage building omitted, operations building only**

## REJUDGE — round 5 (independent re-judge, 2026-12-29)

- Re-judge agent: `21ecf336-9912-4ed8-8361-ca76e05d41be` (did not sculpt/fix this building)
- Viewed: `iteration-5.png` + prior JUDGE evidence/verdict + README round-5 fix/evidence + candidate bounds/materials.
- Scores (massing / openings / features / materials / footprintFit, /5): 3.5 / 3.0 / 3.0 / 4.0 / 3.0 (mean 3.30)
- Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5.
- Note: Garage now present 70ft south and deep-red flat-roof ops massing reads, but canopy/V-screen/bank-of-8 barely legible, garage alignment inferred, noncontributing storage still omitted — district incomplete.
- Verdict: **HELD**

## Round 6 independent blind re-judge (2026-12-29)

- Judge: independent subagent, blind to prior JUDGE.md entries for this ID (not read); scored from iteration-6.png, an opposite-azimuth judge render of candidate.gltf, README evidence/gaps, and candidate bounds/materials. No sculpt.py, candidate, or index.yaml edit by judge.
- Scores: massingRoof 3.5, openingsBays 3.0, features 3.5, materials 3.5, footprintFit 3.0, mean 3.3
- Pass bar: footprintFit>=3, no category<3, mean>=3.5
- Verdict: HELD
- Largest discrepancy: All three district buildings present and garage/storage doors visible from opposite azimuth, but flat roofs read as faceted pitched slabs, pentagon canopy/V-screen remain small at the west end, bank-of-eight is small, north operations wall is a blank red slab.
- Impossible / missing evidence: Garage/storage sit outside the single GERS footprint at documented size/offset with east-west alignment labelled inference (candidate bounds 67.48x52.56 m vs operations footprint 54.5x19.8 m); emblem is a plain disc. Not impossible, but alignment is unverified and mean is below bar.

## Round 7 independent re-judge (2026-12-29)

- Judge: independent subagent `8468f556-ea87-4829-90b1-c6f34afc6f78` (did not sculpt/fix this building); scored from `iteration-7.png`, opposite-azimuth judge render of `candidate.gltf` where single-panel, README evidence/gaps/round-7 fix, and prior JUDGE verdict. No sculpt.py/candidate/index.yaml edit by judge.
- Scores: massingRoof 3.0, openingsBays 3.0, features 3.0, materials 3.5, footprintFit 3.0, mean 3.10
- Pass bar: footprintFit>=3, no category<3, mean>=3.5
- Verdict: **HELD**
- Largest discrepancy: Flat roofs still read as faceted pitched grey slabs (garage/storage especially), pentagon canopy/V-screen/bank-of-eight remain small/fragmentary, long north operations wall still largely blank red in opposite view.
- Impossible / missing evidence: Garage/storage outside single GERS footprint at documented offset, east-west alignment unverified inference; emblem plain disc. Not impossible; mean below bar.

## Round 8 independent re-judge (2026-12-29)

- Judge: independent subagent `73e9697a-95cd-4ee3-b4fa-89853c7bb023` (did not sculpt/fix this building); scored from `iteration-8.png` (two-panel standard + opposite/principal), README evidence/gaps/round-8 fix, and prior JUDGE verdicts. Append only; no sculpt.py/candidate/index.yaml/models-by-gers edit by judge.
- Candidate sha256: `61608ea549cc26858ecf9a33b6468b765b1b1aedc000861407766afdc5bda1ac`
- Scores: massingRoof 3.0, openingsBays 3.0, features 3.0, materials 3.5, footprintFit 2.5, mean 3.00
- Pass bar: footprintFit>=3, no category<3, mean>=3.5
- Verdict: **HELD**
- Largest discrepancy: District now shows operations building + garage + storage, but flat roofs still read as faceted pitched grey slabs (garage/storage especially), pentagon canopy/V-screen/bank-of-eight remain small/fragmentary at the entry end, and long operations walls are still largely blank red with sparse fragmentary openings.
- Impossible / missing evidence: Garage/storage sit outside the single GERS footprint at documented offset with east-west alignment unverified inference; emblem plain disc. FootprintFit below bar regardless of mean.
