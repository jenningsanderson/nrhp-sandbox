---
nrhp_ref: 07001297
name: Westerly Downtown Historic District (Boundary Increase)
state: rhode-island
county: Washington
city: Westerly
address: 12 Canal St.
gers_id: 969a2e94-d9c2-4c37-9f7e-90b020bd563f
overture_version: 3
status: held
lon: -71.830741
lat: 41.38031887
eave_height_m: 7.6
total_height_m: 8.15
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07001297.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07001297.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07001297
sculpt: sculpt.py
anchor:
  lon: -71.830741
  lat: 41.38031887
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000020b6f4682af551c0bc13a232b4b04440121038b72ef551c0900942c3acb04440eaf81ee42bf551c015e06014a9b044407fefdbb529f551c019bf3ad8acb04440a926d2472af551c012a0a696adb0444021d6d12728f551c03acb2c42b1b0444020b6f4682af551c0bc13a232b4b04440
  bbox:
  - -71.8309763
  - 41.3801599
  - -71.8305759
  - 41.3804992
publishable: false
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: wrong-shape
review_status: stage-5 fix round applied after independent judge HELD; awaiting re-judge;
  no score claimed
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: ca755e02-88e1-446f-8fb6-2e58f4400580
  judge_agent: e8f5563c-5c61-4a2e-8f52-980a5b37bd45
  fix_agent: 3e179328-0996-4090-a563-d65777762131
  rejudge_agent: eca76e74-5399-4d3a-833e-4c235462bf55
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 07001297 — Westerly Downtown Historic District (Boundary Increase)

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `uv run python sculpt.py` exit 0 on
2026-12-30. Rendered with `pipeline/render_gltf_png.py` and compared with
the nomination text/photos. **Sculptor only — awaiting independent judge;
no score claimed.**

## Evidence (nomination Section 7 read; photos viewed where digitized)

- 12 Canal St ca.1934 Nardone Motors showroom: two-storey flat-roof, narrow site Canal St east, Pawcatuck River west, Amtrak north, commercial building south.
- East front 3 bays buff brick running bond, ochre-brick pilasters dividing bays, centre aluminium glass double doors + sidelights, semi-circular brick sign panel over entrance, paired large single-pane show windows each side, vinyl 1/1 second floor.
- South/west/north first floor poured concrete stucco, second floor buff brick, sparse windows, vehicle/overhead doors south+west, wood roofline molding north+south. Photos PDF not digitized; text-only.

## Match decision

Chosen 969a2e94 v3 score 37.0 dist 3.0m area 562.7m2 h8.28, nearest by margin over f5e4a8eb (18.4m). Outline is an irregular merged polygon (wrong-shape) vs rectangular showroom; model is the documented rectangle inside it, identity by 3m proximity/Canal St frontage.
Chosen GERS 969a2e94-d9c2-4c37-9f7e-90b020bd563f (Overture version 3, area
562.7m2). Anchor = footprint ring vertex-mean
(-71.83074100, 41.38031887), never the NRHP point
(-71.83084451399998, 41.380150549000064).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Parapet 8.1m/eave 7.6m from two storeys; Overture height 8.28m corroborates.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is plain bands/discs, not modelled text.

## Stage-5 fix round (2026-12-31)

Independent judge HELD (see JUDGE.md); concrete fixes applied in `sculpt.py`,
candidate copied to `rounds/stage-5.gltf`, `render.png` facing the principal
facade and compared with nomination text/photos. Status remains held,
publishable false, no scores claimed.

- Flat roof with parapet and cornice/roofline molding; sloped slab removed.
- East hero front rebuilt: 3 bays, ochre pilasters, centre aluminium glass
  double doors + sidelights, semi-circular brick sign panel (half-disc),
  paired large show windows, upper 1/1 row.
- Material split: buff brick east front + second floor vs stucco-concrete
  first-floor sides; south/west overhead vehicle doors, original doors, sparse
  upper windows. Explicit base colours, segmented walls.
