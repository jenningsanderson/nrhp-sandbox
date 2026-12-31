---
nrhp_ref: '78000548'
name: Beet Sugar Factory
state: arizona
county: maricopa
city: Glendale
address: 5243 W. Glendale Ave.
gers_id: 0408b708-51fd-4f94-b10f-7ad289a4e536
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.17237553
lat: 33.5374389
eave_height_m: 12
total_height_m: 20
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000548.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000548.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000548
sculpt: sculpt.py
anchor:
  lon: -112.17237553
  lat: 33.5374389
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000001f2ca9afd0a5cc0d8463cd9cdc4404032a2fec4120b5cc073672618cec44040d99eb4cb120b5cc04cd246bfc7c44040724eeca1fd0a5cc0b2b15c80c7c4404001f2ca9afd0a5cc0d8463cd9cdc44040
  bbox:
  - -112.1730222
  - 33.5373383
  - -112.1717288
  - 33.5375395
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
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

# 78000548 — Beet Sugar Factory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/features candidate = candidate). Status held:
awaiting independent judge; no judge scores claimed.

## Evidence

Section 7: 1907 rectilinear 3-story brick factory, 3-bay + 11-bay wings flanking 5-story 3-bay core, faces south; ground openings arched, 2nd semi-arched, 4th/5th arched; brick floor bands, denticulated cornice; 184ft stack dismantled 1951 (not modelled). Photos viewed. NPS Text+Photos fetched cache-first into cache-az8-5 (sequential,
no 429); Section 7 read, photos viewed. Mapillary not used — NPS evidence
sufficient (or, where flagged, substitute/inference stated above).

## Match decision

Chosen GERS `0408b708-51fd-4f94-b10f-7ad289a4e536` v2, score 37.0, dist 3.0 m,
area 2566.5 m², sources OpenStreetMap, Microsoft ML Buildings. score37.0 dist3.0 margin7.1 over adjacent fragment; chosen 120x22m footprint is main range, other candidates are complex fragments (flagged).
Anchor = footprint ring vertex-mean (-112.17237553, 33.53743890), never the NRHP
point (-112.17184593999997, 33.53756001200003). Held/identity flags: complex fragments adjacent; modelled main range only.

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u east, v north),
   roof form per nomination/photos, roofs covering every range.
2. Openings: dense regular flat strip-panel rhythm on modelled wall planes
   only, including secondary elevations; accent is dark glass only.
3. Refinement: documented palette/TEXTURE `brick`, bands/cornices,
   porches/porticoes/dormers/chimneys seated and attached as documented;
   pale inset flat roofs behind parapets where flat; lettering not modelled.

Heights eave 12 m / total 20 m from documented dimensions/storeys
and photo proportion. Gaps/inference flagged in held_reason and match
decision above; unseen elevations follow the documented rhythm.

Stage 5 (fix round): floor-by-floor arch variation (ground arch, 2nd semi-arch, upper arch; core semi/arch), brick bands, denticulated cornice, paler flat roofs; complex fragments remain a cap. Regression vs stage 3: no
complexity without evidence; openings panelized/attached on modelled
walls, accent dark glass, pale inset flat roofs, bbox in footprint
unless capped above. GERS/footprint/anchor unchanged.

## Judge reviews

# Judge — 78000548 Beet Sugar Factory

Scores: 3.5/3.5/3.0/3.5/3.0 = 3.30
Verdict: HELD
Largest discrepancy: complex fragments omitted and uniform arched panels erase documented floor-by-floor arch variation
footprintProblem: complex

Independent judge (did not sculpt), tranche az8-5. Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.
Evidence: Section 7 + photos: 3-storey wings (3-bay + 11-bay) flanking 5-storey 3-bay core, arched/semi-arched openings by floor, brick bands, denticulated cornice, dismantled stack correctly omitted. NPS Text/Photos from cache-az8-5 Section 7 + photos (77000237 text not digitized, photos+ACHP inference flagged).
Method: front + opposite renders of candidate.gltf compared with evidence/README palette; renderer ignores wall texture, so palette/TEXTURE scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE. Openings are visible in renders as dark accent panels.

Critique:
- Massing: long 120m range with offset taller core matches main range; adjacent complex fragments unmodelled (cap).
- Openings: dense regular bays all elevations, but every floor identical arch panels vs ground arch/2nd semi-arch/upper arch distinction; core bays duplicated through wing rhythm.
- Features: cream trim bands substitute for brick floor bands/dentils; no cornice profile.
- Materials: red-brown brick TEXTURE correct; flat roofs pale grey, acceptable inset but prominent in render.
- Footprint: main-range footprint defensible, margin over fragments thin; capped at 3 for complex partial.

Regression/detail check:
- candidate.gltf is byte-identical to rounds/stage-3.gltf (script==candidate); no stage-4 geometry change judged.
- Opening panels show bowtie/X triangulation in renders and accent is near-black dark glass (0.16,0.19,0.22), not pure black; regularity is generally good, defects above are count/placement, not random complexity.
- Checked bbox openings, detached elements, roof shards/roofless ranges, pale flat roofs, defining features (portico/tower/parapet/signage/chimneys/dormers as applicable), sparse secondary elevations, and model bbox against footprint/documented dims; specific failures are in Largest discrepancy/Critique, otherwise roofs cover ranges and elements are seated.
- No complexity added without evidence beyond generic secondary-elevation rhythm noted above; lettering/signage not modelled where noted.

## Re-judge (stage 5, separate agent, tranche az8-5)

Final scores: 3.5/3.5/3.5/3.5/3.0 = 3.40
Verdict: HELD
Largest discrepancy: complex fragments adjacent to main range remain unmodelled; arch variation coded but barely legible in render
footprintProblem: complex

Method: stage-5 front + opposite renders vs cache-az8-5 evidence photos/Section 7 and README palette; renderer ignores texture, so materials scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE and openings checked in sculpt.py. Candidate byte-identical to rounds/stage-5.gltf. Scores massing/roof, openings/bays, features, materials/color, footprint fit; pass mean>=3.5, none<3, footprint>=3, caps honest for complex/merged/assumptive identity.

Critique: Fix verified in sculpt.py/render: ground arch, 2nd semi-arch, upper arch, core semi/arch, floor bands and trim cornice band; 3+11-bay wings and 5-storey core read correctly, dismantled stack omitted. Bands use wall material and dentils are only a trim band, so feature gain is modest; flat roofs still striped/pale-grey in render, palette brick correct (renderer ignores texture).

Regression/detail check: No regression vs stage 3: same 120x22.5m bbox, openings regular/attached, no invented complexity; complex cap keeps footprint at 3. Opening panels show bowtie/X triangulation in renders (accent dark glass, not pure black); checked detached/floating elements, roof coverage/shards, signage/chimneys/dormers/portico/parapet as applicable, and bbox vs footprint/documented dims.
