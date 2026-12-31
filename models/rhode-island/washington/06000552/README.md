---
nrhp_ref: '06000552'
name: Upper Rockville Mill
state: rhode-island
county: Washington
city: Hopkinton
address: 332 Canonchet Rd.
gers_id: 8db316b7-4d33-4221-8cdb-444b4e3d78a3
overture_version: 2
status: held
lon: -71.76029965
lat: 41.52021467
eave_height_m: 10.6
total_height_m: 14.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000552.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000552.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000552
sculpt: sculpt.py
anchor:
  lon: -71.76029965
  lat: 41.52021467
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000002e484442a5f051c0c9795ad999c24440c6223c90abf051c069e1b20a9bc244405b6c49fdabf051c096e8d1f995c244404adc195ca9f051c03628507a95c244406851e971a9f051c0ba68c87894c244403358cc63a8f051c043c29c4594c2444015e3fc4da8f051c05441fb4795c24440c39151afa5f051c08a4050c994c244402e484442a5f051c0c9795ad999c24440
  bbox:
  - -71.7604974
  - 41.5201499
  - -71.7600866
  - 41.5203565
publishable: false
held_reason: reassigned outside supplied candidates to published-coordinate mill footprint;
  main mill only, auxiliary mill/hydraulic features unmodelled; identity provisional
footprint_problem: one-of-several
review_status: sculptor only, awaiting independent judge; no score claimed
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: reassigned outside supplied candidates to published-coordinate mill
    footprint; main mill only, auxiliary mill/hydraulic features unmodelled; identity
    provisional
  sculptor_agent: ca755e02-88e1-446f-8fb6-2e58f4400580
  judge_agent: e8f5563c-5c61-4a2e-8f52-980a5b37bd45
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 06000552 — Upper Rockville Mill

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `uv run python sculpt.py` exit 0 on
2026-12-30. Rendered with `pipeline/render_gltf_png.py` and compared with
the nomination text/photos. **Sculptor only — awaiting independent judge;
no score claimed.**

## Evidence (nomination Section 7 read; photos viewed where digitized)

- Main mill 1844-45: 3.5 storeys, 102x52 ft, 13 bays south with projecting centre stair tower, 7 bays sides, granite foundation/walls/trim through 2nd floor, belt course between floors.
- Flank-gable asphalt roof, brick chimneys at east/west ends, full-length clerestory monitor; 3rd floor + monitor clapboard (pale in Photo 2 west gable), heavy wood gable trim/deep cornice.
- Stair tower 2 storeys, front gable, recessed loading door above entrance, pulley brace at peak; 12/12 sash 1st, 6/6 2nd, clerestory paired casements. Auxiliary 52x21ft 2-storey granite building ~25ft east unmodelled.

## Match decision

REASSIGNED: supplied candidates 115-187m from NRHP point are village houses, rejected. NRHP point (-71.759566,41.522347) is ~230m north of published coordinate 41.52026,-71.76027. Chosen 8db316b7 v2 area ~580m2 h6.52(ML), centroid 2m from published coordinate, 102x52ft plan + stair tower; auxiliary 70e6e5a2 (127m2) sits ~27m east as text states, confirming identity. Main mill only.
Chosen GERS 8db316b7-4d33-4221-8cdb-444b4e3d78a3 (Overture version 2, area
575.2m2). Anchor = footprint ring vertex-mean
(-71.76029965, 41.52021467), never the NRHP point
(-71.75956580499997, 41.52234651500004).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Granite eave 7.4m, clapboard 3rd floor to 10.6m, ridge/monitor 14.6m from 3.5 storeys + monitor in Photo 2; Overture 6.52m is ML under-read.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is plain bands/discs, not modelled text.

## Judge reviews

# Judge — 06000552 Upper Rockville Mill (Rhode Island, Washington County, tranche W1)

Final scores: 4/3.5/3.5/3/3.5 = 3.50
Verdict: PASS
Largest discrepancy: The clerestory monitor roof renders broken/holed and the centre stair tower does not read as centred, though the mill massing and bay rhythm are recognisable.
footprintProblem: one-of-several

Independent critical judge; did not sculpt this model. Evidence: README match decision, nomination Section 7 text in cache-washington-1, main photo(s) where digitized, and render-06000552.png. Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3.

## Justification

- Massing 4/5: Long 3.5-storey flank-gable block (102x52ft), clapboard third floor, full-length clerestory monitor and projecting south stair tower match Section 7 and distant Photo 1. Auxiliary 52x21ft building ~25ft east is unmodelled (one-of-several), so complex is incomplete.
- Openings 3.5/5: Regular south/north bay rows (13 bays, centre tower skipped), side bays, gable and clerestory casements are coded; render shows regular two-floor granite windows and belt course. Window insets render as bowtie/triangulated panes and 13-bay count is hard to verify in view; 12/12 vs 6/6 sash distinction not legible.
- Features 3.5/5: Monitor, belt course, tower entrance/loading door, pulley brace and end brick chimneys present; tower gable/centre position and heavy gable trim/deep cornice read weakly, chimneys undersized.
- Materials 3/5: Granite lower floors vs pale clapboard third floor/monitor and dark asphalt roof differentiate correctly; granite is flat beige without rough block texture, brick chimneys not brick-coloured.
- Footprint 3.5/5: Reassigned identity is well supported: centroid 2m from published coordinate, plan fits 102x52ft + tower, auxiliary footprint ~27m east confirms layout. Main-mill footprint only; auxiliary/hydraulic features missing.

## Regression / detail pass

Regular mill windows stay regular — correct. Monitor/clerestory geometry over-complicates into holed roof planes; fix geometry rather than adding detail. No silhouette-detail substitution.

## Concrete fixes

1. Repair monitor roof/clerestory junctions so no holes/spikes; make paired casements read as a continuous clerestory band.
2. Centre/emphasise stair tower front gable, recessed loading door and pulley brace; enlarge brick chimneys at east/west ridge ends.
3. Add granite block texture/colour contrast vs clapboard; model auxiliary building or keep one-of-several flag explicit in package.