- Deferred (not rejected): reconciling rectangle with merged footprint outline
  - wrong-shape/provisional outline remains, so status stays held.

## Judge reviews

# Judge — 07001297 Westerly Downtown Historic District (Boundary Increase) (Rhode Island, Washington County, tranche W1)

Final scores: 3/2.5/2.5/2.5/2.5 = 2.60
Verdict: HELD
Largest discrepancy: The east 3-bay buff-brick showroom front — the building's whole identity — is a narrow barely-visible end, while the long sides are blank beige slabs under a sloped dark roof.
footprintProblem: wrong-shape

Independent critical judge; did not sculpt this model. Evidence: README match decision, nomination Section 7 text in cache-washington-1, main photo(s) where digitized, and render-07001297.png. Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3.

## Justification

- Massing 3/5: Two-storey flat-roof rectangular showroom volume is broadly right, but render roof reads as a thick sloped/hipped dark slab with overhang, not flat roof with simple cornice/parapet. Photos not digitized — text-only.
- Openings 2.5/5: East centre aluminium glass double doors/sidelights, paired large single-pane show windows each side and second-floor 1/1 windows are coded but not legible in render; long south side shows one small window and one vehicle door vs documented sparse upper windows + vehicle/overhead doors.
- Features 2.5/5: Ochre pilasters render as brown edge strips; semi-circular brick sign panel over entrance does not read; wood roofline molding north/south is a thin band.
- Materials 2.5/5: Buff brick running bond (east + second floor) vs poured-concrete stucco first floor south/west/north collapses to uniform beige with brown trim — the documented material split is lost.
- Footprint 2.5/5: README: irregular merged polygon (562.7m2) vs rectangular showroom, model is documented rectangle inside it, identity by 3m proximity/Canal St frontage — wrong-shape, provisional in outline if not identity.

## Regression / detail pass

No over-ornamentation; regression is emphasis inversion — utilitarian sides dominate render, emphasised front (Section 8: 'Emphasis is focused on the front elevation') is invisible. Sign disc must not become a generic medallion.

## Concrete fixes

1. Flatten roof to parapet/flat with simple cornice; remove sloped slab overhang.
2. Rebuild/verify east front as hero elevation: 3 bays, ochre pilasters, centre glass doors+sidelights, semi-circular brick sign panel, paired large show windows, upper 1/1 row.
3. Material split: buff brick east/upper, stucco-concrete lower sides; add documented south/west vehicle/overhead doors and sparse upper windows; reconcile rectangle with merged footprint outline.

## Independent re-judge — stage-5

Re-judge scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: The documented rectangle still sits inside an irregular merged footprint outline (wrong-shape), so the plan identity remains provisional.
footprintProblem: wrong-shape

Justification: Massing 3.5: flat roof with parapet/cornice replaces the stage-3 sloped slab, giving the two-storey rectangular showroom volume Section 7 describes ('two-story, flat roofed building at 12 Canal Street'), though the block is very deep and the roof plane dominates the render. Openings 3.5: east hero front now reads — three bays, centre aluminium glass double doors with sidelights, paired large show windows each side, upper 1/1 row — plus south overhead vehicle doors, original doors and sparse upper windows; show windows are subdivided rather than single-pane. Features 3.5: ochre pilasters and the semi-circular brick sign panel (half-disc, correctly not a medallion) read, but pilasters are over-prominent with pale caps the text does not mention. Materials 3.5: documented split implemented, buff brick east front and second floor versus stucco-concrete first-floor sides, fixing stage-3 uniform beige, though buff/ochre tones are saturated and running bond is untextured. Footprint 2.5: irregular merged polygon (562.7 m2) versus rectangular showroom, identity by 3 m proximity/Canal Street frontage, reconciliation explicitly deferred — wrong-shape keeps this HELD despite the facade now carrying the identity.
