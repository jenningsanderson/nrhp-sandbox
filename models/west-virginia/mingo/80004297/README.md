---
nrhp_ref: '80004297'
name: Coal House
state: west-virginia
county: mingo
city: Williamson
address: 2nd Ave. and Court St.
gers_id: 6d342b2b-8fa7-48b8-beaf-9b9079752df8
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -82.27798042500001
lat: 37.671953775
eave_height_m: 5.5
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004297.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004297.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004297
anchor:
  lon: -82.27798042500001
  lat: 37.671953775
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004c59e1f1c89154c067f4fe9a07d64240855feae7cd9154c034d93f4f03d64240687d25ebcb9154c049b8358efdd542406517b1f4c69154c01193cbda01d642404c59e1f1c89154c067f4fe9a07d64240
  bbox:
  - -82.2781925
  - 37.6718004
  - -82.2777683
  - 37.6721071
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 4.0
  - 1.0
  footprint_fit: 1.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80004297 — Coal House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate, see JUDGE.md).
Status held: stage-5 fix candidate awaiting independent re-judge. Render in `render.png`.

## Evidence

1933 one-story rectangular building built entirely of bituminous coal blocks (65 tons, random range, varnished), all openings arched, front round compound-arch portal with coal voussoirs flanked by corner buttresses/pseudo-pilasters, large double door with fanlight and sidelights, masonry-block base on concrete footing, stone coping, parapet concealing shallow hipped roof (SAH), bronze plaques, TUG VALLEY CHAMBER OF COMMERCE lettering over portal. Photo 1 viewed: narrow front with colossal arch, long side with 5 tall arched windows, flat parapet, Mountaineer Hotel behind, courthouse at left. Secondary sources: about 1,600 sq ft, 32 ft wide, 18 ft tall.

## Match decision

FLAGGED MERGED/OVERSIZE: chosen footprint 676.1 m2 (30.4x22.2 m) is about 4.5x the documented ~149 m2 Coal House and evidently merges the courthouse-square block/courthouse; NRHP point is 5.5 m NE of it, county index lists Coal House unmatched (no defensible footprint). Model is therefore the documented Coal House sub-volume (9.8x14.5 m) placed at the NE/street edge of the footprint nearest the NRHP point and 2nd Ave/Court corner, NOT an extrusion of the whole footprint. Anchor unverified; rematch/split needed.
Anchor = footprint ring vertex-mean (-82.27798042500001, 37.671953775),
never the NRHP point [-82.27777021999998, 37.672038083000075]. Footprint 676.1 m2,
dist 5.5 m, score 34.5, sources ['OpenStreetMap'],
name None, Overture height None, version 1.
Identity confidence: form high, footprint/placement low: identity of chosen GERS as Coal House alone is not defensible; sub-volume placement is an honest approximation pending footprint split.
No Mapillary used.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stone), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.
5. Fix round (JUDGE.md): footprint problem kept honest — merged 676.1 m2
   polygon NOT rematched/split and NOT extruded; documented 9.8x14.5 m
   sub-volume retained at NE/street edge, anchor unchanged, still HELD on
   footprint fit. Geometry within documented form: portal recessed as light
   vaulted compound-arch reveal with coal voussoir ring/jambs, dark double
   door + sidelights + fanlight set back inside, flat blue glazing removed
   (glazing darkened); 5 tall arched windows on each long side (far side
   mirrored from photo side, not separately documented); hip lowered/concealed
   below parapet with flat stone coping line; corner buttresses strengthened/
   stepped; single plaque beside arch; lettering band over portal with
   lettering ticks only — TUG VALLEY CHAMBER OF COMMERCE text not legibly
   modelled.

Heights: eave 5.5 m, total 5.9 m. Eave/parapet 5.5 m (18 ft documented) / total 5.9 m shallow hip behind parapet; no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm.

## Judge reviews

Independent judge (did not sculpt): HELD 4/3/3/4/1 = 3.00, see JUDGE.md. Largest discrepancy is the merged/oversize footprint (footprintProblem: merged), which geometry cannot fix. Stage-5 fix above addresses the judge fix instructions within the documented form; no re-judge yet, no new scores fabricated.
