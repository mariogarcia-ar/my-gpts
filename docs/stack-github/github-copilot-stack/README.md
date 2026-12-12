# GitHub Copilot stack para my-gpts

| Componente | Archivo | Activación |
|---|---|---|
| Instructions | `AGENTS.md`, `.github/copilot-instructions.md`, `.github/instructions/` | Automática |
| Prompts | `.github/prompts/promover.prompt.md` | `/promover` |
| Skills | `.github/skills/` (nuevo-gpt, evaluar-skill, verificar-soporte) | Relevancia o `/nombre` |
| Agents | `.github/agents/` (curador, reviewer) | Selección, handoff, subagente |
| MCP | `.mcp.json` (GitHub, solo lectura) | Herramientas |
| Hooks | `.github/hooks/` | `preToolUse` |
| Plugins | `plugin/`, `scripts/build_plugin.py` | `python scripts/build_plugin.py` |
| Spaces y Connectors | `docs/spaces-connectors.md` | Web |
| Extras | `REVIEW.md`, `.github/workflows/evals.md` | Code review, semanal |

## Instalación
1. Copiar a la raíz del repo, fusionando lo existente.
2. Tener Python en el PATH (hook y build).
3. Autorizar el server MCP al usarlo por primera vez. El cloud agent configura MCP en los ajustes del repo.
4. `gh extension install github/gh-aw && gh aw compile evals`.
5. Completar `docs/governance-checklist.md`.

## Compatibilidad
- Prompt files: solo harness Local de VS Code, con retiro previsto en feb 2027. La lógica vive en skills.
- En el cloud agent solo se ejecuta la variante `bash` del hook.
- `dist/` es generado: agregarlo a `.gitignore`.
