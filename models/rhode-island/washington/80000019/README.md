---
nrhp_ref: '80000019'
name: Flying Horse Carousel
state: rhode-island
county: Washington
city: Westerly
address: Bay St.
gers_id: 6e653b61-900d-455f-8b72-41f877e7e9c0
overture_version: 3
status: finished
held_reason: null
lon: -71.8581706
lat: 41.309117058333335
eave_height_m: 3.35
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000019.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000019.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000019
sculpt: sculpt.py
anchor:
  lon: -71.8581706
  lat: 41.309117058333335
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000da67df26edf651c0c39904148fa744400aef1758ecf651c0284b08b18ea74440bdf84784ebf651c06968a8f68ea74440e7a8a3e3eaf651c028bb99d18fa74440c3e9c9a1eaf651c045a0fa0791a74440bd12edcfeaf651c03201bf4692a74440e749e361ebf651c00ec97f3793a74440b7c2aa30ecf651c0a9177c9a93a7444004b97a04edf651c0fcb9b25593a74440da081fa5edf651c0a9a7ea7992a74440fdc7f8e6edf651c08cc2894391a74440039fd5b8edf651c09f61c50490a74440da67df26edf651c0c39904148fa74440
  bbox:
  - -71.8582704
  - 41.3090421
  - -71.8580708
  - 41.309192
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.0
  - 3.0
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: 26ede3a7-b6a4-4a53-a66f-be93219a1f87
  judge_agent: e8814abe-073c-426b-b15c-bb38d17e31d8
  fix_agent: 92c236c4-d673-4d09-aa4e-312005c4aee2
  rejudge_agent: 6f9d8e88-916b-452d-ace8-37d5c0d03d92
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000019 — Flying Horse Carousel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified exit 0 with `~/.local/bin/uv run python sculpt.py`
on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` (`render.png`,
cache render-80000019.png) and compared with nomination photos.
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- c.1876 Dare carousel at Watch Hill: twenty wooden horses two abreast suspended by chains from wooden sweeps, sheltered by a decagonal hip-roofed pavilion with cobblestone piers; asphalt-shingle roof, low picket fence on two-foot cinderblock base partially enclosing spaces between piers.
- Match-boarded central housing (white, stencil patterns) conceals motor; scalloped wooden canopy edging; concrete floor. Photo 1 viewed: stone piers, broad hip roof, picket fence, entrance arch/signage (lettering not modelled).

## Match decision

Candidate 6e653b61 'Watch Hill Carousel' score 133.8, point-in-footprint, polygon-overlap 1.00, name-sim 0.55, area ~205 m2 decagon. Confident match; still held awaiting independent judge per tranche instruction (status held, no score claimed).
Chosen GERS 6e653b61-900d-455f-8b72-41f877e7e9c0 (Overture version 3, area 208.9 m2,
height 4.244632244110107, sources ['OpenStreetMap', 'Microsoft ML Buildings']).
Anchor = footprint ring vertex-mean (-71.8581706, 41.309117058333335), never the NRHP
point (-71.85816716237476, 41.30911647326729). Candidates/matches from
rhode-island-matches.json + overture-ri-candidates.json (Overture 2026-12-16.0);
Block Island refs re-fetched same release (see match decision). Mapillary
panorama search checked where identity was in doubt; results in match
decision, no Mapillary imagery used, no attribution owed.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; eave 3.2 m /
   total 6.4 m from documented storeys/form and photos
   (Overture height: 4.244632244110107).
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering/signage is plain bands, not modelled text;
complex buildings outside the chosen footprint are flagged, not invented.

## Stage-5 fix (2026-12-31, fix agent; neither sculptor nor judge)

- Steepened decagonal hip roof (eave 3.35 m, apex 7.8 m), eaves pulled back to pier line; scalloped canopy fascia/edging added.
- Rough cobblestone piers (stone texture, battered), white picket fence panels on pale two-foot cinderblock base, entrance bay left open.
- Match-boarded central housing with board/stencil stripes; twenty suspended horses two abreast (body/neck-head/tail/saddle/legs, rump chains + pommel bars, tangent to travel).
- Entrance arch: cobblestone piers, arch arms, plain sign band (lettering not modelled). Explicit cobblestone/asphalt-shingle base colours.
- Verification: `uv run python sculpt.py` exit 0; `candidate.gltf` copied to `rounds/stage-5.gltf` (hash match); `render.png` re-rendered facing principal facade and visually compared with nomination photo. Status remains held, publishable false, no scores. JUDGE.md unchanged.

## Judge reviews

# Judge — 80000019 Flying Horse Carousel (Rhode Island, Washington County, tranche W5)

Final scores: 2.5/2.5/2/2/4.5 = 2.70
Verdict: HELD
Largest discrepancy: The steep decagonal hip roof of Photo 1 is modelled as a shallow, overspread umbrella and the twenty suspended horses and central housing that define the carousel are absent.
footprintProblem: none

Independent critical judge: README match decision, nomination Section 7 text and main photo(s) in the W5 evidence cache, and render.png were compared. Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3. Provisional/assumptive identity is flagged where the README indicates it; verdict follows the score bar.

## Justification

- Massing 2.5/5: Decagonal pavilion plan is right, but Section 7/Photo 1 show a steep hip roof on cobblestone piers; the render roof is too flat and wide, with eaves drooping over the piers like a mushroom cap.
- Openings 2.5/5: Open bays between piers are present, but the documented low picket fence on a two-foot cinderblock base partially enclosing the bays is reduced to thin dark rails on a red base.
- Features 2/5: No visible horses (twenty, two abreast, chain-suspended), no match-boarded central housing, no scalloped canopy edging and no entrance arch/signage structure seen in Photo 1; only a token finial.
- Materials 2/5: Piers and fence base are solid red-brown cylinders/bands, not rough cobblestone piers with white pickets; roof brown is the only close material (asphalt shingle).
- Footprint 4.5/5: Confident match per README (named candidate, point-in-footprint, decagon ~205 m2); footprint itself is not the problem.

## Regression / detail pass

Under-detailed rather than over-complicated. Silhouette-detail error: roof pitch flattened so the pavilion reads as an umbrella; cylindrical piers regularise the irregular cobblestone piers into drums.

## Concrete fixes

1. Raise/steepen the decagonal hip roof to Photo 1 proportions and pull eaves back to the pier line.
2. Replace red cylinders with rough cobblestone-textured piers and white picket fence panels on a pale cinderblock base.
3. Add the central match-boarded housing and at least simplified suspended horses two abreast under the canopy, plus scalloped canopy edging.
4. Add the entrance arch structure (lettering may stay a plain band).

## Independent re-judge — stage-5
Re-judge scores: 4/3.5/3/3/4.5 = 3.60
Verdict: PASS
Largest discrepancy: The twenty horses read only as a few brown slabs under the eave and the entrance arch is not legible in this view, so the carousel mechanism remains under-modelled visually.
footprintProblem: none
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.

Justification: Massing 4: decagonal pavilion with now-steep hip roof on chunky piers matches Photo 1; eaves no longer droop as an umbrella. Openings 3.5: open bays between piers and picket fence on low base read, entrance bay open. Features 3: suspended horses/central housing are present per fix but barely legible under the dark eave, scalloped edging and arch/sign band weak. Materials 3: asphalt-shingle roof renders near-black and piers plain grey rather than cobblestone-textured. Footprint 4.5: confident named decagon match, overlap 1.00. Clear improvement over stage-3 (roof steepness, horses, fence); no regression, remaining weakness is legibility not form.
Candidate hash verified equal to rounds/stage-5.gltf; README, prior JUDGE.md, nomination Section 7/main photo and render.png compared fresh.
