---
nrhp_ref: 82003220
name: Brann Boardinghouse
state: nevada
county: nye
city: Tonopah
address: Bryan St.
gers_id: d58b5ce9-0de6-422e-b2cf-a9079d7d3a1d
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -117.23360948333334
lat: 38.06377619166667
eave_height_m: 6.6
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003220.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003220.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003220
anchor:
  lon: -117.23360948333334
  lat: 38.06377619166667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000025242df0f04e5dc0ae9b525e2b084340fbb8ecc6f14e5dc04888f2052d08434037d19d16f24e5dc049a297512c0843401f300f99f24e5dc0c5611f532d0843406bad799ff44e5dc008e753c72a084340c53d963ef44e5dc0794611082a0843408f9a6505f54e5dc03843160e290843404d66bcadf44e5dc0df59716028084340d0a0fc38f54e5dc05df11eb127084340b91caf40f44e5dc0d5e539c725084340bf55e8cdf24e5dc015fda1992708434072fdbb3ef34e5dc0bc0dc5782808434025242df0f04e5dc0ae9b525e2b084340
  bbox:
  - -117.2337172
  - 38.0636529
  - -117.2334557
  - 38.0638832
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 8754762b-96cc-4d57-ab88-595eb260a047
  judge_agent: 0036c14d-0122-48da-8d2f-4c7049ec742b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003220 — Brann Boardinghouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1906 two-and-a-half-story wood-frame boardinghouse, symmetrical plan/massing, horizontal shiplap, hipped asphalt roof, four centrally located tall gabled dormers with shiplap sides and 1/1 windows, north main facade symmetrical about two doorways (one per level), two-story full-width porch on four routed posts, balcony with slightly hipped roof and wooden balustrade, moulded cornices, boxed eave, 18 rooms.

## Match decision

Nearest actual footprint d58b5ce9 22.3 m assumptive (higher-scored candidates are 430+ m road-name artefacts, rejected), 261 m2 irregular outline.
Anchor = footprint ring vertex-mean (-117.23360948333334, 38.06377619166667),
never the NRHP point [-117.23320434799996, 38.06385386000005]. Footprint 261.2 m2,
dist 22.3 m, score 17.7, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure/site candidates not sculpted;
Frame Cottage/Gregovich held no-model, see tranche report).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination description and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 6.6 m, total 9.4 m. 2.5 stories + dormers; heights inferred, no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

Stage 5 fix round (independent re-judge pending; status remains held, no new scores claimed): two-story full-width porch opened up (enclosing walls removed): ground and balcony decks, four routed posts per level with capitals, balcony balustrade front and sides, hipped porch roof with entablature band, stacked central doorways and entry steps; four gabled dormers enlarged with tall 1/1 sash. Regression vs stage 3: openings remain regular/rectangular and evenly spaced, no irregular or overlapping openings added; silhouette details checked against nomination text/photos as noted; no complexity added without evidence beyond the judge's fix instructions.

## Judge reviews

# Judge review — 82003220 Brann Boardinghouse

Independent judge (did not sculpt this model), Nevada Nye tranche2-4a/4b,
stage-3 candidate. Evidence: README evidence/match record, nomination
Section 7/survey text and photos in cache-tranche2-4a, depth-buffer renders of
candidate.gltf from two azimuths (pipeline painter-sort occlusion not
scored), and sculpt.py WALL/ROOF/TEXTURE palette (renderer ignores wall
texture colour, so materials scored from palette/texture, not tan render).
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3/3/2/3/3 = 2.80
Verdict: HELD
Largest discrepancy: Two-story full-width porch on four routed posts with balcony/hipped roof/balustrade is essentially absent (blank facade with a rail line); four gabled dormers are undersized.
footprintProblem: assumptive

## Assessment
2.5-story hipped massing and shiplap/clapboard palette correct; porch is the identity feature missing.

## Regression / detail checks
First judged round (stage 3, no prior judged version): window/opening
regularity checked — regular rectangular sash/bays, no irregular
overlapping openings introduced. Silhouette details (dormers, chimneys,
porch/turret/dome/signage as applicable) checked against nomination
text/photos; discrepancies are in Largest discrepancy / fix instructions,
not renderer occlusion.

## Fix instructions
Build porch posts, balcony deck/rail and its hipped roof, enlarge four dormers with 1/1 sash, show two stacked doorways.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)

Independent re-judge of the HELD stage-5 fix. Compared depth-buffer renders
of stage-5 (candidate.gltf, hash-identical) from two azimuths against
stage-3, the nomination/survey physical description and photo in cache-tranche2-4a,
README evidence/match record, and sculpt.py WALL/ROOF/TEXTURE palette
(materials scored from palette/texture, not render wall tone). Category
order: massing/roof, openings/bays, features, materials/color, footprint
fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Porch posts/balustrade remain faint against the facade and the assumptive irregular 261 m2 trace is unverified.
footprintProblem: unsure-match

Assessment: Two-story full-width porch now open with decks, four posts per level, balcony balustrade, hipped porch roof, stacked central doorways and four enlarged gabled dormers with tall sash.
Regression/detail check vs stage-3: openings remain regular/rectangular and
evenly spaced with no irregular or overlapping openings introduced by the
fix; silhouette details (dormers, chimneys, porch/turret/dome/signage as
applicable) checked against nomination text/photo, with remaining gaps in
Largest discrepancy above; no complexity added without evidence beyond the
stage-3 fix instructions.
