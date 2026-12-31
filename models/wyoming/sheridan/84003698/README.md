---
nrhp_ref: '84003698'
name: Clearmont Jail
state: wyoming
county: Sheridan
city: Clearmont
address: Water St.
gers_id: 820fe7b7-3d8f-4ede-aa72-bd2c9fd21806
status: held
lon: -106.38008755
lat: 44.6393238
eave_height_m: 2.45
total_height_m: 2.74
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003698.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003698.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003698
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues; reassigned oversize outline 34m from NRHP point; rotation/front/anchor
    unverified
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -106.38008755
  lat: 44.6393238
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 1
  footprint_wkb_hex: 0103000000010000000500000070557ebe52985ac04ba13da8d5514640ac25789e53985ac0391ca732d65146408219f8f653985ac0a5ec3e11d55146404749fe1653985ac0b771d586d451464070557ebe52985ac04ba13da8d5514640
  bbox:
  - -106.3801248
  - 44.6392983
  - -106.3800503
  - 44.6393493
publishable: false
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; reassigned oversize outline 34m from NRHP point; rotation/front/anchor
  unverified
---

# 84003698 - Clearmont Jail

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round);
candidate hash = stage-5 hash (verified). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and
compared with the evidence below. No generic generator, no photo textures.
Index/county README are the coordinator's; not touched here.
Status: **HELD (stage 3) / stage 5 PENDING-REJUDGE**.

## Evidence

Section 7 + verbal boundary read; 1982/83 Photos viewed (front, view to northwest; door hinge detail). 1922 steel/concrete jail 12 ft x 14 ft 4 in x 9 ft, 5.5 in walls, rough painted concrete, gable roof, barred front door 2'10"x6'8" flanked by two barred windows 1'5"x2'7"; hallway + two cells; frame additions demolished 1983; behind 1939 Town Hall.

## Match decision / footprintProblem

REASSIGNED to 820fe7b7 (19.3 m2, v1, named 'Clearmont Jail' in Overture/OSM, 34 m from NRHP point, behind/north-east of named Clearmont Town Hall footprint 6193fdc9) on name + size + position convergence. Nearest 1c9f6abe (184.9 m2, 2.1 m) rejected: an order of magnitude larger than the documented 16.0 m2 jail. footprintProblem: outline ~20% oversize vs documented plan and rotated; model uses documented plan inside it, front facing SE. Anchor unverified. Coordinator: record reassignment/footprintProblem in index.

## Stages

1 massing: documented plan, low gable, roof vent. 2 openings: barred door/windows front, inferred rear cell window. 3 materials/refinement: steel bars, base band, door step. Candidate = stage 5, HELD pending rejudge.

5 fix round (judge fixes 2-5; fix 1 identity cannot be resolved from
cached evidence, so reassigned/too-big HELD stands): exact documented
plan restored, 12 ft x 14 ft 4 in (3.66 x 4.37 m, was 3.8 x 4.1 m) and
9 ft total height (ridge 2.74 m, eave 2.45 m); roof overhang reduced
to 0.06 m so the front reads near-flat as photographed; vent shrunk
to photo scale (cap to 2.98 m); front windows rebuilt wide/high
(0.62 x 0.55 m at 1.55-2.10 m) per photo aspect -- CONFLICT recorded:
nomination states 1'5" x 2'7", photographs read wide; dense barred
grilles on door (7 verticals + 5 horizontals + 2 strap hinges) and
windows (5 + 2) per front/hinge-detail photos; inferred rear window,
pale base band and steps REMOVED; lighter rough painted-concrete wall
and less dominant concrete roof. Regression/detail check: side/rear
plain, no unevidenced openings or ornament, silhouette = low gable +
small vent only.

## Palette / heights

Rough light painted concrete, mid-grey concrete roof, black steel bars/door. Eave 2.45 m, ridge 2.74 m (9 ft documented), vent cap 2.98 m.

## Gaps

Rear/side fenestration unevidenced and left plain; interior cells not
modelled; demolished frame additions not modelled. Window size
text/photo conflict recorded above. Reassigned outline ~20% oversize
(footprintProblem too-big), rotation/front orientation and anchor
unverified -- identity fix still owed before any pass.

