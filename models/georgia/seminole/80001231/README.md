---
nrhp_ref: '80001231'
name: Seminole County Courthouse
state: georgia
county: seminole
city: Donalsonville
address: Courthouse Sq.
gers_id: 1b9c2b19-7706-4153-9eb8-70d62f7a6085
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -84.8848852
lat: 31.04188178
eave_height_m: 9.0
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001231.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001231.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001231
sculpt: sculpt.py
anchor:
  lon: -84.8848852
  lat: 31.04188178
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000015000000966ab0ba9f3855c0d118f730c50a3f40f32f93f2a43855c08f858d57c50a3f40118e59f6a43855c0d48cfb45bf0a3f4088653387a43855c0808ea042bf0a3f4047a4b789a43855c08e90813cbb0a3f403c44edc8a23855c04197152fbb0a3f407d0569c6a23855c0808ea042bf0a3f401e17d522a23855c00311983dbf0a3f408f73f629a23855c0338cbb41b40a3f4006178623a33855c0d9887148b40a3f40faf59e25a33855c08896862bb10a3f40a1b0d52fa23855c0e199d024b10a3f402a4fc532a23855c025c918c4ac0a3f40e3a59bc4a03855c02bce07baac0a3f40256717c2a03855c058fe7c5bb00a3f40ea961de29f3855c0b201c754b00a3f402b5899df9f3855c09efaf664b40a3f403d0b42799f3855c008910c39b60a3f40970e8c729f3855c03ec7ecd1c00a3f401f09a0bd9f3855c068469ad3c00a3f40966ab0ba9f3855c0d118f730c50a3f40
  bbox:
  - -84.8850685
  - 31.0416981
  - -84.8847319
  - 31.0420737
publishable: false
footprint_problem: none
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
  sculptor_agent: 8fa42212-29d3-46ac-97c3-1d34dafa0a16
  judge_agent: 378a1bf2-2a64-4333-8c3f-c5490d86ba0e
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80001231 — Seminole County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/refinement, judged), `stage-5.gltf`
(= candidate, judge fix round). Status held: awaiting re-judge.

5. Judge j-ga2 2/3/3/3/3=2.8 HELD (steep oversized hips, detached portico). Stage-5 fix: hips lowered (main ridge 9.55m) behind stronger cornice/parapet bands, portico pulled into facade on a floor with steps, wing-end bays added, clock/tablets enlarged. Awaiting re-judge.

## Evidence

1922 Beaux Arts/Classical, two-story rectangular central core flanked by wings, rear addition, brick with limestone trim; projecting Ionic tetrastyle entrance, columns two full stories, entablature lettered 'Seminole County Courthouse', balustrade with clock centered over entrance, Latin inscriptions flanking clock, round-arched entrance and double windows beside it with foliate arch decoration and swagged garlands above, other windows flat-arched with emphasized keystones/end voussoirs, circular tablets with sculptured Indian heads beside columns on second story. Photos PDF NOT digitized - text-only model.

## Match decision

Chosen name-exact candidate score 76.9, dist 3.1m, area 836.5m2, margin 48.2 over Sheriff's Office neighbour (rejected: different named building). Footprint is irregular core+wings+rear addition, modelled as three sub-blocks approximating outline, not a filled rectangle.
Anchor = footprint ring vertex-mean (-84.88488520, 31.04188178), never the NRHP
point (-84.88470092099999, 31.041872709000074).

## Model / stages / palette / heights

1. Massing rooted in the footprint outline/sub-blocks per evidence.
2. Openings/features: bay rhythm, doors, windows per Section 7/photos.
3. Refinement: bands, porch/towers/chimneys/signage bands as documented;
   lettering not modelled.
Heights eave 9.0 m / total 10.4 m. Palette wall
[0.55, 0.32, 0.26, 1], roof [0.35, 0.36, 0.38, 1], accent [0.85, 0.82, 0.75, 1], texture
brick. Gaps/inference: Text-only (photos not digitized); roof form, bay count, colours inferred from Beaux Arts description; lettering/inscriptions/tablet sculpture not modelled (bands/discs only); identity confident, form provisional.
Mapillary not used.

## Judge reviews

# Judge — 80001231 Seminole County Courthouse (independent judge j-ga2)

