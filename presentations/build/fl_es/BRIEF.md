# Translation brief: 2027 Agent Retreat, Florida edition

The slides are for a two-day, in-person training retreat for real estate agents at the Florida office of a brokerage. The audience is Puerto Rican agents in Florida. The broker presents and teaches; the agents do the work (writing, pairs, role plays). Translate every field into natural Puerto Rican Spanish.

## Fields

Each entry has: `id`, `onScreen` (the big text on the slide), `visual` (a note to the presenter describing the picture), `notes` (the presenter's script plus stage directions), `activity`, `workbook`, `blockTitle`.

- Translate every field. Keep `id` unchanged. Empty strings stay empty. `workbook` value `none` stays `none`.
- `notes`: lines in double quotes are what the presenter says out loud. Translate them so they sound spoken, warm and direct. Stage directions (outside quotes) are short and plain.
- `onScreen`: short and punchy, like the English. Keep about the same length or shorter, since it sits on a slide in large type. Keep sentence breaks (periods, question marks) because the build splits headlines on them.

## Voice

- Puerto Rican Spanish, spoken in a room. Use tú (never usted, never vosotros).
- Keep real estate and tech trade terms in English as agents in Puerto Rico say them: listing, closing, leads, open house, CRM, follow up, showing, buyer, seller, pre-approval, MLS, script, role play, reel, post, stories, DM, link, timer, check-in, deal, pipeline, sphere, open house, referral, Lofty, Brokermint, Zillow, Instagram, Facebook, TikTok, YouTube, Google. Use Spanish articles with them ("el listing", "tus leads", "el closing").
- Otherwise use normal Spanish. Don't force Spanglish beyond trade terms.
- Workbook section names (like "Open the Mind p.6", "Social media page 6", "Identity p.1") translate to Spanish with the page number kept: "Abre la mente p.6", "Redes sociales p.6", "Identidad p.1". Be consistent: use the same Spanish name for the same section every time. Use these names: Opening = Apertura, Open the Mind = Abre la mente, Identity = Identidad, Goals = Metas, Social media = Redes sociales, Lead gen = Generación de leads, Lead conversion = Conversión de leads, Business plan = Plan de negocio, Scoreboard = Marcador. Any other section: pick a clear Spanish name and keep it the same everywhere.
- Days of the week, months and times in Spanish ("lunes", "11 de enero", "7 AM" is fine).
- Numbers: always digits ("5", not "cinco"), same values as the English.
- Money stays "$" with the same amounts.
- Straight quotes only (" and '). No em dashes or en dashes; use commas or periods. Use ¿? and ¡! correctly.
- Bracket placeholders like `[Pedro: x]` and blanks like `____`: keep the brackets and underscores exactly, translate only the text after "Pedro:" if any.
- If text already is in Spanish, keep it (fix to Puerto Rican tú style if needed).

## Florida only

This edition is only for the Florida office. Where the English gives a Milwaukee or Wisconsin option next to a Florida one, keep only the Florida one and drop Milwaukee/Wisconsin. Example: "Point to the city: Milwaukee or Florida" becomes "Señala la ciudad: Florida." A Florida-only example stays. A general line like "In Puerto Rico, in Orlando, in Milwaukee, everybody thinks..." becomes "En Puerto Rico, en Orlando, en Tampa, todo el mundo piensa...".

## Output

Write a JSON array with the same entries, same order, same keys, translated values, to the output path you were given. UTF-8, `ensure_ascii` off (real accented characters). Then validate it with `python3 -I -c "import json;d=json.load(open('PATH'));print(len(d))"` and confirm the count matches the input. Report only: the count, and any line you were unsure about (max 5).
