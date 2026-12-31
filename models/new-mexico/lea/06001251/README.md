---
nrhp_ref: '06001251'
name: Lea Theater
state: new-mexico
county: lea
city: Lovington
address: 106 E. Central St.
gers_id: 4e9b0ade-e581-41fd-a5e9-aabf596fd8c1
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
lon: -103.3488755
lat: 32.9497477875
eave_height_m: 7.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06001251.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06001251.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06001251
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 15cf118c-2399-4971-a84a-f09f8c7a614b
  judge_agent: c53bdb1c-4caf-42f4-aaa5-430c03bf9b9b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -103.3488755
  lat: 32.9497477875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000007da7131a52d659c05c3eed4b91794040be688f1752d659c0c0594a9693794040bdbbdfb254d659c091d5ad9e937940402db6a4fe55d659c0f610e8a793794040fe31080756d659c040170d198f7940401691178854d659c0045b80118f794040821c943053d659c0c99ef3098f7940409a5e622c53d659c06e7bcc51917940407da7131a52d659c05c3eed4b91794040
  bbox:
  - -103.3490007
  - 32.9496777
  - -103.3487605
  - 32.9498186
publishable: false
---

# 06001251 — Lea Theater

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Status held awaiting
independent judge; no judge scores claimed. Index/county README are the
coordinator's; not touched here.

## Evidence (Section 7 read; photos viewed where digitized)

1948 Art Deco/Modernistic two-story brick/tile theater, shed roof masked by stepped parapet with brick coping, blonde-brick upper facade, vertical molding + blue terracotta stars, vertical neon sign dividing grouped 3-light projection-room windows, triangular marquee over recessed tiled entry, rounded ticket booth, paired doors, poster cases/glass block, 50x100ft auditorium. Photos 1-2 viewed.

Nomination PDFs cache-first in tranche cache-nm1 (previous attempt's cache
reused; no new NPS fetch needed). Mapillary not used.

## Match decision

Chosen GERS `4e9b0ade-e581-41fd-a5e9-aabf596fd8c1` v1, score 90.0,
dist 0.0 m, area 292.3 m², Overture name
None, evidence ['point-in-footprint', 'dist 0.0m']. Score 90 point-in-footprint; footprint 22.4x15.6m is wider/shallower than 50x100ft auditorium: merged with neighbours and truncated rear; modelled 15.2m-wide theater block centred in footprint. Anchor vertex-mean.
Anchor = footprint ring vertex-mean (-103.3488755, 32.9497477875), never the
NRHP point (-103.34884972099997, 32.94973509600004).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof form as documented (u axis
   0°; see sculpt.py Stage 1).
2. Openings/features: doors/windows/bays per Section 7/photos (Stage 2).
3. Refinement: bands/parapets/porch/canopy/chimneys/steps/signage forms as
   documented; lettering not modelled (Stage 3).

Heights eave 7.4 m / total 9.2 m from nomination form,
photo proportion and Overture height None. Footprint problem:
merged-neighbours; rear truncated vs 100ft auditorium. Gaps/inference are flagged in held_reason and evidence above;
unseen elevations follow the documented rhythm.

## Stage 5 fix round (2026-12-30, HELD mean per JUDGE.md; no new scores)

Largest discrepancy addressed: Triangular marquee prism with fascia, perpendicular blade sign, poster cases flanking recessed entry, grouped projection windows with center light, blue-star discs, parapet coping band. Auditorium depth remains footprint-limited (merged).
Regression check vs stage 3: window regularity/bay rhythm preserved or
regularized (no irregular/overlapping openings added); silhouette identity
feature rebuilt at proper scale per Section 7/photos; FOOTPRINTS and anchor
unchanged. `rounds/stage-5.gltf` = no-argument `candidate.gltf` (verified
identical). Verdict remains HELD pending independent re-judge; no new scores
claimed here.

## Stage 6 fix round (2026-12-30, second fix; HELD per stage-5 re-judge in JUDGE.md; no new scores)

