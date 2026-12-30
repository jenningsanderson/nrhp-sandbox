---
nrhp_ref: '91000435'
name: Wyoming Mercantile
state: wyoming
county: Crook
city: Aladdin
address: WY 24
gers_id: 54aba1f1-e3c2-4d2e-b4f3-4345d169cf2d
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; provisional/reassigned footprint 105.9m east; depth exceeds
  documented
lon: -104.18260156
lat: 44.64013968
eave_height_m: 7.4
total_height_m: 9.65
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000435.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000435.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000435
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues; provisional/reassigned footprint 105.9m east; depth exceeds
    documented
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -104.18260156
  lat: 44.64013968
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 1
  footprint_wkb_hex: 01030000000100000005000000eef4392dae0b5ac072005878f2514640226fb9fab10b5ac09cad179ef251464046008118b20b5ac08db62a89ec5146404826964aae0b5ac0f8c84164ec514640eef4392dae0b5ac072005878f2514640
  bbox:
  - -104.1827451
  - 44.6400266
  - -104.1825059
  - 44.6402166
publishable: false
---

# 91000435 - Wyoming Mercantile

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round; no stage-4 file, judge gate scored stage 3). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **PENDING-REJUDGE** (stage-4 judge HELD, mean 2.80). Nomination
Text+Photos PDFs digitized and read/viewed (cache-first, NPS pdfhost);
Mapillary not needed.

## Evidence (nomination Section 7 read; photos viewed)

- Section 7: Aladdin General Store, largest building in town, north side of WY 24 facing south; tall two-story gable-roofed central portion, flanking one-story shed-roofed wings E+W, shed-roofed addition north; main roof brown wood shingles, shed roofs grey rolled asphalt, boxed eaves; wood frame red clapboard, addition board-and-batten; approx 42 ft N-S x 57 ft E-W (12.8 x 17.4 m); classic false-front south facade, wooden porch over 6 of 7 bays, low shed porch roof between stories on seven white chamfered 6x6 posts; facade W->E large 9-light fixed, main entry (paired red paneled doors + 2-light transom), large 9-light, paired 2/2 sash, single 2/2 sash, post-office door; liquor-store door west end off porch; north exterior stair to second floor; antlers + ALADDIN, WYO. / 1890 sign boards high on gable; 10 ft ceilings both floors.
- Photos 1+3 viewed: Photo 1 south false front, three upper windows (paired centre), porch with posts/signs, wings either side; Photo 3 side elevation, central upper windows, shed roof over wing/addition, false-front return at right.

## Match decision

Top candidate `61ee86fc` (63.2 m2, 8.3 x 7.6 m at the NRHP point) **rejected**: far too small for the documented 57 x 42 ft store. Reassigned to `54aba1f1`, Overture name exactly 'Wyoming Mercantile', 105.9 m east of NRHP point (locator point apparently misplaced west). **Footprint-fit evidence for coordinator (footprintProblem): footprint 18.4 m E-W x 20.5 m N-S, 379.8 m2 vs documented 17.4 x 12.8 m / ~223 m2 - width converges, depth is ~7.7 m oversize northward (likely includes rear yard/addition extent). Documented building modelled aligned to the footprint south (front) edge; north strip of footprint left unmodelled.** Anchor unverified.

## Stages

1. Massing: documented 17.4 x 12.8 m - two-story false-front central block, shed wings E/W, north shed addition, porch roof on seven posts + deck.
2. Openings/features: documented facade sequence W->E, upper windows, sign boards + antlers (approx.), central side upper windows, wing/north openings.
3. Materials/refinement: white corner boards, boxed-eave band, skirt, porch hanging signs; red clapboard texture, brown shingle roof. Candidate = stage 3, PENDING-JUDGE.

## Palette / heights

Red clapboard, white trim/posts, brown wood-shingle main roof (grey rolled-asphalt shed roofs approximated in roof colour). Central eave 7.4 m, false-front peak 9.6 m; wings 3.9 m, porch roof 3.75-4.25 m.

## Gaps

- Reassignment + footprint depth oversize as above; north addition extent/porch bay alignment estimated from text+photos.
- Sign lettering not modelled as text; antlers approximated as small blocks; north stair not modelled.

## Stage 5 fix round (2026-12-30, pending re-judge)

Largest discrepancy (footprint fit) addressed as far as the evidence allows:
the documented 17.4 x 12.8 m building was shifted north so the porch front
sits on the footprint south edge instead of projecting south of the GERS
outline; the documented dimensions were NOT stretched to fill the oversize
20.5 m-deep footprint, so a ~6 m north strip remains empty and the
footprintProblem / provisional reassigned identity stay flagged for the
coordinator (identity cannot be verified from the nomination cache alone).
False front rebuilt as a full-height parapet plane with shoulder returns,
boxed coping and gable peak (9.65 m) proud of the main roof, so it reads as a
gable, not a hip; ALADDIN, WYO. / 1890 sign boards with lettering-proportioned
glyph blocks, recognisable elk-antler mount above the signs plus smaller
flanking mounts. Porch is now one shed-roof plane over six of seven bays on
seven white square chamfered posts with an unpainted deck; facade sequence
W->E per Section 7 with white-trimmed openings, 9-light fixed windows with
3x3 glazing bars, red panelled doors with glazed upper panes and 2-light
transom, paired windows split into two sash. Wing shed roofs now slope down
away from the central block in grey rolled asphalt (accent tone), main and
porch roofs brown shingle; north addition separated with board-and-batten
battens and corner boards. Invented north/side openings removed; north
exterior stair added (flight along the addition north wall, landing, roof
walkway to a red door in the central north wall; position estimated, no
nomination photo of the north side). Hanging PACKAGE signs given lettering
bands. Re-rendered from the Photo 1 south-front viewpoint. Regression/detail
check: openings regular, no invented side windows; X-fan outlines are the
painter renderer's triangulation. Skipped: literal sign lettering (glyph
blocks at lettering proportions instead); grey asphalt and glass share the
four-material palette (glass uses the dark roof tone inside white trim).

