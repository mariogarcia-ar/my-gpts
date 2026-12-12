---
on:
  schedule: weekly
  workflow_dispatch:
permissions:
  contents: read
engine: copilot
tools:
  edit:
  bash: [":*"]
safe-outputs:
  create-pull-request:
    draft: true
---
# Evals semanales

Para cada GPT en `gpts/*/` cuyo README diga `stable`, seguí
`.github/skills/evaluar-skill/SKILL.md`.

`results.md` es la línea base. Abrí un pull request solo si un caso que
pasaba ahora falla, documentándolo en `regresiones.md` del GPT.
Si falta `results.md`, informalo en los logs.
No modifiques instrucciones, casos ni `results.md`.
