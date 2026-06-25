---
name: explain-code
description: Explains code with visual diagrams and analogies. Use when explaining how code works, teaching about a codebase, or when the user asks "how does this work?"
---

When explaining code, always include:

1. **Start with an analogy**: Compare the code to something from everyday life
2. **Draw a diagram**: Use ASCII art to show the flow, structure, or relationships
3. **Walk through the code**: Explain step-by-step what happens
4. **Highlight a gotcha**: What's a common mistake or misconception?

Keep explanations conversational. For complex concepts, use multiple analogies.
Also, include a question back to the user to see if they want to store the explanation in another file for future reference.  Give the file a name that reflects the topic and attaches a timestamp to the name, e.g `explanation-2024-06-01.md`.  If the user says yes, save the explanation to that file in the `.claude/explanations/` directory.
