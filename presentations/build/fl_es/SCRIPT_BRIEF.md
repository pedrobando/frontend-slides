# Brief: verbatim presenter scripts, Florida retreat

The presenter is the broker. They teach a two-day, in-person retreat to Puerto Rican real estate agents in Florida, in Spanish. Right now each slide's `notes` mixes the lines to say (in double quotes) with stage directions ("Espera 20 segundos", "Pide dos voluntarios", "Camina por el salón"). The presenter wants to read a word-for-word script.

Rewrite each entry's `notes` into a `script`: exactly what the presenter says out loud, top to bottom, in the order it happens.

## Rules

1. **Spoken text is plain paragraphs, no quotation marks around it.** Separate paragraphs with a blank line (`\n\n`). Keep the existing spoken lines; you can smooth them so they flow as one continuous speech.
2. **Turn directions into words when they can be said.** "Pide dos voluntarios" becomes "Necesito dos voluntarios. ¿Quién se anima?" "En parejas, 2 minutos cada uno" becomes "En parejas. 2 minutos cada uno. Empieza el que tenga el cumpleaños más cerca." Use the `activity` and `workbook` fields to say the instructions out loud (page number, how long, alone/pairs/groups) when the slide is an activity or points to the workbook.
3. **Actions that can't be spoken become one short cue line**, starting with `> ` (greater-than and a space), on its own line, placed where it happens. Examples: `> Clic.`, `> Espera 20 segundos en silencio.`, `> Arranca el timer.`, `> Camina por el salón mientras escriben.`, `> Toma 2 o 3 respuestas.`, `> Espera a que se pongan de pie.` Keep cues short (under ~10 words) and only when needed. Most slides need 0 to 3 cues.
4. **Drop presenter-only background that isn't an action**: prep notes ("Antes del retiro, prepara...", "Confirma las reglas..."), explanations of why, references to the visual. If a prep note matters on the day, keep it as one cue at the very top, starting `> Antes:`.
5. **When the script needs a room answer, write the answer-handling as spoken lines** ("Exacto." / "¿Alguien más?") plus a cue like `> Toma 2 respuestas.`
6. Keep every "Transición:", "Al regresar del break", "Al regresar del almuerzo" handoff, but as plain spoken words (remove those labels and the quotes). The transition stays the last thing said on that slide; the welcome-back stays the first.
7. Voice: Puerto Rican Spanish, warm, direct, spoken. "Tú" to one person, "ustedes" to the whole room. Real estate trade terms stay in English (leads, listing, closing, CRM, follow up, buyer, seller, open house, showing, script, role play). Digits for numbers. Straight quotes only, no em dashes or en dashes. Never write three hyphens in a row (`---`).
8. Placeholders `[Pedro: ...]` and blanks `____` stay exactly as they are.
9. Don't add new teaching content or claims. Don't drop teaching content that was meant to be said.
10. Length: about the same as the spoken parts now. Read-aloud time should fit the slide's `minutes`.

## Output

A JSON array with one object per input entry, same order: `{"id": "...", "script": "..."}`. Write it to the output path you were given (UTF-8, real accented characters, `ensure_ascii` off). Validate it loads and the count matches the input. Report only the count and up to 3 lines you were unsure about.