## Judge reviews

# 84003698 Clearmont Jail — Stage 3 Judge

Independent judge: I was not the sculptor. This is a separate critical review of the unchanged stage-3 candidate against the nomination and photographs. `candidate.gltf` was verified byte-identical to `rounds/stage-3.gltf` (`cmp` clean). Triangulated panel lines and bow-tie shading in `render.png` were treated as render/panelisation artifacts, not geometry; `sculpt.py` was checked to confirm actual dimensions and placements.

Identity flag: reassigned
footprintProblem: too-big

## Evidence summary

Section 7 describes a 1922 solid steel-and-concrete jail behind the 1939 Clearmont Town Hall, 12 ft wide × 14 ft 4 in long × 9 ft high, with 5.5 in walls, rough painted concrete overall, a gable roof, a barred front door 2 ft 10 in × 6 ft 8 in flanked by two barred front windows 1 ft 5 in × 2 ft 7 in, and an interior hallway with two cells. Frame additions were demolished in 1983. The 1982/83 photographs show the front looking northwest: a near-flat front parapet line, a central heavily barred door, small horizontally-reading barred windows set high, weathered frames, a small roof vent, and rough concrete texture; one photograph is a door-hinge/bar detail. The README/sculpt record rejection of the nearest 184.9 m² candidate and reassignment to a named 19.3 m² footprint 34 m from the NRHP point, about 20% oversize versus the documented 16.0 m² plan, with an unverified anchor.

## Scores

| Category | Score |
|---|---:|
| Massing | 3.0 |
| Openings | 2.5 |
| Features | 2.5 |
| Materials | 3.0 |
| Footprint | 2.0 |
| Mean | 2.6 |

Verdict: HELD

Pass-bar assessment: fails. Mean 2.6 is below 3.5; Openings, Features and Footprint are below 3; footprint fit 2.0 is below the required 3. The reassigned, oversize outline cannot be passed on the small building's appearance. It still ships under ship-everything/honest-quality rules with this verdict recorded.

## Largest discrepancy

Identity/footprint: the model sits in a reassigned outline that is roughly 20% larger than the documented jail plan and rotated relative to it, with the documented plan merely placed inside it and the anchor unverified. Until the named footprint, its rotation, and the front orientation are independently confirmed against the Town Hall relationship in the nomination, this cannot be treated as a verified footprint fit.

## Other discrepancies

- The modelled plan is 3.8×4.1 m (about 12.5×13.5 ft), compressing the documented 12×14 ft 4 in proportions; the render consequently reads longer/deeper relative to its front than the photographs.
- The gable roof is too assertive: large dark slopes with overhang dominate the render, whereas the photographs show a much flatter front parapet/roof reading with only a small vent breaking the line. The vent is modelled to 3.18 m, above the documented 9 ft (2.74 m) building height, and reads as a conspicuous black cap.
- Front windows are modelled as narrow vertical 0.43×0.79 m units; in the photographs they read as small, wide, high barred openings. Their bar pattern is also far too sparse — three vertical bars and one horizontal — against the dense barred grid visible in the front and hinge-detail photographs.
- The door bars are likewise sparse verticals with no dense horizontal grille, heavy hinges, or weathered wood inner door/frame evidence.
- A rear cell window is invented with no rear photograph or Section 7 support; the side/rear elevations should remain plain or be explicitly labelled inferred in the geometry's quality record.
- The pale base band and entrance steps are unsupported additions and soften the rough, painted-concrete, ground-hugging character; wall colour is a smooth tan-grey rather than rough light painted concrete, and the roof is an undifferentiated dark grey.

## Fixes

1. Independently verify the reassigned footprint: confirm name, position behind/northeast of Town Hall, rotation, and which short face is the documented front; if the outline remains oversize, keep footprint fit below 3 and the HELD verdict.
2. Restore the exact documented 12×14 ft 4 in plan proportions and 9 ft total height; reduce roof overhang/slope visibility so the front reads as in the photographs, and shrink the vent to photo scale.
3. Rebuild the front openings from the photographs: high, wide-reading barred windows and a dense barred door grille with heavy hinges/frame, reconciling the stated dimensions with the photographic aspect ratio and recording any conflict.
4. Remove or clearly downgrade the inferred rear window, pale base band, and steps unless evidence is found.
5. Use a rougher, lighter painted-concrete material and a less dominant roof material.

