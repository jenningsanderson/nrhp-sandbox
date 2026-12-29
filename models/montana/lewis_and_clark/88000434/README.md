---
nrhp_ref: '88000434'
name: Algeria Shrine Temple
state: montana
county: Lewis and Clark
city: Helena
address: Neill and Park Aves.
gers_id: 0e68ba88-65ff-4ab0-a54a-5c3d34eb55f6
status: finished
publishable: true
held_reason: null
lon: -112.03999844199996
lat: 46.595243475000075
eave_height_m: null
total_height_m: null
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000434.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000434.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88000434
quality:
  verdict: finished
  held_reason: null
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
package: stages.html (zip/S3, not in git)
---

# 88000434 Algeria Shrine Temple — tranche E rebuild
Status: finished/publishable in index (assumptive match score 29); candidate rebuilt, index/models-by-gers untouched.
Evidence: index group/judge summary (Moorish Revival 1921; 35x50ft recessed Moorish arch; 5 arched double doors; west minaret 175ft/53.3m; east onion dome; red brick first floor, buff diamond brick above; barrel-vault auditorium 48ft; north 10 circular windows) and judge fix (light recess, dark tracery, distinct vault tone, stacked tower windows, diamond grid, balcony rail). Old script had no docstring.
Materials: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000434.pdf ; https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000434.pdf ; https://npgallery.nps.gov/AssetDetail/NRIS/88000434
Anchor: local (0,0)=footprint area centroid, GERS 0e68ba88-65ff-4ab0-a54a-5c3d34eb55f6 (named Helena Civic Center); approx -112.040501,46.594855 bbox centre. NRHP point -112.039998,46.595243 locator only.
Stages/improvements: 1 polygon walls+cap, barrel vault arc, flanking towers, minaret to 53.3m, east dome -> 2 light Moorish recess+dark blind arches, 5 doors, stacked tower windows, north 10 discs, side windows -> 3 stringcourse, diamond parapet band, coping, balcony rail, finial disc, vault lunette.
Gaps: diamond brick simplified to rotated blocks; vault extent/axis inferred inside merged footprint incl. 1938-39 east addition; unseen elevations sparse; colours from text (B&W photos); candidate geometry cached 2026-11-18 queue, not re-verified vs latest Overture.

## Judge reviews

# JUDGE 88000434 Algeria Shrine Temple — tranche E

- Sculptor agent: d951a393-7010-418c-8c96-32486f61a191
- Judge agent (independent, blind to sculptor scores — none in README): 471d3b63-148c-4112-b51c-210edbf53ac8
- Independence: judge != sculptor. Scored from iteration-3 render, sculpt.py geometry/materials, README evidence/gaps, and index match/held evidence. Note: pipeline/render_gltf_png.py ignores wall baseColorTexture, so walls render tan; materials scored from WALL/TEXTURE in sculpt.py, not render tan.
- Pass rule: footprintFit>=3, no category<3, mean>=3.5. Else held.
- Initial scores (stage 3): massingRoof 3.5, openingsBays 2.5, features 4, materials 3, footprintFit 3.5, mean 3.3
- Largest discrepancy: Buff diamond-brick upper storey was only a parapet band; side walls blank; barrel vault reads as dark slab over merged footprint incl. later addition; south Moorish front small in render view.
- Judge fix: Stage 4: buff upper-storey band on south front, three diamond rows, re-stated Moorish tracery, extra arched side windows W+E. Rendered iteration-4-judge.png.
- Final scores (stage 4 where applied): massingRoof 3.5, openingsBays 3, features 4, materials 3.5, footprintFit 3.5, mean 3.5
- Verdict: PASS
- Reason: FootprintFit=3.5 (named Civic Center footprint, assumptive match, merged addition labelled), no category <3, mean 3.5. Borderline pass.
- Promotion: candidate.gltf only; index.yaml and models-by-gers/ untouched by judge. Coordinator promotes only PASS candidates.
