---
nrhp_ref: '84003703'
name: Wissler, Susan, House
state: wyoming
county: Sheridan
city: Dayton
address: 406 Main St.
gers_id: 45241aa0-728f-4203-8de2-4b38ea1bc6ca
status: held
lon: -107.26304822
lat: 44.87587595
eave_height_m: 5.7
total_height_m: 7.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003703.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003703.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003703
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 1.5
  footprint_fit: 1.5
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues; provisional inferred segment of merged Main St row, reassigned
    ~185m from NRHP point; segment boundary unverified
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -107.26304822
  lat: 44.87587595
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 1
  footprint_wkb_hex: 0103000000010000000b0000000a6af816d6d05ac0df3653211e704640d367075cd7d05ac0b5b7a51f1e7046407448c55ad7d05ac05d8c81751c704640bc84f9e1d6d05ac05d8c81751c70464027c522e1d6d05ac04508347d1b7046405766005ed5d05ac06f87e17e1b70464022c66b5ed5d05ac069de16d11b70464094597336d3d05ac0bcdc71d41b704640f378b537d3d05ac0c1374d9f1d7046403f0a8d16d6d05ac0d9791b9b1d7046400a6af816d6d05ac0df3653211e704640
  bbox:
  - -107.2631445
  - 44.8758389
  - -107.2628914
  - 44.8759195
publishable: false
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues; provisional inferred segment of merged Main St row, reassigned
  ~185m from NRHP point; segment boundary unverified
---

# 84003703 - Wissler, Susan, House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round);
candidate hash = stage-5 hash (verified). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and
compared with the evidence below. No generic generator, no photo textures.
Index/county README are the coordinator's; not touched here.
Status: **HELD (stage 3) / stage 5 PENDING-REJUDGE**.

## Evidence

Section 7 read; July 1983 Photos viewed (front, front-side). 1885 frame false-front commercial building, 1.5/2 storeys, grey shiplap, gable roof hidden by frame facade, large storefront windows flanking central entry with sidelights, two original double-hung upper windows with later shutters, small one-storey shed-roofed rear addition, rock foundation sided over; Lot 2 + N31 Lot 3 Block 15.

## Match decision / footprintProblem

REASSIGNED + MERGED footprint: chosen 45241aa0 (135.2 m2, v1, named 'Susan Wissler House'), 185 m north of the NRHP point; nearest candidates at the NRHP point (161d8d12 69.7 m2, 5e01d7f7 337.4 m2) rejected for no name/address convergence. Named footprint sits beside 408 Main St (Dayton Mercantile, adjacent address; published coords 44.87562,-107.26274), supporting the northern site over the NRHP point. footprintProblem: outline is a merged Main St row (20.0x8.9 m); modelled west unit (7.3x7.2 m + rear shed leg) matches photo width and documented rear addition, east 10.4 m block is a neighbour and unmodelled. Segment identity provisional, anchor unverified. Coordinator: record reassignment/merged footprintProblem in index.

## Stages

1 massing: west unit, false-front parapet, hidden gable, rear shed addition. 2 openings: storefront door/sidelights/windows, upper windows, west side windows. 3 materials/refinement: cornice/fascia, pilasters, shutters, foundation band, step. Candidate = stage 5, HELD pending rejudge.

5 fix round (judge fixes 2-5; fix 1 identity cannot be resolved from
cached evidence, so provisional/one-of-several HELD stands): 4 invented
west side windows REMOVED, side wall blank shiplap as photographed;
upper windows moved to the closer photographic pair with shutters on
the OUTER sides only; storefront rebuilt with transom band, bulkheads,
protective grillework (Section 7), narrower sidelights and pilasters
at the bay divisions; false front given cap/side returns and the gable
lowered (ridge 6.9 m) and retreated behind it; pale foundation band
removed (rock foundation sided over, siding to grade); roof/shutter/
door tones separated; invented rear-addition window/door removed, rear
shed leg kept as outline-derived with its west offset flagged.
Regression/detail check: front openings regular and symmetric, no
side/rear fenestration invented, silhouette = false front + hidden
gable, no dormers/chimneys added (none evidenced).

## Palette / heights