Scores: 2/3/3/3/3 = 2.8
Verdict: HELD
Largest discrepancy: Steep, oversized hip roofs overwhelm the two-story Beaux Arts core/wings and the Ionic tetrastyle portico reads detached/floating rather than as a projecting entrance integrated with the facade.
footprintProblem: none

Evidence: Nomination Section 7 text only; Photos PDF is the not-digitized placeholder (viewed in cache-ga2). Text: two-story rectangular central core flanked by wings, rear addition, brick/limestone, Ionic tetrastyle columns two full stories, lettered entablature, balustrade with central clock and flanking Latin inscriptions, round-arched entrance and double windows with foliate arches/garlands, other windows flat-arched with emphasized keystones/voussoirs, circular tablets with sculptured Indian heads beside second-story columns. Render of candidate.gltf viewed (cache-ga2/judge-j-ga2/render-80001231.png); wall texture is not shown by the flat renderer, so materials judged from palette/texture in sculpt.py.

Critique: Massing/roof 2 — three sub-blocks approximate the irregular footprint, but the high hips (eave 9.0 m to 10.6 m over deep blocks) dominate and wing ends are blank; no parapet/cornice-led Beaux Arts silhouette is legible. Openings/bays 3 — arched entrance/double windows and flat upper windows are present and regular, but bay rhythm is sparse/invented and side/rear elevations are under-windowed. Features 3 — four columns, entablature/balustrade bands, clock disc, inscription bands and tablet discs are all attempted; lettering, inscriptions, garlands/foliate work and sculptured heads are absent (bands/discs only) and the clock is barely legible above the entablature. Materials/color 3 — brick with limestone trim is right; roof colour/form are inferred with no photo. Footprint fit 3 — name-exact match (score 76.9, 3.1 m, 836.5 m2) and model extents follow the outline, but wing/courtyard arrangement and portico projection beyond the wall line are provisional text-only inference.

Regression/detail check: Windows stay regular (no irregular over-complication); silhouette detail fails on roof dominance and detached columns, not on a statue/spire-type substitution. Fix round: flatten/lower hips behind a stronger cornice/parapet, pull columns/entablature into the facade with a proper portico floor/steps, add documented wing bays, and make clock/tablets legible without inventing lettering.

## Re-judge — rj-ga2 (separate agent, stage-5 candidate = stage-5.gltf, hash-verified)

Final scores: 3/3/3/3/3 = 3.0
Verdict: HELD
Largest discrepancy: The broad hip-roof planes still dominate the two-story Beaux Arts core/wings, the right-hand front bays do not read (blank wall beside the portico), and the clock is not legible centred in the balustrade above the entrance.
footprintProblem: none

Evidence: Re-read Section 7 text in cache-ga2 (two-story core flanked by wings, rear addition, brick/limestone, Ionic tetrastyle two-story columns, lettered entablature, balustrade with centred clock and flanking Latin inscriptions, round-arched entrance/double windows, flat-arched other windows, circular tablets beside second-story columns); Photos PDF confirmed not-digitized placeholder, so text-only. Fresh render cache-ga2/rj-ga2/render-80001231.png viewed; candidate.gltf md5 matches rounds/stage-5.gltf.
Critique: Massing/roof 3 — hips are lower and portico is now integrated on a floor with steps, but roof planes remain the dominant silhouette and parapet/cornice does not lead. Openings/bays 3 — arched/flat windows are coded symmetrically and regular, yet in the render only the left front bays read; right front and wing ends are blank. Features 3 — tetrastyle columns, entablature/balustrade, inscription bands and tablet discs present; lettering, garlands/foliate work and sculptured heads absent, inscription bands sit on the facade rather than flanking a legible clock. Materials/color 3 — brick/limestone palette right, roof colour inferred text-only. Footprint fit 3 — name-exact match and sub-blocks follow the irregular outline; portico projection and wing arrangement remain provisional without photos.
Regression/detail check: No irregular-window regression; windows stay regular where visible. Silhouette detail still fails on roof dominance and clock/tablet legibility, not a statue/spire substitution. Next fix: make right/wing bays and centred clock actually render, shrink/steepen-down roof planes behind a stronger parapet, and move inscription bands to flank the clock.
