# JUDGE 97001381 Wolf Creek Hotel — tranche E

- Sculptor agent: d951a393-7010-418c-8c96-32486f61a191
- Judge agent (independent, blind to sculptor scores — none in README): 471d3b63-148c-4112-b51c-210edbf53ac8
- Independence: judge != sculptor. Scored from iteration-3 render, sculpt.py geometry/materials, README evidence/gaps, and index match/held evidence. Note: pipeline/render_gltf_png.py ignores wall baseColorTexture, so walls render tan; materials scored from WALL/TEXTURE in sculpt.py, not render tan.
- Pass rule: footprintFit>=3, no category<3, mean>=3.5. Else held.
- Initial scores (stage 3): massingRoof 4, openingsBays 3.5, features 4, materials 3.5, footprintFit 4, mean 3.8
- Largest discrepancy: East wall blank and porch fascia/upper-bay heads weak; front openings partly hidden under deep porch roof in render; log-house offset approximate, outbuildings unmodelled.
- Judge fix: Stage 4: east ground-floor windows, porch fascia, upper-bay head trim strip. Rendered iteration-4-judge.png.
- Final scores (stage 4 where applied): massingRoof 4, openingsBays 4, features 4, materials 3.5, footprintFit 4, mean 3.9
- Verdict: PASS
- Reason: FootprintFit=4.0, no category <3, mean 3.9.
- Promotion: candidate.gltf only; index.yaml and models-by-gers/ untouched by judge. Coordinator promotes only PASS candidates.