Largest discrepancy addressed: Square footprint cannot gain the 50x100ft depth, so auditorium mass is made to read inside it: stepped side parapets rising to a taller rear parapet, regular high side windows and rear openings/exits (side/rear walls were blank), roof vent; blue banding reduced (whole-building blue band deleted, front band now pale trim; blue kept on marquee fascia, blade sign and terracotta star discs); vertical facade molding strips added.
Systemic material fix: wall colour is now carried as explicit glTF
`baseColorFactor` (evidence WALL colour) with a light material texture via
`write_model(stage=6, texture_from_stage=6, wall_color_from_stage=6)`, so
walls no longer render beige in texture-blind renderers; roof/trim/accent
materials already carried baseColorFactor and were re-verified.
Regression check vs stage 5: window regularity/bay rhythm preserved or
regularized (no irregular/overlapping openings added); FOOTPRINTS, anchor
and GERS unchanged. `rounds/stage-6.gltf` = no-argument `candidate.gltf`
(verified byte-identical). Verdict remains HELD pending independent
re-judge; no new scores claimed here.

## Judge reviews

# Judge — 06001251 Lea Theater (lea)

Independent judge (did not sculpt this model). Rendered candidate.gltf in two
opposite isometric z-buffer views (judge-nm1/06001251-render2.jpg, sheet
06001251-sheet2.jpg) and compared against nomination Section 7 text and
Photos PDF pages actually viewed (or not-digitized placeholder where noted).
Wall material judged from embedded texture colour, not the pipeline
renderer's default tan. Pass bar: mean>=3.5, no category<3, footprint>=3.
Categories: massing/roof, openings/bays, features, materials/color,
footprint fit.

Final scores: 2.5/2.5/2.5/3.5/2.0 = 2.6
Verdict: HELD
Largest discrepancy: Footprint is merged/truncated: square block instead of 50x100ft auditorium depth
footprintProblem: merged

## Critique

Stepped parapet hint, vertical sign, grouped projection windows, marquee and rounded ticket booth are present and blonde-brick tone is right. But marquee is a flat blue slab not triangular, sign reads as a blue cross, recessed tiled entry/poster cases/glass block are obscured, blue terracotta stars absent. Footprint wider/shallower than nomination = merged.

Regression/detail check: window regularity, bay rhythm and silhouette
details (portico/pediment, parapet, tower/spire, dormers, chimneys,
signage/ornament) were checked explicitly against the photos/text above;
defects named there are the fix-round targets, in largest-discrepancy order.

## Re-judge (stage 5)

Independent re-judge (did not sculpt or fix this model). Rendered
rounds/stage-5.gltf in two opposite isometric z-buffer views
(judge-nm1-re/06001251-s5a.jpg, 06001251-s5b.jpg; sheet in judge-nm1-re/)
with stage-3 view 06001251-s3a.jpg for regression, and compared against
nomination Section 7 text and Photos PDF pages viewed (or
not-digitized placeholder where noted). Wall material judged from
embedded texture colour. Pass bar: mean>=3.5, no category<3,
footprint>=3. Categories: massing/roof, openings/bays, features,
materials/color, footprint fit.

Re-judge scores: 3.0/3.0/3.5/3.5/2.0 = 3.0
Verdict: HELD
Largest discrepancy: Square merged footprint still cannot hold the 50x100ft auditorium depth
footprintProblem: merged

### Re-judge critique

Triangular marquee, perpendicular blade sign, poster cases, recessed entry, grouped projection windows and blonde-brick/blue accents now read versus stage 3's flat slab/blue cross. Regression: blue banding is over-applied and side/rear walls are blank; footprint remains wider/shallower than nomination, capping footprint fit.

## Re-judge (stage 6)
Triangular marquee, blade sign, poster cases, recessed entry and grouped windows read; blue banding reduced and side/rear openings added without irregular rhythm. Square merged footprint still cannot hold the 50x100ft auditorium depth and side walls stay largely blank.
Re-judge scores: 3/3/3.5/3.5/2 = 3.0
Verdict: HELD
Largest discrepancy: Square merged footprint cannot hold 50x100ft auditorium depth
footprintProblem: merged