Grey shiplap, dark roof, dark shutters/door, light trim. Eave 5.7 m, ridge 6.9 m retreated behind false front 7.3 m.

## Gaps

Merged-row segment boundary/width and 406 Main St identity
unverified (footprintProblem one-of-several, reassigned ~185 m from
NRHP point); east neighbour block unmodelled; rear addition offset is
outline-derived; rear/side fenestration unevidenced and left plain;
anchor unverified -- identity fix still owed before any pass.

## Judge reviews

# 84003703 Wissler, Susan, House — Stage 3 Judge

Independent judge: I was not the sculptor. This is a separate critical review of the unchanged stage-3 candidate against the nomination and photographs. `candidate.gltf` was verified byte-identical to `rounds/stage-3.gltf` (`cmp` clean). Triangulated panel lines and bow-tie window shading in `render.png` were treated as render/panelisation artifacts, not geometry; `sculpt.py` was checked to confirm actual dimensions and placements.

Identity flag: provisional
footprintProblem: one-of-several

## Evidence summary

Section 7 describes an 1885 frame false-front commercial building at 406 Main Street, Dayton: 1.5/2 storeys, grey shiplap siding, a gable roof hidden by the frame facade, large storefront windows flanking a central entry with sidelights, two original double-hung upper windows with later shutters, a small one-storey shed-roofed rear addition, and a rock foundation since sided over. July 1983 photographs show the front and a front-side view: a plain shiplap false front, closely paired upper windows with shutters on the outer sides, a divided storefront with bulkheads, and a largely blank shiplap side wall under a roof sloping toward the rear. The README/sculpt record reassignment 185 m north of the NRHP point to a named 135.2 m² outline beside 408 Main Street, modelling only the inferred west unit (7.3×7.2 m plus rear leg) of a merged 20.0×8.9 m Main Street row, with the east 10.4 m neighbour unmodelled and the anchor unverified.

## Scores

| Category | Score |
|---|---:|
| Massing | 3.0 |
| Openings | 2.5 |
| Features | 2.5 |
| Materials | 3.0 |
| Footprint | 1.5 |
| Mean | 2.5 |

Verdict: HELD

Pass-bar assessment: fails. Mean 2.5 is below 3.5; Openings, Features and Footprint are below 3; footprint fit 1.5 is below the required 3. A provisional segment of a merged row, reassigned far from the NRHP point, must not be passed on storefront appearance. It still ships under ship-everything/honest-quality rules with this verdict recorded.

## Largest discrepancy

The model is only an inferred west slice of a merged Main Street row footprint, reassigned about 185 m from the NRHP point, with the segment boundary, the unmodelled east neighbour, and the anchor all unverified. The building modelled may be the right storefront type, but the footprint does not establish that this slice, at this position and width, is the Wissler house.

## Other discrepancies

- Four west side windows (two per floor) are invented in `sculpt.py`; the front-side photograph shows a largely blank shiplap side wall. This is complexity added without evidence.
- Upper windows are spaced too far apart and given shutters on both sides of each window; the photographs show a closer central pair with shutters reading on the outer sides only.
- Storefront glazing is oversimplified into tall dark planes: the photographic transom/bulkhead division, grillework noted in Section 7, door/sidelight proportions, and pilaster rhythm are not convincingly reproduced, and sidelights crowd the entry.
- The false front is a thin applied plane with a pale cornice strip; the gable roof behind it is too visible and too bulky in the render, weakening the documented "gable hidden by frame facade" reading. The rear shed addition is offset west beyond the main west wall, creating an L-plan that is asserted from the merged outline leg rather than demonstrated.
- The pale foundation band contradicts the sided-over rock foundation; grey shiplap is broadly right but too flat/dark, and roof/shutter/door colours merge into one near-black mass.
- Rear and side fenestration beyond the front photographs is inferred without labelling in the model quality beyond the README gaps note.

## Fixes

