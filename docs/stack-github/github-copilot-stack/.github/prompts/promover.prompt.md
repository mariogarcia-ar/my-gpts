---
description: Evalúa un GPT y lo promueve a stable si todo pasa
agent: curador
argument-hint: nombre del GPT
---
Para el GPT `${input:nombre}` en `gpts/draft/` o `gpts/beta/`: usá la skill
`evaluar-skill`, pedí revisión al subagente `reviewer` y mové la carpeta a
`gpts/stable/<nombre>/` solo si todos los casos pasan y no hay hallazgos High.
Si no, listá lo que falta.
