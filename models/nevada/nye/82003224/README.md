---
nrhp_ref: 82003224
name: Butler, Jim, Mining Company Stone Row Houses
state: nevada
county: nye
city: Tonopah
address: 314 Everett Ave.
gers_id: 188497fd-d422-4567-9ad9-ff03dc718fc7
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -117.23095766666665
lat: 38.066394583333334
eave_height_m: 3.5
total_height_m: 5.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003224.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003224.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003224
anchor:
  lon: -117.23095766666665
  lat: 38.066394583333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000b846ba55c64e5dc04767aa7180084340cf6b47ccc74e5dc05299620e8208434099df1fa5c84e5dc089cc012780084340db44775ac84e5dc0fab5f5d37f084340b1ab240dc94e5dc07e3e25427e084340582140e1c74e5dc06d63a2f77c084340b846ba55c64e5dc04767aa7180084340
  bbox:
  - -117.2310212
  - 38.0663137
  - -117.2308554
  - 38.066469
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 8754762b-96cc-4d57-ab88-595eb260a047
  judge_agent: 0036c14d-0122-48da-8d2f-4c7049ec742b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003224 — Butler, Jim, Mining Company Stone Row Houses

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1904 two single-story independent stone duplex row houses, square plan, four rooms divided by party wall, frame door on Everett elevations, paired symmetrical openings, pyramidal roofs with flat deck, cornice moulding, transoms over doors; east cottage frame addition doubling it, west cottage vacant (1980 west-cottage photo viewed). Matched footprint modelled as one cottage unit; second cottage/addition flagged not separately modelled.

## Match decision

Nearest 23.5 m assumptive, 125 m2 irregular; Humbug Flats 749 m2 rejected as merged complex.
Anchor = footprint ring vertex-mean (-117.23095766666665, 38.066394583333334),
never the NRHP point [-117.23058980399998, 38.06639428500006]. Footprint 125.0 m2,
dist 23.5 m, score 16.5, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure/site candidates not sculpted;
Frame Cottage/Gregovich held no-model, see tranche report).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination description and photos.
3. Materials/refinement: palette/texture (stone), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.5 m, total 5.7 m. One story truncated pyramid; heights inferred.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

Stage 5 fix round (independent re-judge pending; status remains held, no new scores claimed): both independent stone duplex row houses modelled side by side within the partial trace (each: pyramidal flat-deck roof with seated deck rail, cornice band, party-wall paired doors with transoms, paired dark windows) plus the east cottage's frame addition as a lower shed-roof rear volume; placement inside the 125 m2 partial footprint is inferred and the assumptive-partial flag remains. Regression vs stage 3: openings remain regular/rectangular and evenly spaced, no irregular or overlapping openings added; silhouette details checked against nomination text/photos as noted; no complexity added without evidence beyond the judge's fix instructions.

## Judge reviews

# Judge review — 82003224 Butler, Jim, Mining Company Stone Row Houses

Independent judge (did not sculpt this model), Nevada Nye tranche2-4a/4b,
stage-3 candidate. Evidence: README evidence/match record, nomination
Section 7/survey text and photos in cache-tranche2-4a, depth-buffer renders of
candidate.gltf from two azimuths (pipeline painter-sort occlusion not
scored), and sculpt.py WALL/ROOF/TEXTURE palette (renderer ignores wall
texture colour, so materials scored from palette/texture, not tan render).
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3/4/2/4/2 = 3.00
Verdict: HELD
Largest discrepancy: Only one of the two independent stone duplex row houses is modelled (second cottage and east frame addition missing), so the paired-cottage identity is lost.
footprintProblem: assumptive-partial

## Assessment
Single unit's pyramidal flat-deck roof, stone palette and paired doors are correct.

## Regression / detail checks
First judged round (stage 3, no prior judged version): window/opening
regularity checked — regular rectangular sash/bays, no irregular
overlapping openings introduced. Silhouette details (dormers, chimneys,
porch/turret/dome/signage as applicable) checked against nomination
text/photos; discrepancies are in Largest discrepancy / fix instructions,
not renderer occlusion.

## Fix instructions
Add second cottage unit (and flag/model east frame addition) or record partial-model status in index; keep party-wall duplex doors/transoms.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)

Independent re-judge of the HELD stage-5 fix. Compared depth-buffer renders
of stage-5 (candidate.gltf, hash-identical) from two azimuths against
stage-3, the nomination/survey physical description and photo in cache-tranche2-4a,
README evidence/match record, and sculpt.py WALL/ROOF/TEXTURE palette
(materials scored from palette/texture, not render wall tone). Category
order: massing/roof, openings/bays, features, materials/color, footprint
fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 3/4/3/4/2 = 3.20
Verdict: HELD
Largest discrepancy: Squeezed into 125m2 partial trace, placement inferred.
footprintProblem: too-small

Assessment: Both duplex cottages + east addition now, paired doors/transoms/windows, flat-deck pyramids.
Regression/detail check vs stage-3: openings remain regular/rectangular and
evenly spaced with no irregular or overlapping openings introduced by the
fix; silhouette details (dormers, chimneys, porch/turret/dome/signage as
applicable) checked against nomination text/photo, with remaining gaps in
Largest discrepancy above; no complexity added without evidence beyond the
stage-3 fix instructions.
