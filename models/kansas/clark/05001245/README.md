---
nrhp_ref: '05001245'
name: Ashland Grade School
state: kansas
county: clark
city: Ashland
address: 210 W. 7th St.
gers_id: 4bda39e3-7052-4d54-934c-c7801fe75543
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -99.76775124166666
lat: 37.18987445833333
eave_height_m: 8.6
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001245.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001245.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001245
sculpt: sculpt.py
anchor:
  lon: -99.76775124166666
  lat: 37.18987445833333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000004f40c2b26f158c08a7846b64e98424092edd7f827f158c0e47b90af4e9842401570cff327f158c0f73aa92f4b9842402297ee6426f158c074b8b1344b984240c377ac6326f158c081dc346c4a9842409c27e84020f158c09e5104824a984240fb462a4220f158c074b8b1344b984240b6c079cc1bf158c0eb30cb434b98424010dbccd71bf158c02387889b539842406cd15d6d20f158c0174f988b5398424025f4e96720f158c0b33973b44f98424064134f2c26f158c0bf4351a04f98424004f40c2b26f158c08a7846b64e984240
  bbox:
  - -99.7680647
  - 37.1897712
  - -99.7673217
  - 37.1900515
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05001245 — Ashland Grade School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix).
Status held: stage-5 fix applied per JUDGE.md; awaiting independent re-judge. Judge scores in JUDGE.md.

## Evidence

1937 PWA two-story red-brick Classical Revival grade school, 218x87 ft, flat roof with brick parapet/stone cap, stone cornice/frieze 2 ft below parapet, stone water table, brick quoining, three sections: recessed west first-grade wing, central main section with formal entry framed by four two-story stone pilasters/entablature inscribed Grade School, carved urn panels + round parapet panels, and larger recessed east auditorium wing forming L plan extending north, twin auditorium entrances flanking six-window center bay, four windows per floor in central end bays, arched stone/brick entry surrounds with keystones, large square chimney center rear, west side five narrow windows per floor, east auditorium side pilaster bays with paired windows. Section 7 read; Photos 1 and 3 viewed (south front, central entry).

## Match decision

REASSIGNED, identity_held. Nearest supplied candidate 24c30b1a (score 36.1, 3.9 m, 226.3 m2) explicitly rejected: far smaller than documented 218x87 ft school. Chosen 4bda39e3-7052-4d54-934c-c7801fe75543 v2, score 0.0, dist 172.8 m from NRHP point, area 1372.3 m2, bbox 65.9x31.0 m vs documented 66.4x26.5 m with auditorium L extension north; south front on W 7th St, address point for 210 W 7th Ave falls at this footprint, block between W 6th (north) and W 7th (south) per nomination. NRHP point ~170 m north is erroneous. Identity confidence high by size/address/block convergence.
Chosen footprint area 1366.1 m², bbox 65.9×31.0 m, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Anchor = footprint ring vertex-mean (-99.76775124166666, 37.18987445833333), never the NRHP point [-99.76828060299994, 37.19150998600003].

## Model / stages / palette / heights

1 three-section footprint-rooted massing (west wing, central main, east auditorium L), flat parapet roofs; 2 south/north/east/west window and entry rhythm per Section 7; 3 stone pilasters/entablature, cornice/water-table bands, urn/round parapet panels as simplified blocks, rear chimney, entry steps.
Heights eave 8.6 m / total 9.4 m. Eave 8.6m/total 9.4m parapet from two-story form + photo proportion; Overture height 7.27m.
Gaps/inference flagged in held_reason and above; unseen elevations follow the documented rhythm; lettering/inscriptions not modelled.
5. Stage-5 fix per JUDGE.md: sections rebuilt on true footprint rects (west -27.8..-18/-8.8..3.0, central -19.2..13.9/-11.35..6.3, auditorium 13..38/-8.6..19.5 m rel. anchor); cornice/water-table/brick parapet/stone cap now per exposed section edge only (no floating bbox bands); inset flat roofs replace solid roof slabs; wider windows, east auditorium paired windows, undocumented west-wing upper front window removed, round parapet panels + quoining added, rear chimney attached. Verified no-arg run; regression: window rhythm unchanged except documented corrections.

## Judge reviews

# Independent judge — 05001245 Ashland Grade School

Scores: 3/4/3/3/3 = 3.2
Verdict: HELD
Largest discrepancy: Cornice and water-table bands are drawn around the full 65.9x31.0 m bounding rectangle, so they float across recessed/empty parts of the three-section L plan, while each section is capped by a solid dark roof slab instead of a brick parapet with stone cap and inset flat roof.
footprintProblem: none