## Judge reviews

# Judge review — 91000435 Wyoming Mercantile (Crook County, WY)

Independent judge (not the sculptor), 2026-12-30. Evidence: nomination
Section 7 continuation text and Photos 1 and 3 from the NPS cache
(`91000435-Text.pdf` / `91000435-Photos.pdf`), `render.png`,
`sculpt.py`/`README.md` read for orientation only.
Pass bar (SKILL.md): mean ≥ 3.5, no category < 3, footprint fit ≥ 3.

## Scores (0–5)

| Category | Score |
|---|---|
| Massing / roof | 3.0 |
| Openings / bays | 3.0 |
| Features | 2.5 |
| Materials / color | 3.5 |
| Footprint fit | 2.0 |
| **Mean** | **2.80** |

**Verdict: HELD** (mean < 3.5; features < 3; footprint fit < 3).

## Identity check

**Provisional / reassigned identity — flagged separately.** The top
candidate at the NRHP point (63.2 m²) was rejected as far too small
for the documented 57 × 42 ft store and the model was reassigned to
the Overture footprint named exactly "Wyoming Mercantile" 105.9 m
east of the NRHP point, on the inference that the locator point is
misplaced. Name and width converge, but this is an assumptive
reassignment, not a confirmed match, and the anchor is unverified.

## Largest discrepancy

Footprint fit: the reassigned footprint is 18.4 × 20.5 m against the
documented 17.4 × 12.8 m building — depth oversize by ~7.7 m — so the
modelled store is aligned to the footprint's south edge with the
north strip of its own GERS outline left empty and the porch projecting
south of it. On the map the model will not fill its footprint. In the
render the central block's gable roof also reads as a hip/pyramid
behind a weak false front, the east wing + north addition merge into
one oversized shed-roofed mass, and the classic false-front facade
with elk antlers and ALADDIN, WYO. / 1890 sign boards (Photo 1) is
reduced to blank white blocks.

## Regression / detail check

Stage 3 only (no prior judge round). Detail defects: porch roof is
segmented/sagging with posts that do not align cleanly to the seven
documented white chamfered 6×6 posts over six of seven bays; facade
openings (9-light fixed, paired red doors + transom, paired and
single 2/2 sash, post-office and liquor-store doors) are black slabs
with X triangulation and none of the defining white trim/frames;
paired centre upper window is a single slab; hanging PACKAGE signs
are blank blocks; antlers are two dark boxes; shed roofs are brown
like the main roof instead of grey rolled asphalt, and the north
addition is not board-and-batten; north exterior stair to the second
floor — the only upstairs entrance — is missing, replaced by an
invented north door/windows; side windows invented without evidence.

## Specific fixes (next round, in order)

1. Resolve identity/footprint: verify the reassignment and the
   20.5 m depth (rear addition extent vs yard) before further
   sculpting; record footprintProblem if the outline stays oversize.
2. False front: full-height south facade with shoulder returns,
   gable peak and boxed eaves reading as a gable (not hip) from the
   front and side (Photo 3); sign boards with lettering proportions
   and a recognisable antler mount.
3. Porch: single low shed roof between storeys over six of seven
   bays, seven white chamfered posts, unpainted deck; facade
   sequence W→E exactly as Section 7 with white-trimmed openings,
   red panelled doors and transom.
4. Wings/addition: separate E/W shed wings from the north
   board-and-batten addition, grey rolled-asphalt shed roofs, brown
   wood-shingle main roof, red clapboard with white corner boards.
5. North exterior stair; remove invented north/side openings or
   evidence them; fix opening geometry/X artifacts.
6. Re-render from the Photo 1 south-front viewpoint.

## Re-judge (stage 5)

Independent re-judge (not sculptor/fixer), 2026-12-30. Evidence: Section 7, Photos 1 and 3, stage-5 `render.png` (Photo 1 viewpoint); painter triangulation/X-fans disregarded as render artifacts, not geometry. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

| Category | Score |
|---|---:|
| Massing / roof | 3.5 |
| Openings / bays | 3.5 |
| Features | 3.5 |
| Materials / color | 3.5 |
| Footprint fit | 2.5 |
| **Mean** | **3.30** |

Verdict: HELD

## Largest remaining discrepancy

The building itself now reads well — full-height false front with gable peak and shoulder returns, one porch shed roof on seven white posts over six bays, correct W-to-E facade sequence with white trim and red panelled doors, grey shed roofs separated from the brown main roof, and sign/antler mounts present if small and glyph-blocked rather than lettered. What still fails is footprint fit: the documented 17.4 x 12.8 m store, even shifted so the porch sits on the south edge, leaves roughly a 6 m north strip of the 18.4 x 20.5 m GERS outline empty, so on the map the model still does not fill its footprint. Upper sash also render as brown-filled panels rather than white-framed glazing, and the east side wall is a long blank red plane.

Identity flag: PROVISIONAL reassigned identity remains — named footprint 105.9 m east of the NRHP point, depth oversize unresolved, anchor unverified; this alone bars a pass. Improved vs stage 3 (2.80 -> 3.30); no regression — invented north/side openings removed, north stair added.
