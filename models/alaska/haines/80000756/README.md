---
nrhp_ref: '80000756'
name: Government Indian School
state: alaska
county: Haines
city: Haines
address: 1st St.
gers_id: 82231e15-e133-4c4c-a79e-420a870f11a2
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: too-small'
lon: -135.442415925
lat: 59.237578725
eave_height_m: 4.6
total_height_m: 8.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000756.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000756.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000756
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  footprint_problem: too-small
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: too-small'
  sculptor_agent: 45fb3430-e3c4-4825-ac34-1f7614c354f3
  judge_agent: 021f2dc4-cd8c-4849-bda2-8242794bd063
  fix_agent: 9bef1f41-8191-4ad0-bc1e-5b2f6e1136a5
  rejudge_agent: 9133ed03-198e-4b91-81ac-8cbac86b4768
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -135.442415925
  lat: 59.237578725
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000838d469928ee60c046c549ab6b9e4d402f75464a29ee60c01f865627679e4d402191b6f127ee60c0a2f4e049669e4d4090f9804027ee60c05ef3aace6a9e4d40838d469928ee60c046c549ab6b9e4d40
  bbox:
  - -135.4425506591797
  - 59.23749542236328
  - -135.44229125976562
  - 59.237667083740234
publishable: false
---

# 80000756 - Government Indian School

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round =
candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and
compared with the nomination photo. No generic generator, no photo textures.
Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.4 (massing/openings/features/materials/footprint 4.0/3.5/3.5/3.5/2.5), footprintProblem `too-small`.

## Evidence (nomination Section 7, read; Photos 1-4 (1978) viewed; Section 7 read.)

- "four windowed roof dormers and bell-tower; exceptional window space; white-painted siding"
- "Basic dimensions were also strongly rectangular: 71' long and 30' wide"
- "front portico was then (about 1947) entirely removed... the belltower was removed; and the woodshed section becoming the principal entrance"

## Match decision

confident score 38.6, 1.4m. Footprint 16.0x9.7m vs documented 71x30ft (21.6x9.1m); too-small/shortened.
footprintProblem: `too-small` (judge-confirmed 2026-12-30).

## Stages

1. Massing: footprint-rooted main mass(es) and roof form from Section 7/photo.
2. Openings/features: doors, windows, porch/tower/dormers as documented.
3. Materials/refinement: foundation band, chimneys/crosses/trim.
4. Independent judge review (JUDGE.md), HELD.
5. Stage 5 fix: documented 21.6 m length, paired sash, raised foundation (see Judge reviews). Candidate = stage 5.

## Palette / heights

White-painted/asbestos siding, light metal roof. Eave 4.6m, ridge 8.3m, raised concrete foundation 0.9m.

## Gaps

- Footprint too-small: documented-length model overhangs the 16.0m outline at both ends (deliberate, judge-recommended); anchor unverified.
- Bell tower/portico omitted as removed c.1947; dormer count four per text; north-end smallest extension represented by the NE bay.
- Unseen elevations inferred; heights from documented dimensions/photo proportion (no Overture height).

## Judge reviews

Judge 2026-12-30 (`JUDGE.md`, agent 021f2dc4-cd8c-4849-bda2-8242794bd063): massing 3.5 / openings 3.0 / features 3.0 / materials 3.0 / footprint 2.5, mean 3.00, HELD.

Stage 5 fix 2026-12-30 (fix agent 9bef1f41-8191-4ad0-bc1e-5b2f6e1136a5, did not judge): modelled at documented 71' x 30' (21.6 x 9.1 m) length centred on the footprint per judge recommendation (NRHP dimensions canonical, identity confident), so both ends overhang the too-small ~16.0 m outline -- recorded as such, footprintProblem stays too-small, anchor unverified (no longer outline among alaska-matches.json candidates: chosen 158.1 m2 at 1.4 m, others 94.7-252.1 m2 unnamed); long walls rebuilt as five regular bays of paired sash on both floors/elevations for the documented exceptional window space; siding whitened; concrete foundation raised to 0.9 m band with walls starting above it; NE enclosed bay kept with hipped cap, bay window and support posts on the downhill side; woodshed/entrance wing shifted to the south end of the documented length; bell tower and front portico still omitted as removed c.1947.

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.4 (massing/openings/features/materials/footprint 4.0/3.5/3.5/3.5/2.5), footprintProblem `too-small`.
