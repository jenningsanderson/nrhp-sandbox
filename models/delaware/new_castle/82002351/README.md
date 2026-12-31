---
nrhp_ref: '82002351'
name: Wilmington Trust Company Bank
state: delaware
county: new_castle
city: Newark
address: 82 E. Main St.
gers_id: 4f6878a0-b00d-4e33-ba2a-4263de2bfb55
overture_version: 1
status: held
lon: -75.750164
lat: 39.68357211818182
eave_height_m: 7.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002351.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002351.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002351
anchor:
  lon: -75.750164
  lat: 39.68357211818182
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c000000da311a9e03f052c06b9fe9807fd743406f67ba3203f052c045381c4c79d743408dae772403f052c06fff80bd78d74340c440d7be00f052c0ce91f01879d743407d7a6ccb00f052c0807edfbf79d74340accd5a6501f052c076cb69aa82d74340c3f2e7db02f052c01d6cfb6882d74340bd0402f802f052c0b6589b1084d743405881107f03f052c01661d4ff83d7434010a49c7903f052c0f22ecd6383d74340755204dd03f052c0583cf54883d74340da311a9e03f052c06b9fe9807fd74340
  bbox:
  - -75.7502358
  - 39.6833722
  - -75.7500455
  - 39.6837178
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002351 — Wilmington Trust Company Bank

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held pending independent judge.

## Evidence

Text Sec.7: one-story rectangular brick, cast cement/concrete Neo-Classical facade imitative of granite, yellow brick stretcher side/rear, south facade three bays with colossal Corinthian pilasters supporting dentiled entablature, two double-tier 24/24 windows with circular fanlights, side round-arched fanlight windows with keystones, central glass double door with architrave/bracketed cornice. Photo p.1 viewed: tall arched windows, parapet, pilasters.

## Match decision

REASSIGNED: top candidates ddca5fa7 'Green Mansion' (94-96 E. Main, separate NRHP 83001395) and its merged Hyatt footprint are rejected. Chosen footprint 4f6878a0 v1 named 'M&T Bank' (M&T acquired Wilmington Trust; bank still operates there), north side of E. Main west of Green Mansion at 82 E. Main, 12.5 m south frontage with long rear extension. Not in matcher top-5 because NRHP point sits ~45 m east. Identity confident on name succession+address order+form.
Chosen GERS 4f6878a0-b00d-4e33-ba2a-4263de2bfb55 v1, score None, dist None m,
area None m2, Overture name 'M&T Bank', height None.
NRHP point [-75.74958067099999, 39.68342117000003] (never the anchor). Anchor = footprint ring
vertex-mean (-75.750164, 39.68357211818182), unverified. No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stone), trim bands, cornices,
   buttresses/dormers/chimneys as documented; lettering not modelled.

Heights: eave 7.6 m, total 8.4 m, from nomination story
count and photo proportions. Unseen elevations follow documented bay rhythm;
inferred elements are labelled in sculpt.py.

## Stage-5 fix (NF18)
Material contrast restored: wall is now yellow brick (brick texture, [0.72,0.58,0.34]) for side/rear walls and the rear extension; cast-cement stone (trim) kept on the south facade only, with pilasters/entablature/parapet as before. Render-checked from SW/NE; candidate = rounds/stage-5.gltf.

## Judge reviews

# Judge review — 82002351 (NJ19, separate critical judge)

Final scores: 3.5/3.5/3.5/3.0/3.5 = 3.4
Verdict: HELD
Largest discrepancy: Yellow-brick side/rear walls and rear extension are modelled in the same pale stone as the Neo-Classical facade, flattening the documented material contrast.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps; pass mean>=3.5, none<3, footprint>=3). Judged against nomination text/photos in cache-NC19 and a fresh render of candidate.gltf; wall colour assessed from the embedded texture/palette (wall material carries baseColorTexture, no baseColorFactor).

Identity: confident despite reassignment — chosen footprint is named 'M&T Bank' (successor to Wilmington Trust) on the north side of E. Main at 82 E. Main with 12.5 m frontage; 'Green Mansion'/Hyatt candidates correctly rejected as a separate NRHP property.
Massing/roof 3.5: one-story parapeted front block with dentiled entablature and a lower long rear extension match the south-front photo and footprint; front block depth is generous.
Openings/bays 3.5: three south bays with two tall double-tier arched windows, central door with arched opening above, round-arched side windows; 24/24 lights and fanlight detail simplified.
Features 3.5: four colossal pilasters, entablature and base bands, entry steps; no Corinthian capitals, dentils, keystones or bracketed door cornice.
Materials/color 3.0: pale stone texture mean RGB ~(189,180,162) suits the cast-cement granite-imitative facade, but the same stone texture covers side/rear walls the text specifies as yellow brick stretcher bond; dark accent glass is right.
Footprint fit 3.5: front wall flush with the footprint's south edge and width matches; rear extension is inset from the footprint's west side and spills slightly east (plan overlay checked).
Regression/regularity: bay rhythm regular; no invented silhouette elements.

## Re-judge — stage 5 (NR16, separate judge, did not sculpt/fix)

Re-judge scores: 3.5/3.5/3.5/4.0/2.5 = 3.4
Verdict: HELD
Largest discrepancy: Rectangular rear extension (u -3.5..6, v -7..15) spills outside the tapering footprint at its north end, where the footprint steps west to u~-1 at v~10.5 while the model east wall continues at u=6 to v=15.
footprintProblem: too-big

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps; pass mean>=3.5, none<3, footprint>=3). Candidate verified identical to rounds/stage-5.gltf, freshly rendered and compared with nomination text/photos in cache-NC19; wall colour from embedded texture/palette, not the flat render's beige.
Identity: confident despite reassignment — 'M&T Bank' (successor to Wilmington Trust) on the north side of E. Main at 82 E. Main, 12.5 m frontage; 'Green Mansion'/Hyatt candidates correctly rejected as a separate NRHP property.
Stage-5 fix verified: material contrast restored — yellow-brick side/rear walls and rear extension, cast-cement stone kept on the south facade with pilasters/entablature/parapet; prior largest discrepancy resolved. The footprint spill below was understated in the prior review ('spills slightly east') and is scored on this plan overlay.
Massing/roof 3.5: one-story parapeted front block with dentiled entablature and lower long rear extension match photo/footprint; front block depth generous.
Openings/bays 3.5: three south bays, two tall double-tier arched windows, central door with arched opening above, round-arched side windows; 24/24 lights/fanlights simplified.
Features 3.5: four colossal pilasters, entablature/base bands, entry steps; no Corinthian capitals, dentils, keystones or bracketed door cornice.
Materials/color 4.0: palette — yellow-brick wall texture mean RGB ~(178,141,83) with WALL [0.72,0.58,0.34], pale stone trim [0.88,0.83,0.72] on facade/pilasters/entablature, roof [0.40,0.38,0.35], dark accent glass [0.16,0.20,0.26]; documented stone-vs-yellow-brick contrast now reads.
Footprint fit 2.5: plan overlay — front wall flush with footprint south edge and width matches, but the rear extension rectangle ignores the footprint's east-edge taper/step: north of v~10.5 its eastern ~half lies outside the footprint (max ground-vertex excursion ~3.7 m), while the footprint's north-west lobe is left unfilled. Reshape/shorten the extension to the taper in a stage-6 fix.
Regression/regularity: bay rhythm regular, no invented silhouette elements; materials change introduced no geometry regression.
