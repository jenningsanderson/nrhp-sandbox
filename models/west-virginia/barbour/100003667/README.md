---
nrhp_ref: '100003667'
name: Golden Rule, The
state: west-virginia
county: barbour
city: Belington
address: 122 Crim Avenue
gers_id: 50414702-b6bb-4d2e-8ec4-4afc1d836336
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -79.936799437
lat: 39.023582962
eave_height_m: 11.8
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100003667.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100003667.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100003667
anchor:
  lon: -79.936799437
  lat: 39.023582962
  method: pole-of-inaccessibility inside modelled main block (stage-5 deviation; ring
    vertex-mean fell outside merged polygon)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000be7dc27ef4fb53c0ff0d3565028343407f839b31f1fb53c059bb92890083434008e00b38f0fb53c0695c93c9048343402828452bf7fb53c02bd615d808834340b11fbd3cf8fb53c0f2875572048343406b65c22ff5fb53c0056f48a3028343400b15d2d0f5fb53c059bb928900834340156f641ef9fb53c0d560753f02834340c8725cd7f9fb53c0607e0283ff824340d0b46911f6fb53c0b4ca4c69fd824340be7dc27ef4fb53c0ff0d356502834340
  bbox:
  - -79.9371241
  - 39.0233585
  - -79.9365368
  - 39.0237074
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100003667 — Golden Rule, The

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, pending judge).

## Evidence

Italianate mercantile building 1902, three stories, eight bays deep three wide, brick seven-course common bond, parapets concealing flat roof, corbeled/bracketed ochre brick cornice east/north, stepped south parapet, painted signs north/south (lettering not modelled), recessed centre entrance with demi-lune transom, paired arched windows east/west/north with golden soldier-course arches, segmental arches elsewhere, 1-story frame south addition c.1970. Photos in Text PDF: 3-bay brick facade, paired arched upper windows, arched entrance, painted side sign.
Photos viewed in nomination Text PDF (Photos PDF placeholder).

## Match decision

Point-in-footprint score 90, 862.2 m2 merged trace incl. south addition and adjoining mass (flagged); main block + addition modelled as distinct volumes. Photos PDF placeholder; photos viewed in Text PDF.
Anchor = footprint ring vertex-mean (-79.93687344, 39.02350878),
never the NRHP point. NOTE: vertex-mean anchor falls in the concave notch OUTSIDE the merged footprint polygon (verified); sculpt origin retained per anchor rule, judge/coordinator to decide on pole-of-inaccessibility re-anchor.
Anchor source [-79.93679041599995, 39.023587760000055]. Footprint 862.2 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (see tranche flags for shared/wrong claims).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 11.8 m, total 12.6 m from nomination
description + photo proportion; Overture height 6.719130039215088 not used as eave.

## Review

Pending independent judge; sculptor did not self-judge. Status held.

## Stage 5

Stage 5 fix (judge 2.60 HELD, merged footprint, pending re-judge): main-block-only remodel -- adjoining mass dropped, documented 3-wide x 8-deep main block plus 1-storey frame south addition with hyphen only; eight-bay north rhythm with paired arched windows, demi-lune transom over centre entrance, ochre corbeled/bracketed cornice (pale trim in palette) east+north, stepped south parapet, south wall windowless per nomination, thin painted-sign panels with abstract lettering bars north+south. DEVIATION: anchor re-set from footprint ring vertex-mean (which fell in the concave notch OUTSIDE the merged polygon) to pole of inaccessibility (-79.936799437, 39.023582962), inside the modelled main block; lon/lat and anchor front matter updated accordingly, footprint/GERS unchanged. Rebuilt, rounds/stage-5.gltf == candidate.gltf, render.png regenerated and viewed.
Status remains HELD pending independent re-judge; fixer did not judge.

## Stage 6

Stage 6 fix (re-judge 3.30 HELD, merged footprint, pending re-judge): painted signs rebuilt per nomination Photos 5 & 10 -- dark faded accent panel with pale trim lettering bars (lettering not modelled), panelized in <=1.8 m segments so it reads as a painted band, not a slab; north single-line "Golden Rule Co." sign thinned into the band between 2nd/3rd floors, clear of the paired arched windows; south larger sign (first-to-second floor, about twice as wide as tall, three lettering rows) plus third-storey faded "Mail Pouch" sign on the windowless south wall; demi-lune transom enlarged, concealed flat roof lowered below the parapet. Rebuilt, rounds/stage-6.gltf == candidate.gltf, render.png regenerated from the north-east viewpoint (north sign + east facade) and viewed.
Status remains HELD pending independent re-judge; fixer did not judge.