## Re-judge (stage 5)

Independent critical re-judge: I was not the sculptor/fixer. Verified `candidate.gltf` is byte-identical to `rounds/stage-5.gltf` (sha256 `805d674c7b985aba5129fba779fae587c24e92bd609153cae7c7a8035c514c35` for both) and differs from stage 3. Re-read Section 7/verbal boundary and the 1982/83 photographs (front to northwest, door-hinge detail) in the cached NPS evidence, plus README, `sculpt.py`, and `render.png`; triangulated panel lines/bow-tie shading in the render were treated as panelisation artifacts, with dimensions checked in code.

Identity flag: reassigned
footprintProblem: too-big

| Category | Score |
|---|---:|
| Massing | 3.0 |
| Openings | 3.0 |
| Features | 3.0 |
| Materials | 3.0 |
| Footprint | 2.0 |
| Mean | 2.8 |

Verdict: HELD

Pass-bar assessment: fails. Mean 2.8 is below the required 3.5 and footprint fit 2.0 is below the required 3 (no other category is below 3). The model sits in a reassigned outline about 20% larger than the documented plan, 34 m from the NRHP point, with rotation/front orientation and anchor unverified, so it must not pass on the small building's improved appearance. It ships under ship-everything/honest-quality rules with this verdict recorded.

## Largest remaining discrepancy

Identity/footprint is unchanged and still decisive: the documented 12×14 ft 4 in plan is merely placed inside a reassigned, oversize, rotated outline whose name/position behind Town Hall has not been independently verified against the nomination. Until that footprint, its rotation, and which face is the documented front are confirmed, footprint fit cannot reach 3 and the model cannot pass.

Improved/regressed vs stage 3: improved overall, mean 2.6 → 2.8, with no category regressing (Massing 3.0→3.0, Openings 2.5→3.0, Features 2.5→3.0, Materials 3.0→3.0, Footprint 2.0→2.0). Per-fix assessment: (1) Verify reassigned footprint — not done (cannot be resolved from cached evidence); reassigned/too-big HELD correctly retained. (2) Exact plan/height/roof/vent — largely fixed: 3.66×4.37 m plan and 2.74 m (9 ft) ridge restored, overhang reduced to 0.06 m, vent shrunk; but the render's grey gable slopes still dominate the side view and the front gable triangle shows where photographs read a near-flat parapet line, and the vent cap at 2.98 m still exceeds the documented 9 ft height. (3) Front openings — improved: high wide-reading barred windows and a dense door grille (7 verticals + 5 horizontals) with strap hinges now match the front/hinge photographs far better; however the modelled 0.62×0.55 m windows contradict the nomination's stated 1'5"×2'7" (conflict recorded, not resolved), and there is still no wooden inner door or weathered wood frames. (4) Inferred rear window, pale base band, and steps — removed, as required. (5) Materials — improved: lighter rough painted-concrete walls and a less dominant roof, though both remain flat undifferentiated greys rather than rough concrete overall.

Regression/detail check: no regression found. Side/rear elevations are now plain with no unevidenced openings, base band, steps, or ornament; the barred grids are regular; silhouette is a low gable with a small vent only, with no invented chimneys/dormers. The remaining detail defects are the parapet-vs-gable front reading, vent height, unresolved window-dimension conflict, and missing wood door/frames noted above.

Next fixes if HELD: (1) Independently verify the reassigned footprint — name, position behind/northeast of Town Hall, rotation, front face, and anchor — or keep footprint fit below 3 and HELD. (2) Flatten the front roof/parapet reading to match the photographs and bring the vent within a defensible height. (3) Resolve or explicitly bound the window text/photo dimension conflict and add the wooden inner door/weathered frames. (4) Give walls and roof a rougher, unified painted-concrete character.
