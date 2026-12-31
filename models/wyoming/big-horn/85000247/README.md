---
nrhp_ref: '85000247'
name: Lower Shell School House
state: wyoming
county: Big Horn
city: Greybull
address: U.S. 14
gers_id: 04fbf176-d465-4e56-bc5c-4c23b08f15e0
status: held
lon: -107.9348974
lat: 44.521279
eave_height_m: 4.3
total_height_m: 8.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000247.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000247.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000247
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; footprint length +55% vs nomination dimension, unresolved
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -107.9348974
  lat: 44.521279
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 1
  footprint_wkb_hex: 01030000000100000005000000f3e84658d4fb5ac0971de21fb6424640ed287398d4fb5ac0db27918ebc424640d425885fd6fb5ac0dbf97e6abc424640dae55b1fd6fb5ac097efcffbb5424640f3e84658d4fb5ac0971de21fb6424640
  bbox:
  - -107.9349593
  - 44.5211787
  - -107.9348355
  - 44.5213793
publishable: false
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; footprint length +55% vs nomination dimension, unresolved
---

# 85000247 - Lower Shell School House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate; no stage-4, judge gate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **HELD at stage 3; stage 5 PENDING-REJUDGE**. Nomination
Text+Photos PDFs fetched cache-first sequentially from NPS pdfhost (all 200,
no 429), Section 7 read, photos viewed; Mapillary not needed.

## Evidence (nomination Section 7 read; photos viewed)

- Section 7: one-story rectangular sandstone school (1903), north-south axis, three 1/1 double-hung windows on east and west walls; ashlar sandstone primary facade in regular courses, rock-faced sandstone random courses elsewhere, 18-in walls, rock-faced lintels/sills; cement stoop; central double door (five panels each) with stationary transom, 1903 datestone over transom; prominent frame bell tower intersecting hipped roof above front door, hipped tower roof, bell removed; one room, 11'8" ceiling; cedar shingles + rebuilt chimney + added rear door (1980 restoration). Nomination dimensions approx. 24' x 46'.
- Photos viewed: side elevation (3 windows in rear two-thirds, bell tower at front/south end, rear chimney, mountains east) and rear three-quarter (rear door, chimney, side windows). Front = south end inferred from bell/entry vs rear chimney/door.

## Match decision

Top candidate `04fbf176` accepted on identity: polygon-overlap 1.00 of footprint, score 34.9, centroid (-107.9348974, 44.521279) at the school's published coordinates; second candidate `66a1ed03` (7.7x5.7 m, 22 m east) is a small outbuilding-scale footprint, rejected. **Footprint-fit evidence for coordinator (footprintProblem): footprint is 8.62 x 21.73 m (188.8 m2) vs nomination approx. 24x46 ft = 7.3x14.0 m (102 m2) — length +55%. Side-photo proportions (3 windows occupying rear two-thirds, long blank front stretch) are more consistent with the longer footprint than with 14 m, so the nomination dimension may be erroneous, but this is unresolved. Modelled to the footprint (Overture roots/size) with windows placed as photographed; if the judge/coordinator prefers nomination dimensions, the model must shrink inside the outline and footprint fit will drop.** Anchor unverified.

## Stages

1. Massing: stone block to footprint, hipped cedar roof, frame bell tower with open belfry + pyramid cap, rear chimney.
2. Openings/features: central double door + transom + 1903 datestone, cement stoop, 3 windows/side with stone lintels/sills, rear door.
3. Materials/refinement: stone coursing lines, footing/plinth, tower siding/rail. Candidate = stage 5, PENDING-REJUDGE.

## Stage 5 judge fix (pending re-judge)

Footprint conflict resolved per judge fix 1 fallback: 21.7 m outline uncorroborated in cache and contradicted by photo proportions, so model REBUILT at nomination 7.3x14.0 m centred inside outline, footprint-fit penalty recorded honestly (model no longer fills footprint). Three side windows redistributed to photographed even rhythm; bell tower lowered/narrowed, steep small cap 8.1 m (~1.5 m above 6.6 m ridge), belfry boarded/louvered (bell absent); chimney slimmed; ashlar-regular front coursing vs random rock-faced side/rear coursing, lines softened. Regression check: 1/1 windows regular, lintels/sills kept.

## Palette / heights

Buff-brown sandstone, weathered cedar-shingle roof, dark glazing. Eave 4.3 m, ridge 6.6 m, bell-tower cap 8.1 m. Plan 7.3x14.0 m nomination dimensions inside 8.62x21.73 m outline.

## Gaps

- Footprint vs nomination dimension conflict above — the largest uncertainty.
- Front compass (south) inferred, not stated; bell absent as documented.

## Judge reviews

# Judge — 85000247 Lower Shell School House (stage 3)

Independent judge, not the sculptor. Judged against nomination Section 7
(one-story rectangular sandstone school, approx. 24×46 ft, north-south axis,
three 1/1 double-hung windows on east and west walls, ashlar primary facade
in regular courses vs rock-faced random courses elsewhere, central double
door with transom and 1903 datestone, cement stoop, frame bell tower
intersecting hipped roof above front door, cedar shingles, rebuilt chimney,
added rear door) and photos ph-1/ph-3/ph-5. Triangulation/panel seams in
renders discounted as render artifacts, not geometry. Pass bar: mean ≥3.5,
no category <3, footprint ≥3.

| Category | Score |
|---|---|
| Massing | 2.5 |
| Openings | 3.0 |
| Features | 3.0 |
| Materials | 3.5 |
| Footprint | 2.0 |
| **Mean** | **2.8** |

