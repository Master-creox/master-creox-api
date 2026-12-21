# Knowledge field packs — how to add a new field

The CreoX engine's brain is a set of **field packs** in
`app/services/knowledge_base.py`. Each pack is structured entries with
keywords; retrieval (`search_knowledge`) scores across all fields, the
chat engine answers from the top confident match, and
`GET /api/v1/knowledge/search?q=...` exposes the same search to any
valid API key. `GET /api/v1/knowledge/categories` lists packs + counts.

Current packs: cyber-security, indian-laws, programming (incl. the
C/C++ cheat-sheet slice), ai-ml, study, video-creation, motivation,
science, history, festival-culture, project-registry.

Honest scope: this is a **growing** knowledge base seeded per field,
not literally all world knowledge. Outside the packs the engine says
it does not know instead of inventing an answer.

## Add a new field pack (3 steps, no endpoint change)

1. **Register the pack** in `PACKS`:
   ```python
   "geography": "Rivers, states, capitals and maps of India and the world.",
   ```
2. **Add entries** with `_e(field, slug, title, keywords, content, source)`:
   ```python
   _e("geography", "ganga", "Ganga river",
      ["ganga", "ganga nadi", "longest river india"],
      "Ganga Bharat ki sabse lambi nadi hai (lagbhag 2,525 km)...",
      "Geography pack (starter entries)")
   ```
   - Keywords: include the Hinglish phrasing users actually type
     ("subah jaldi uthna"), not only English terms. Multi-word phrases
     score higher than single words.
   - Content: plain words, one entry = one answer, figures verified —
     never invent a number, date or penalty.
   - Source: always name where the entry came from so it can be checked.
   - Private projects: name-only entries, no secrets or private detail.
3. **Add a test query** in `tests/test_knowledge_base.py`:
   ```python
   def test_field_geography():
       assert _top_field("ganga nadi kitni lambi hai") == "geography"
   ```
   Then run `python -m pytest -q` — all tests must pass before deploy.

## Retrieval rules (don't break these)

- Chat answers from the knowledge base only on a confident match
  (score >= 3: one phrase keyword, or two token keywords). A single
  weak hit falls through to the honest fallback.
- Existing cyber topics and the C/C++ slice are matched first, so
  their behaviour never changes when a new pack is added.
- Ties keep registration order — results are deterministic.
