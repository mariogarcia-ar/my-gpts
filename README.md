# my-gpts

Colección curada de GPTs para distintos escenarios, con su material e instrucciones versionados para no tener que reescribirlos cada vez.

## Flujo de trabajo

Cada GPT avanza por tres estados, lo que permite depurarlo de forma incremental:

| Estado | Significado |
|---|---|
| `borrador` | Concepto anotado, sin material completo |
| `beta` | Prompt funcional en uso, sujeto a cambios |
| `estable` | Curado y validado: listo para reutilizar |

## Estructura

```
gpts/
└── <nombre-del-gpt>/
    ├── README.md      # Qué hace, estado, notas de depuración
    └── ...            # Prompt, material de referencia, código
```

## Origen del material

No siempre se dispondrá del material original completo: algunos GPTs serán clones o reconstrucciones, recopilando código e instrucciones de distintas fuentes hasta lograr una versión que funcione.

### Fuentes

- [gptstore.ai](https://gptstore.ai/es/gpts) — GPTs más usados.
- [B3o/GPTS-Prompt-Collection](https://github.com/B3o/GPTS-Prompt-Collection) — colección extensa de system prompts extraídos de GPTs públicos.
- [tjadamlee/GPTs-prompts](https://github.com/tjadamlee/GPTs-prompts) — instrucciones de GPTs conocidos (programación, SEO, redacción, análisis).
- [f/prompts.chat](https://github.com/f/prompts.chat) — repositorio abierto de prompts y roles estructurados.
- Directorio oficial de complementos (`chatgpt.com/plugins`) — GPTs migrados al nuevo formato.

> La GPT Store original fue cerrada por OpenAI y reemplazada por el Directorio de complementos; los repositorios comunitarios son la vía para recuperar instrucciones antiguas.
