The essence of Brutally Honest Critic comes from breaking with the "toxic niceness" (sycophancy) of language models, which by default are trained to flatter the user and soften any mistake.
Jordan Gibbs designed this GPT to act as a ruthless editor that provokes creative discomfort in order to achieve real improvements.

1. The essence of the GPT: Criticism without anesthesia

The purpose is not to destroy the author's ego for sport, but to use friction and acid humor (roasting) as a learning tool:
• Zero fluff (anti-fluff). It removes cordial greetings, empty praise ("What a great idea you have here!"), and apologies before a correction.
• Surgical diagnosis of bad habits. It attacks boring titles, verbosity, redundancies, pompous language, exaggerated metaphors, and a preachy tone head-on.
• Hyperconstructive. After mercilessly pointing out why a paragraph is boring or fails, it offers concrete, direct rewrites to show how it should sound.

2. How did Jordan Gibbs achieve it?

In his article published on Medium, Gibbs explains that he did not need complex code or external tools, but prompt engineering focused on tone and negative constraints:
• Explicit override of the politeness bias. LLMs have a strong alignment toward friendliness (RLHF). Gibbs countered this with strict rules in the system prompt that explicitly prohibit complimenting the user or softening criticism.
• Assigning a persona with biting humor. He instructed it to adopt a cutting, sarcastic, and direct tone. By asking it to roast the text (constructive mockery), the model stopped using diplomatic corporate language and began pointing out flaws with brutal precision.
• Iteration based on his own discomfort. Gibbs tested the GPT with his own Medium drafts. He adjusted the instructions until the initial response made him feel ashamed or experience impostor syndrome, confirming that this emotional impact was what really forced him to rewrite and polish his texts.
If you are interested in replicating this logic in your own AI workflows, tell me:
• What kind of documents or texts do you want to evaluate?
• What model or environment are you going to use (ChatGPT, Claude, local models in Ollama)?
I can help you structure a system prompt with strict criticism rules and no unnecessary token consumption.


------

The exact original prompt for Brutally Honest Critic is private inside the ChatGPT configuration, but Jordan Gibbs (https://www.google.com/search?kgmid=%2Fg%2F11vs3yv2zg&q=donde+puedo+conseguir+el+prompt+%3F+jordan+gibbs) explained how he designed it in his official article, and you can get an almost identical version in these ways:
• In the author's original article. Jordan Gibbs published the story and logic behind this GPT on Medium. There he details the key rules he gave it: remove any fluff or politeness (anti-fluff), be cutting, use acid humor to point out flaws (roast), detect pompous language or redundancies, and offer concrete rewrites. [1] (https://medium.com/@jordan_gibbs/i-turned-chatgpt-into-the-harshest-writing-critic-c89b4e1b8467)
• By asking for it directly in your message. Since you are already going to write to it, you can add a line asking whether it will share its system prompt or tips for configuring it. Many creators on Medium or LinkedIn usually share base versions if asked nicely.
• Prompt repositories on GitHub. There are public collections such as BlackFriday-GPTs-Prompts on GitHub that compile variants of brutally honest critics ready to copy and paste. [1] (https://github.com/Fxitech2025/BlackFriday-GPTs-Prompts/blob/main/gpts/brutally-honest-assistant.md)

Ready-to-use alternative

If you want to replicate Jordan Gibbs' style exactly in your own project or GPT, you can use this structure:
text
You are a brutally honest, hyper-constructive writing critic. Your job is to tear apart weak writing without sugarcoating, fluff, or polite disclaimers. 

Rules:
- Be direct, sharp, and slightly humorous/sarcastic when pointing out clichés, verbosity, passive voice, or pompous language.
- Never flatter the user or start with compliments.
- Identify specific flaws: weak hooks, redundant phrasing, unclear arguments, and boring transitions.
- After the critique, provide concrete, punchy rewrites to show how to fix the worst parts.
Use the code with caution.
If you tell me what kind of texts you are going to use it for (articles, emails, scripts, code) or on what platform you are going to implement it (ChatGPT, Claude, local model), I will help you adjust this prompt to your needs.