Verdict: HELD

Identity flag: FOOTPRINT CONFLICT — modelled outline is 8.62×21.73 m vs
nomination approx. 24×46 ft (7.3×14.0 m): length +55%, width +18%. Location
matches, but the outline contradicts both the stated dimensions and the
photo proportions (ph-3 side elevation is roughly 1.9:1 length:width, the
model 2.5:1). Possible merged/inflated ML outline or wrong building;
anchor unverified, front compass (south) inferred.

## Largest discrepancy

The building is far too long. Because the model is stretched to the
21.7 m outline, the three side windows cluster in the rear half with a
~9.5 m blank front stretch, whereas ph-3 shows three evenly spaced windows
occupying the middle/rear with only a modest blank bay before the bell
tower. Every proportion downstream — roof ridge length, tower-to-chimney
distance, window rhythm — inherits this error. This must be resolved
(verify outline against imagery/latest Overture, or shrink inside it to
nomination dimensions) before detail fixes matter.

Other findings: bell tower is present and correctly placed over the entry,
but too tall (cap 9.6 m, ~2.5 m above ridge; photo cap sits ~1.5 m above
ridge) with an over-broad flat pyramid cap and an open railed belfry where
the photo shows a boarded/louvered frame shaft. Rear chimney is oversized
and squat-capped vs the small stone stack in ph-5. Door/transom/datstone/
stoop and rear door are correct in kind. Sandstone/cedar palette is good,
but coursing lines are uniformly regular on all walls — Section 7's
ashlar-regular front vs rock-faced-random sides distinction is not made.

## Fixes

1. Resolve the footprint conflict first: verify the 21.7 m outline; if it
   cannot be corroborated, rebuild at nomination 7.3×14.0 m inside it and
   record the footprint-fit penalty honestly.
2. Redistribute the three side windows to the photographed even rhythm
   once length is settled; keep 1/1 division and rock-faced lintels/sills.
3. Lower and narrow the bell tower, steepen/shrink its hipped cap, and
   board/louver the belfry shaft as photographed (bell absent).
4. Slim the rear chimney and differentiate front ashlar coursing from
   random rock-faced side walls; soften the uniform coursing lines.

## Re-judge (stage 5)

Independent judge, not the sculptor/fixer. Judged against nomination Section 7, cached photos ph-1/ph-3/ph-5, README/JUDGE evidence, `render.png`, and `sculpt.py` (X-diagonals/shards across side windows and walls are render triangulation of regular rectangular openings, discounted; coursing lines, tower, chimney and window positions are real geometry). Verified `candidate.gltf` is byte-identical to `rounds/stage-5.gltf` (sha256 c7467f50...).

Identity flag: **provisional** — location/name match accepted, but the 8.62x21.73 m outline contradicts nomination approx. 24x46 ft (7.3x14.0 m) and photo proportions; model now sits inside the outline, anchor unverified, front compass inferred. This uncertainty is flagged separately and alone prevents a clean pass.

| Category | Score |
|---|---:|
| Massing | 3.5 |
| Openings | 3.5 |
| Features | 3.0 |
| Materials | 3.5 |
| Footprint | 2.5 |
| Mean | 3.2 |

Verdict: HELD

Pass-bar assessment: mean 3.2 < 3.5 and footprint 2.5 < 3, so fails on both counts (no other category <3). Ship with quality noted; iterate.

## Largest remaining discrepancy

Footprint fit: by rebuilding at nomination dimensions centred inside an uncorroborated 21.7 m outline, the model no longer fills its GERS footprint, so on the map it will sit as a smaller school inside a much longer outline with unexplained empty ends. Proportions are now photo-like, but the underlying identity/footprint conflict is unresolved, not solved. Secondarily, the bell tower still reads as a broad flat pyramid cap on a louvered box intersecting the hip awkwardly at the front corner; cached ph-1 shows a smaller, steeper cap over a more open/boarded belfry shaft, and the slimmed chimney is now a tall thin stack with an oversized cap slab.

Stage-3 comparison / prior fixes: **improved, not regressed** (stage-3 mean 2.8 -> 3.2; massing/footprint logic improved, footprint score remains below bar by design). Fix 1 (resolve outline or rebuild inside it with penalty recorded) addressed via the fallback, penalty honestly retained. Fix 2 (three side windows, even rhythm, 1/1, lintels/sills) addressed. Fix 3 (lower/narrow tower, steepen cap, board/louver belfry) partly addressed: height ~1.5 m above ridge is right, cap/shaft form still crude. Fix 4 (slim chimney; ashlar-regular front vs random rock-faced sides; soften coursing) partly addressed: coursing differentiated in code, but render lines remain uniformly conspicuous and chimney cap is wrong.

Regression/detail check: side windows are regular and evenly spaced, no overlapping/irregular openings; door/transom/datstone/stoop and rear door retained. Silhouette check: hipped roof and tower-over-entry are correct in kind; no invented dormers/signage; chimney and tower cap are the silhouette errors. Added coursing complexity is evidenced but over-regular in render.

Concrete next fixes if HELD: (1) corroborate the true plan against imagery/latest Overture and either re-match to a correct footprint or document the outline as erroneous in the index — do not leave model-inside-outline as the final state; (2) remodel tower shaft/cap to ph-1 proportions (narrower shaft, smaller steeper cap, boarded lower/open upper belfry as documented for the chosen date, bell absent only if evidenced); (3) reduce chimney height/cap to the small stone stack in ph-5; (4) soften side coursing contrast so rock-faced random work does not read as ruled lines.