Evidence compared: nomination Section 7 text and exterior photographs 1-9 (cache-ks2-8), README reassigned-match decision, sculpt.py, and a fresh render of candidate.gltf. Order of scores: massing/roof, openings/bays, features, materials/color, footprint fit.

- Massing/roof (3): Recessed west first-grade wing, projecting central main section and larger recessed east auditorium extending north in an L plan are all present at two-story height. Uniform section heights, invented recess depths, floating perimeter bands and solid roof slabs blunt the parapet silhouette in the photographs.
- Openings/bays (4): Documented rhythm is largely honoured: four windows per floor in central end bays, six-window auditorium centre bay flanked by twin entrances, five narrow west-side windows per floor, east auditorium bays and rear entries/windows. Windows read small/narrow against the large openings in photos, east paired windows are single wide units, and the west wing gains an undocumented upper front window.
- Features (3): Four central stone pilasters, entablature, urn-panel blocks, auditorium entry pilasters, entry steps and large rear chimney are present. Round parapet panels, carved urn form, scalloped frieze, brick quoining, keystones and auditorium round/inscribed panels are missing or block-only; the chimney projects awkwardly behind the rear wall, and lettering is not modelled.
- Materials/color (3): Red brick with pale stone trim is directionally correct, but the prominent dark-grey roof slabs and pale floating bands dominate over the documented brick parapet/stone cap/cornice/water-table hierarchy.
- Footprint fit (3): Reassigned footprint is convincing by size/address/block convergence (65.9 m width versus documented 218 ft/66.4 m; south front on W. 7th St.) despite the erroneous NRHP point about 170 m north. Section depths/recesses only approximate the footprint, hence fit is adequate, not strong; no footprint problem category applies.

Regression/detail check: Window counts and bay rhythm are regular and evidence-based, not over-complicated; the defect is perimeter-band/roof-slab simplification, not irregular openings. Silhouette details checked: central pilaster/entablature/urn parapet, auditorium twin entries, rear chimney and flat parapets; no dormer, signage beyond unmodelled inscriptions, or statue/spire is documented.

## Independent re-judge — stage-5

Final scores: 4/3/3/4/3 = 3.4
Verdict: HELD
Largest discrepancy: The central entry bay is blank between its four stone pilasters — Section 7 and Photo 3 show a single window on each floor in each end sub-bay between the pilasters, but the model has only the centre door/upper window there, so the formal Classical Revival front reads hollow despite the fixed parapet/roof.
footprintProblem: none

Evidence compared: nomination Section 7 (pp.5-7), exterior Photos 1 and 3 (cache-ks2-8), README reassigned-match decision, sculpt.py stage-5 fix, fresh renders of stage-5 (= candidate.gltf, md5 match) and stage-3. Order: massing/roof, openings/bays, features, materials/color, footprint fit. Wall colour judged from sculpt palette (red brick [0.52,0.26,0.2]); the flat renderer shows textured walls beige.

- Massing/roof (4): Stage-5 fix works — three sections rebuilt on true footprint rects (recessed west wing, projecting central main, larger recessed east auditorium extending north in L plan), brick parapet with stone cap and inset flat roofs per exposed edge; floating bbox bands and solid roof slabs gone.
- Openings/bays (3): Wider windows; four per floor in central end bays, six-window auditorium centre bay flanked by twin entrances with upper windows, west-wing lower window only (undocumented upper removed), five narrow west-side windows per floor, east auditorium paired windows. But entry-bay sub-bay windows are missing, east facade spreads four paired bays across the projecting end bays (documented single upper windows, centre four sub-bays, north-end door), and rear counts/auditorium-north and west-wing-rear windows only approximate Section 7.
- Features (3): Four stone pilasters, entablature, urn-panel blocks, two round parapet panels, auditorium entry pilasters, steps and attached centre-rear chimney present. Carved urn form, scalloped frieze, keystones, lanterns, auditorium inscribed/round parapet panels and east-facade urns/pilasters missing; corner quoining is pale trim strips rather than brick quoining; lettering not modelled.
- Materials/color (4): Red brick, pale stone trim/cap/cornice/water table and dark inset asphalt roof now in the documented hierarchy.
- Footprint fit (3): Reassigned footprint convincing by size/address/block convergence (65.9 m vs documented 218 ft/66.4 m, south front on W. 7th St.) despite erroneous NRHP point ~170 m north; section depths/recesses approximate the footprint, hence adequate not strong. No footprint problem category applies.

Regression/detail check vs stage-3: Clear improvement, no regression — per-edge bands/parapet, inset roofs, paired east windows, removed undocumented window; window rhythm stays regular and evidence-based. Silhouette: pilaster/entablature/urn parapet, twin auditorium entries, rear chimney and flat parapets present; no dormer/statue/spire documented; inscriptions unmodelled.
