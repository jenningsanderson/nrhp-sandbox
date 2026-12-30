---
nrhp_ref: '66000760'
name: Swan Land and Cattle Company Headquarters
state: wyoming
county: Platte
city: Chugwater
address: E side of Chugwater
gers_id: 7c9eccf8-fa70-4f2a-8984-ceea8710e798
status: held
held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues; weak/unverified identity (size/position convergence only) +
  complex: general store modelled only; house/office/barn unmodelled'
lon: -104.81951399999998
lat: 41.754543
eave_height_m: 5.6
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/66000760.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/66000760.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/66000760
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality
    noted, iteration continues; weak/unverified identity (size/position convergence
    only) + complex: general store modelled only; house/office/barn unmodelled'
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -104.81951399999998
  lat: 41.754543
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 01030000000100000007000000dc7f643a74345ac0855b3e9292e04440e256410c74345ac09692e52494e04440c7d9740470345ac08b18761893e04440d95e0b7a6f345ac0dcd6169e97e04440471cb28174345ac06a2fa2ed98e044402fc03e3a75345ac0083a5ad592e04440dc7f643a74345ac0855b3e9292e04440
  bbox:
  - -104.819655
  - 41.754473
  - -104.819304
  - 41.754667
publishable: false
---

# 66000760 - Swan Land and Cattle Company Headquarters

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`). No generic generator, no photo
textures, Mapillary not used. Index/county README are the coordinator's; not
touched here. Status: **PENDING-JUDGE**.

## Evidence

Digitized Text+Photos; Section 7 read, 1975 photos viewed (aerial, manager's house, office, residence). Four buildings in N-S row facing east: (1) general store 1913 northernmost, 52x90 ft, white clapboard, black corner boards, heavy wood plank porch across main facade (badly decayed 1975), red asphalt gable roof, 3 chimneys, shed dormer in loft; (2) manager's house 1876, 31x40 ft + 25x43 ft rear addition; (3) 1918 office; (4) large red barn c.1876 southernmost.

## Match decision

WEAK-CANDIDATE SCRUTINY: all 5 listed candidates score 30 (polygon-overlap only). Candidate 7c9eccf8 accepted as the GENERAL STORE on size+position convergence: 430.8 m2 vs documented 52x90 ft = 434 m2; northernmost large footprint in the polygon; span ~29x21 m = 27.4 m depth + porch, 15.8 m front + skew. The other candidates (122/71/132/28 m2) are consistent with office/manager's-house parts/outbuildings, none matches a documented size as exactly. Modelled building = general store only; manager's house, office, and barn NOT modelled (complex flag for coordinator). Anchor unverified; outline is skewed/hexagonal, walls follow it, gable roof is rectangular over it.

## Stages

1. Massing: footprint-locked masses + roof form (see sculpt.py STAGE1).
2. Openings/features: doors/windows/identity features (STAGE2).
3. Materials/refinement: trim, bands, palette details (STAGE3). Candidate = stage 3.

## Palette / heights

White clapboard, black corner boards/fascia, red asphalt gable roof. Eave 5.6 m, ridge 8.6 m, chimneys 9.4 m (photo proportion).

## Gaps

- Store openings/dormer placement estimated from Section 7 + aerial only (no close store photo in set). Porch modelled intact though decayed in 1975. Other 3 contributing buildings unmodelled.

## Stage 5 — judge fix round (2026-12-30, pending re-judge)

Independent judge (stage 3, mean 2.6, HELD; see JUDGE.md) largest
discrepancy: weak identity/completeness + broken gable/porch roof.
Stage-5 fixes, candidate = stage 5 (`rounds/stage-5.gltf`), status
**pending-rejudge** (not self-judged):

- Roof geometry repaired: walls regularised from the skewed ML polygon
  to the documented 52×90 ft rectangle (15.8 m front, 25 m depth +
  porch) inside the footprint; gable ends now close cleanly, no
  overlapping/gapping roof planes; porch roof is one heavy shed plane
  with black beam/fascia and thick posts across the main facade.
- Porch condition choice explicit: modelled INTACT as built; Section 7
  documents it badly decayed in 1975.
- Three chimneys raised (9.4→10.2 m) piercing the ridge; shed-roof loft
  dormer rebuilt in shed form on the north slope with three lights
  (was a small gable dormer).
- Clapboard shadow-course bands, continuous black corner boards and
  eave fascia, foundation plinth. Main-facade openings remain
  ESTIMATED (no close store photo in the nomination set) and are
  labelled as such; east upper windows hidden behind the porch roof
  were removed, gable loft window added (estimated).
- NOT resolved here (coordinator): general-store footprint assignment
  rests on size/position convergence only (all candidates scored 30) —
  rematch against latest Overture/aerial still owed; manager's house,
  office and barn (3 of 4 contributing buildings) remain unmodelled;
  anchor unverified. Render from NE: east storefront porch + north side.

## Judge reviews

# Independent judge — 66000760 Swan Land and Cattle Company Headquarters (stage 3)

Independent judge, not the sculptor. Judged from Section 7 + 1975 nomination
photos in the NPS cache against `render.png` (stage-3 candidate, general
store only); sculpt geometry/code not inspected. Pass bar (SKILL.md):
mean ≥ 3.5, no category < 3, footprint fit ≥ 3.

| Category | Score /5 | Basis |
|---|---:|---|
| Massing | 3.0 | Long white block with red gable roof and front porch is the right general form for the 52×90 ft store, but gable ends read open/broken with overlapping roof planes and white triangular gaps, and the porch roof breaks into red shards. |
| Openings | 2.0 | Only two sparse dark side openings and a shadowed porch front are legible; storefront/door/window rhythm on the main facade cannot be verified and is admittedly estimated (no close store photo). |
| Features | 2.5 | Porch, shed dormer and chimneys are attempted, but dormer is small/misplaced-looking, chimneys barely rise above the ridge (Section 7: three chimneys piercing the roof), black corner boards/fascia are only fragmentary, and the porch is modelled intact though documented badly decayed in 1975. |
| Materials | 3.0 | White walls, red asphalt roof and black trim match Section 7 in hue, but walls read as wireframe/blank panels with no clapboard siding. |
| Footprint | 2.5 | Weak match: all candidates scored 30 (polygon overlap only); assignment to the general store rests on size/position convergence alone, outline is skewed/hexagonal, anchor unverified. Manager's house, office and barn — three of the four contributing buildings — are unmodelled. |

Mean: 2.6 / 5.

Verdict: HELD

Identity flag: WEAK / UNVERIFIED identity for the modelled building
(general-store assignment by size/position convergence only) and complex
incomplete (1 of 4 contributing buildings modelled). Flag for coordinator
rematch/complex decision.

## Largest discrepancy

Identity and completeness: a weak-candidate footprint is presented as the
general store while the other three contributing buildings of the
headquarters complex are absent, and the broken gable/porch roof silhouette
undermines even the single-building read.

## Fixes

1. Coordinator to confirm or rematch the general-store footprint against latest Overture/aerial evidence; record why this candidate and not the others, and decide modelling of manager's house, office and barn.
2. Repair roof geometry so gable ends close cleanly, roof planes do not overlap/gap, and the porch roof is one heavy wood-plank porch roof across the main facade.
3. Raise/clarify the three chimneys and the shed-roof loft dormer per Section 7/aerial; state porch condition choice (intact vs 1975 decayed) explicitly.
4. Evidence the main-facade openings from aerial/HABS or other imagery, or label them estimated in the package; add clapboard coursing and continuous black corner boards/fascia.
5. Verify anchor and skewed outline handling before re-judge.

## Re-judge (stage 5)

Independent critical re-judge, not the sculptor/fixer. Judged stage-5
`render.png` + `sculpt.py` against cached Section 7
(`66000760-sec7.txt`) and the 1975 nomination photo sheet. No close
general-store photo exists in the set. `candidate.gltf` verified
byte-identical to `rounds/stage-5.gltf` (sha256 574fa6e2…).

Identity flag: WEAK / UNVERIFIED and complex INCOMPLETE — the modelled
building is assigned as the 1913 general store by size/position
convergence only (all candidates scored 30, polygon overlap only), the
anchor is unverified, and the manager's house, 1918 office and red
barn — three of the four contributing buildings Section 7 describes in
the east-facing row — remain unmodelled. This is materially unresolved
identity/completeness; the repaired single-building appearance does not
override it.

| Category | Score /5 | Basis |
|---|---:|---|
| Massing | 3.5 | Gable ends now close cleanly and the porch is one shed plane; documented 52×90 ft rectangle is legible. But walls were regularised off the skewed footprint outline to achieve this, eave/ridge heights are photo-proportion estimates, and the shed dormer box and three chimneys read oversized against the roof. |
| Openings | 2.5 | East storefront (3 doors, 2 windows), 4+4 side windows and gable loft window are all estimated — no close store photo evidences count, rhythm or size; rhythm is regular but invented, and side windows are uniformly tall. |
| Features | 3.0 | Heavy porch with beam/posts/deck, three ridge chimneys, shed dormer, continuous black corner boards/fascia all present and porch-intact choice is explicit (Section 7: badly decayed in 1975). Chimneys are solid black blocks with light caps (no Section 7 basis for black masonry), dormer is a bulky box with three lights of unverified size/placement, porch roof is red asphalt by assumption for a "heavy wood plank porch". |
| Materials | 3.0 | White clapboard, red asphalt gable roof, black trim match Section 7 hues; clapboard shadow courses and plinth are present but faint, walls still read near-blank grey-white. |
| Footprint | 2.5 | Weak-candidate assignment unresolved, regularised rectangle departs from the ML outline it claims to root in, anchor unverified, 3 of 4 contributing buildings absent. |

Mean: 2.9 / 5.

Verdict: HELD

Pass-bar assessment: FAILS — mean 2.9 < 3.5, Openings 2.5 and
Footprint 2.5 are < 3 (footprint ≥ 3 required). Held on
identity/completeness grounds regardless of the improved roof.

## Largest remaining discrepancy

Identity and completeness: one weakly-assigned building stands in for a
four-building headquarters complex, with its footprint assignment,
anchor and all main-facade openings unverified, while the manager's
house, office and barn are absent.

Improved/regressed vs stage 3: improved (mean 2.6 → 2.9); no category
regressed, but Footprint did not improve. Per prior fix: (1) rematch/
complex decision — NOT DONE (coordinator item, still owed);
(2) roof/porch geometry repaired — DONE, clean gables, one porch
plane; (3) chimneys/dormer raised and shed-form, porch condition
stated — DONE in form, chimney colour/bulk and dormer bulk now
overshoot; (4) openings evidenced — NOT DONE, still estimated and
labelled; clapboard/corner boards — DONE but faint; (5) anchor/skewed
outline verified — NOT DONE; outline was regularised away from, not
verified.

Regression/detail check: no broken-geometry regression; detail pass
flags black oversized chimneys (silhouette detail with no evidence),
bulky dormer box, red porch roof assumed, and invented-but-regular
opening rhythm presented at full confidence in the render. Removing
the hidden east upper windows was correct.

Concrete next fixes:
1. Coordinator rematch against latest Overture/aerial: confirm or
   reassign the general-store footprint, verify anchor, and decide/
   commission manager's house, office and barn modelling — until then
   identity/completeness keeps this HELD.
2. Evidence main-facade and side openings (HABS 1971 / Historic Sites
   Survey 1959 cited in the nomination, aerials, later imagery) or
   reduce them to the minimum Section 7 supports.
3. Chimneys in masonry colour at evidenced bulk/height (one crumbling
   in 1975); shrink/place the shed dormer from aerial evidence;
   justify or change the red porch roof.
4. Stronger clapboard coursing; reconcile regularised walls with the
   footprint outline and record the deviation in the index.