1. Resolve identity before refining appearance: verify the 406 Main Street segment boundary within the merged row, its width/depth, and its position relative to 408 Main Street and the NRHP point; until then keep footprint fit well below 3 and the HELD verdict.
2. Remove the invented west side windows unless photographic or documentary evidence is found; keep the side wall blank shiplap as photographed.
3. Move the upper windows to the closer photographic pairing and use outer shutters only; rebuild the storefront with transom, bulkheads, grillework, correct sidelights and pilasters.
4. Make the false front a substantial shiplap facade that actually hides the gable from the front, lower/retreat the visible roof bulk, and justify or correct the rear addition's offset and shed roof.
5. Replace the pale foundation band with siding-over-rock treatment and separate roof, shutter and door tones.

## Re-judge (stage 5)

Independent critical re-judge: I was not the sculptor/fixer. Verified `candidate.gltf` is byte-identical to `rounds/stage-5.gltf` (sha256 `66e4b0b5488bf8f836d0653ede331795d436c703ae8285e461c511efe8ecdeb7` for both) and differs from stage 3. Re-read Section 7 and the July 1983 photographs (front and front-side) in the cached NPS evidence, plus README, `sculpt.py`, and `render.png`; triangulated panel lines/bow-tie shading in the render were treated as panelisation artifacts, with dimensions checked in code.

Identity flag: provisional
footprintProblem: one-of-several

| Category | Score |
|---|---:|
| Massing | 3.0 |
| Openings | 3.0 |
| Features | 3.0 |
| Materials | 3.0 |
| Footprint | 1.5 |
| Mean | 2.7 |

Verdict: HELD

Pass-bar assessment: fails. Mean 2.7 is below the required 3.5 and footprint fit 1.5 is below the required 3 (no other category is below 3). This is a provisional west segment of a merged Main Street row, reassigned about 185 m from the NRHP point with segment boundary and anchor unverified, so it must not pass on storefront appearance. It ships under ship-everything/honest-quality rules with this verdict recorded.

## Largest remaining discrepancy

Identity/footprint is unchanged and still decisive: the model is only an inferred west slice (7.3×7.2 m plus rear leg) of a merged 20.0×8.9 m row outline, with the east neighbour unmodelled and the 406 Main Street segment boundary, width/depth, and position relative to 408 Main Street unverified. The storefront type may be right, but the footprint does not establish that this slice, at this position and width, is the Wissler house.

Improved/regressed vs stage 3: improved overall, mean 2.5 → 2.7, with no category regressing (Massing 3.0→3.0, Openings 2.5→3.0, Features 2.5→3.0, Materials 3.0→3.0, Footprint 1.5→1.5). Per-fix assessment: (1) Resolve identity — not done (cannot be resolved from cached evidence); provisional/one-of-several HELD correctly retained. (2) Invented west side windows — removed; side wall is now blank shiplap as photographed, and the invented rear-addition window/door were also removed. (3) Upper pair/storefront — improved: closer upper pair with shutters on the outer sides only, transom band, bulkheads, protective grillework, narrower sidelights, and pilasters at the bay divisions; storefront glazing remains tall dark planes and the grille bars run across the transom as well as the glazing. (4) False front/roof/rear addition — partly fixed: cap and side returns added, gable lowered to 6.9 m and retreated behind the 7.3 m false front so the front reads hidden as documented; but the roof still reads as a bulky dark mass from the side/rear in the render, and the rear shed leg still extends west beyond the main west wall on outline-derived assertion. (5) Foundation/tones — fixed in kind: pale foundation band removed (siding to grade over the sided-over rock foundation) and roof/shutter/door tones separated, though grey shiplap remains flat.

Regression/detail check: no regression found. Front openings are regular and symmetric, no side/rear fenestration is invented, shutters are outer-only, and the silhouette is false front plus hidden gable with no dormers or chimneys added (none evidenced). Remaining detail defects are the bulky side/rear roof reading, west-offset rear leg, grille-over-transom, and flat shiplap noted above.

Next fixes if HELD: (1) Verify the 406 Main Street segment boundary within the merged row — width/depth, position relative to 408 Main Street and the NRHP point, and anchor — or keep footprint fit well below 3 and HELD. (2) Justify or correct the rear addition's west offset and shed roof from evidence. (3) Reduce the side/rear roof bulk so the gable reads hidden by the frame facade from all photographed angles. (4) Refine storefront glazing/grillework (not across the transom) and give the shiplap more substance.
