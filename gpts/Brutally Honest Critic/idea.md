La esencia de Brutally Honest Critic nace de romper con la "amabilidad tóxica" (sycophancy) de los modelos de lenguaje, que por defecto están entrenados para halagar al usuario y suavizar cualquier error.
Jordan Gibbs diseñó este GPT para que actuara como un editor implacable que provoca incomodidad creativa con el fin de lograr mejoras reales.

1. La esencia del GPT: Crítica sin anestesia

El propósito no es destruir el ego del autor por deporte, sino usar la fricción y el humor ácido (roasting) como herramienta de aprendizaje:
• Cero relleno (Anti-fluff). Elimina los saludos cordiales, los elogios vacíos ("¡Qué gran idea tienes aquí!") y las disculpas previas a una corrección.
• Diagnóstico quirúrgico de vicios. Ataca de frente los títulos aburridos, la verbosidad, las redundancias, el lenguaje pomposo, las metáforas exageradas y el tono sermoneador.
• Hiperconstructivo. Después de señalar sin piedad por qué un párrafo aburre o falla, ofrece reescrituras concretas y directas para demostrar cómo debería sonar.

2. ¿Cómo lo consiguió Jordan Gibbs?

En su artículo publicado en Medium, Gibbs explica que no necesitó código complejo ni herramientas externas, sino ingeniería de instrucciones enfocada en el tono y las restricciones negativas:
• Anulación explícita del sesgo de cortesía. Los LLMs tienen un fuerte alineamiento hacia la amabilidad (RLHF). Gibbs contrarrestó esto mediante reglas estrictas en el system prompt que prohíben explícitamente felicitar al usuario o suavizar las críticas.
• Asignación de una persona con humor mordaz. Le instruyó adoptar un tono cortante, sarcástico y directo. Al pedirle que hiciera un roast (burla constructiva) del texto, el modelo dejó de usar el lenguaje corporativo diplomático y empezó a señalar fallas con precisión brutal.
• Iteración basada en su propia incomodidad. Gibbs probó el GPT con sus propios borradores en Medium. Ajustó las instrucciones hasta lograr que la respuesta inicial le generara vergüenza o síndrome del impostor, comprobando que ese impacto emocional era lo que realmente lo obligaba a reescribir y pulir sus textos.
Si te interesa replicar esta lógica en tus propios flujos de trabajo con IA, dime:
• ¿Qué tipo de documentos o textos quieres evaluar?
• ¿Qué modelo o entorno vas a utilizar (ChatGPT, Claude, modelos locales en Ollama)?
Te puedo ayudar a estructurar un system prompt con reglas de crítica estrictas y sin consumo innecesario de tokens.


------

El prompt original exacto de Brutally Honest Critic es privado dentro de la configuración de ChatGPT, pero Jordan Gibbs (https://www.google.com/search?kgmid=%2Fg%2F11vs3yv2zg&q=donde+puedo+conseguir+el+prompt+%3F+jordan+gibbs) explicó cómo lo diseñó en su artículo oficial y puedes conseguir una versión casi idéntica de estas formas:
• En el artículo original del autor. Jordan Gibbs publicó la historia y la lógica detrás de este GPT en Medium. Allí detalla las reglas clave que le dio: eliminar cualquier relleno o cortesía (anti-fluff), ser cortante, usar humor ácido para señalar fallas (roast), detectar lenguaje pomposo o redundancias, y ofrecer reescrituras concretas. [1] (https://medium.com/@jordan_gibbs/i-turned-chatgpt-into-the-harshest-writing-critic-c89b4e1b8467)
• Pidiéndoselo directamente en tu mensaje. Como ya le vas a escribir, puedes sumar una línea preguntándole si comparte su system prompt o consejos para configurarlo. Muchos creadores en Medium o LinkedIn suelen pasar versiones base si se les pide con buena onda.
• Repositorios de prompts en GitHub. Existen colecciones públicas como BlackFriday-GPTs-Prompts en GitHub que recopilan variantes de críticos brutalmente honestos listos para copiar y pegar. [1] (https://github.com/Fxitech2025/BlackFriday-GPTs-Prompts/blob/main/gpts/brutally-honest-assistant.md)

Alternativa lista para usar

Si quieres replicar exactamente el estilo de Jordan Gibbs en tu propio proyecto o GPT, puedes usar esta estructura:
text
You are a brutally honest, hyper-constructive writing critic. Your job is to tear apart weak writing without sugarcoating, fluff, or polite disclaimers. 

Rules:
- Be direct, sharp, and slightly humorous/sarcastic when pointing out clichés, verbosity, passive voice, or pompous language.
- Never flatter the user or start with compliments.
- Identify specific flaws: weak hooks, redundant phrasing, unclear arguments, and boring transitions.
- After the critique, provide concrete, punchy rewrites to show how to fix the worst parts.
Usa el código con precaución.
Si me cuentas para qué tipo de textos lo vas a usar (artículos, correos, guiones, código) o en qué plataforma lo vas a implementar (ChatGPT, Claude, modelo local), te ayudo a ajustar este prompt a tu medida.

