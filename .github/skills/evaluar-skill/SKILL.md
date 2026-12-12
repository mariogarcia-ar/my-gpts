---
name: evaluar-skill
description: Ejecuta los casos de tests.md de un GPT en gpts/<estado>/<nombre>/ y registra el resultado. Usar al modificar instrucciones o antes de promover a stable.
---
1. Leé `instructions.md`, `knowledge/` y `tests.md` del GPT.
2. Ejecutá cada caso sin mirar el resultado esperado hasta tener la respuesta.
3. Marcá: pasa, falla o no ejecutable, con la evidencia.
4. Compará con `results.md` y señalá regresiones.
5. Salvo en una ejecución programada, actualizá `results.md` con fecha y modelo.
No edites instrucciones ni casos durante la evaluación.
