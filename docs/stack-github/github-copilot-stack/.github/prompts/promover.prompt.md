---
description: Evalúa un GPT y lo promueve a stable si todo pasa
agent: curador
argument-hint: nombre del GPT
---
Para `gpts/${input:nombre}/`: usá la skill `evaluar-skill`, pedí revisión al
subagente `reviewer` y cambiá el estado a `stable` solo si todos los casos
pasan y no hay hallazgos High. Si no, listá lo que falta.