## Judge reviews

# JUDGE — 100003667 The Golden Rule

Independent judge (did not sculpt). Evidence: Nomination Text with embedded photos in cache-wv6 (Photos PDF placeholder), README/FLAGS merged-footprint and anchor note, render-100003667.png, sculpt.py inspected. Pass bar: mean >=3.5, no category <3, footprint fit >=3.

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 2.5 | Three-storey main block plus south addition, but an extra two-storey west volume and sprawling base make a merged complex, not the 3-wide x 8-deep mercantile block. |
| Openings/bays | 3.0 | Paired arched upper windows and centre arched entrance on east; long sides carry 7 even arches per floor, not eight bays/paired rhythm, and painted-sign wall is blanked by panel. |
| Features | 2.5 | Bracketed cornice band and steps present; ochre corbeled cornice, stepped south parapet, demi-lune transom and golden soldier arches absent, sign is a huge blank accent slab. |
| Materials/color | 3.0 | Red brick and dark flat roof broadly correct; ochre/golden trim and frame south addition not distinguished. |
| Footprint fit | 2.0 | 862.2 m2 merged trace incl. addition and adjoining mass; vertex-mean anchor lies in concave notch OUTSIDE polygon, so placement/origin is wrong for the building proper. |

Final scores: 2.5/3.0/2.5/3.0/2.0 = 2.60
Verdict: HELD
Largest discrepancy: Merged footprint modelled wholesale with anchor outside the polygon, so model sprawls well beyond The Golden Rule itself.
Specific fix instructions:
- Re-anchor on pole of inaccessibility inside main block (coordinator decision) and remodel main 3x8-bay block + 1-storey frame south addition only; drop adjoining west mass.
- Restore eight-bay long-side rhythm with paired arched windows, demi-lune transom, ochre corbeled/bracketed cornice and stepped parapet.
- Replace blank sign slab with thin painted-sign panel in contrasting tone on documented north/south walls only; lettering not required.
- Regression/detail: openings regular but wrong count; silhouette parapet correct, signage currently a defect, no dormer/chimney evidence added.

footprintProblem: merged

## Re-judge — stage 5 (independent, did not sculpt/fix)
Verified candidate==rounds/stage-5.gltf and viewed render.png against nomination sheet. Re-anchor verified independently by point-in-polygon test on the footprint outline in sculpt.py: new anchor (-79.936799437, 39.023582962) is INSIDE the merged polygon, old vertex-mean (-79.93687344, 39.02350878) is outside. Fixes land in part: adjoining west mass dropped, 3-bay east front with paired arched windows and centre entrance, distinct 1-storey frame south addition, pale cornice band and thin sign panels with abstract bars. Regression/detail: sign panels read as pale blocky slabs obscuring the long-side rhythm, ochre/golden trim and demi-lune transom are token, and the dark roof planes read hip-like above the parapet. Footprint remains an 862.2 m2 merged trace; main-block-only modelling plus inside re-anchor is honest but fit is capped.
Final scores: 3.5/3.5/3.0/3.5/3.0 = 3.30
Verdict: HELD
Largest discrepancy: Painted-sign panels read as pale blocky slabs and the merged trace still exceeds the modelled main block plus addition.
footprintProblem: merged

## Re-judge — stage 6 (independent, did not sculpt/fix)
Verified candidate.gltf identical to rounds/stage-6.gltf (md5 match) and viewed the north-east render.png against the cache-wv6 nomination Text photos and README stage-6 note; anchor inside the polygon was verified in the prior round and is unchanged. The pale sign slabs are gone — signs are now dark faded panelized bands (north single-line band between 2nd/3rd floors clear of the paired arched windows; larger south sign plus third-storey faded sign on the windowless south wall, lettering not modelled), the demi-lune transom is enlarged, and the concealed flat roof now sits below the parapet instead of reading hip-like above it. Regression check: 3-wide x 8-deep main block, paired arched upper windows, centre arched entrance, pale cornice band and distinct frame south addition remain with no invented dormers/chimneys; however the north sign band is barely legible in the render (dark panel blends into the brick, lettering bars not discernible) and ochre/golden trim remains token, so features rise only to 3.5. The 862.2 m2 trace remains merged (addition plus adjoining mass); main-block-only modelling with the inside re-anchor is honest but footprint fit stays capped at 3.0, leaving the mean just short of the pass bar.
Final scores: 3.5/3.5/3.5/3.5/3.0 = 3.40
Verdict: HELD
Largest discrepancy: The rebuilt painted-sign band is barely legible in the render and the merged trace still exceeds the modelled main block plus addition.
footprintProblem: merged
