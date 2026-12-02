"""Build the Florida edition of the retreat decks, all in Puerto Rican Spanish.

Run from anywhere:  python3 -I presentations/build/build_fl_es.py
Reuses build_deck.py (look, runtime, renderers, content fixes) and swaps in:
  - build/fl_es/es_*.json: Spanish text for every slide (same ids as slides.json)
  - Spanish worked examples, quick checks, labels and cover below
  - city locked to Florida, Milwaukee variants removed
Writes retreat-2027-fl-day-1.html and retreat-2027-fl-day-2.html. The Milwaukee decks are untouched.
"""
import copy
import glob
import importlib.util
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('build_deck', os.path.join(HERE, 'build_deck.py'))
bd = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bd)

esc, hl, rich, attr, city = bd.esc, bd.hl, bd.rich, bd.attr, bd.city

# ---------------------------------------------------------------- slide text
EN = {s['id']: copy.deepcopy(s) for s in bd.SLIDES}
ES = {}
for f in sorted(glob.glob(os.path.join(HERE, 'fl_es', 'es_*.json'))):
    for e in json.load(open(f, encoding='utf-8')):
        ES[e['id']] = e
missing = [s['id'] for s in bd.SLIDES if s['type'] not in ('Break', 'Lunch') and s['id'] not in ES]
if missing:
    raise SystemExit(f'No Spanish for: {missing}')
for s in bd.SLIDES:
    e = ES.get(s['id'])
    if not e:
        continue
    for f in ('onScreen', 'visual', 'notes', 'activity', 'workbook', 'blockTitle'):
        v = bd.clean(e.get(f, s[f]))
        s[f] = bd.strip_q(v) if f == 'onScreen' else v
    if s['workbook'].lower() in ('ninguno', 'ninguna', 'nada'):
        s['workbook'] = 'none'

# ---------------------------------------------------------------- lesson-to-lesson transitions
# Appended to the last slide of a lesson that had no handoff to the next one.
TRANSITION = {
    'D1-05': 'Transición: "Y vamos a empezar justo por ahí, por la cabeza. Por esa frase que todos hemos dicho alguna vez."',
    'D1-37': 'Transición: "Ya tienes el número y sabes por quién lo haces. Pero un número sin calendario es un deseo. Vamos a ver tu semana."',
    'D1-64': 'Transición: "Ya sabes lo que representas. Ahora, cuando alguien te busca en Google o en Instagram antes de llamarte, ¿eso es lo que encuentra? Vamos a tu vitrina."',
    'D1-110': 'Transición: "Antes de irnos, vamos a cerrar el día juntos."',
    'D2-03': 'Transición: "Empezamos por la primera: la atención. Si nadie te ve, nada de lo demás pasa."',
    'D2-36': 'Transición: "La máquina está lista. Pero un anuncio le habla a una sola persona. Vamos a conocer a esa persona."',
    'D2-51': 'Transición al almuerzo: "Almuerzo. Cuando volvamos, el lead ya contestó. Vamos a ver qué necesita un buyer de ti, desde la primera llamada hasta las llaves."',
    'D2-61': 'Transición: "Eso es cuando todo sale bien. Ahora vamos a practicar lo que te dicen cuando no quieren agendar."',
    'D2-67': 'Transición: "Ya tienes la cita. Ahora, ¿qué pasa cuando el buyer se sienta contigo? La reunión Zero to 45."',
    'D2-92': 'Transición: "Ya conseguiste la cita con el seller. Ahora: qué dices en la llamada, cómo te preparas y qué pasa en la mesa."',
    'D2-101': 'Transición: "Basta de escuchar. Vamos a hacerlo en vivo, en grupos de 3."',
    'D2-106': 'Transición: "Firmaste el listing. Ahora arranca el reloj: lo que haces en las primeras 48 horas."',
    'D2-110': 'Transición: "Ese es todo el sistema. Ahora lo ponemos en una sola página, para que sepas dónde mirar cuando algo se pegue."',
    'D2-116': 'Transición: "Queda una cosa. Ayer, bien temprano, escribiste algo y lo sellaste."',
}
REPLACE_TRANSITION = {
    'D2-75': ('Transición al receso.', 'Transición: "Break. Cuando volvamos, salimos a la calle: showings, ofertas y llaves."'),
}
# Said first on the slide right after a break or lunch.
WELCOME_BACK = {
    'D1-29': 'Al regresar del break: "Bienvenidos de vuelta. Antes del break miramos atrás con números. Ahora miramos para adelante."',
    'D1-46': 'Al regresar del almuerzo: "Bienvenidos de vuelta. Ya tienes el número y tu semana. Esta tarde hablamos de la persona que lo alcanza."',
    'D1-74': 'Al regresar del break: "Bienvenidos de vuelta. Tu vitrina ya está en orden. Ahora: qué publicas."',
    'D2-32': 'Al regresar del break: "Bienvenidos de vuelta. Lo orgánico trae a la gente que ya te conoce. El motor trae a la que no."',
    'D2-53': 'Al regresar del almuerzo: "Bienvenidos de vuelta. Pregunta rápida para despertar el salón."',
    'D2-77': 'Al regresar del break: "Bienvenidos de vuelta. A la calle."',
}
for sid, line in TRANSITION.items():
    assert 'Transición' not in ES[sid]['notes'] and 'Puente' not in ES[sid]['notes'], sid
    ES[sid]['notes'] = ES[sid]['notes'].rstrip() + '\n\n' + line
for sid, (old, new) in REPLACE_TRANSITION.items():
    assert old in ES[sid]['notes'], sid
    ES[sid]['notes'] = ES[sid]['notes'].replace(old, new)
for sid, line in WELCOME_BACK.items():
    ES[sid]['notes'] = line + '\n\n' + ES[sid]['notes']
for s in bd.SLIDES:
    if s['id'] in ES:
        s['notes'] = bd.clean(ES[s['id']]['notes'])

VARIANT = {
    'ladder ping-pong': 'Ping-pong en escalera', 'movement': 'Muévete', 'movement: dot vote': 'Muévete: voto con puntos',
    'movement: four corners': 'Muévete: cuatro esquinas', 'movement: gallery walk': 'Muévete: galería',
    'movement: human bar chart': 'Muévete: gráfica humana', 'movement: speed rounds': 'Muévete: rondas rápidas',
    'movement: stall ping-pong': 'Muévete: ping-pong de excusas', 'pair share': 'En parejas', 'quick-fire': 'Rapidito',
    'role play in threes': 'Role play en tríos', 'role play': 'Role play', 'table challenge': 'Reto por mesa',
    'poll': 'Encuesta', 'table whip': 'Ronda por mesa', 'the rule': 'La regla', 'live demo': 'Demo en vivo',
}
TYPE_ES = {'Activity': 'Actividad', 'Activity setup': 'Preparar actividad', 'Big number': 'Número grande',
           'Big question': 'Pregunta grande', 'Commitment': 'Compromiso', 'Contrast': 'Contraste',
           'Image + headline': 'Imagen + titular', 'Simple framework': 'Marco simple', 'Story prompt': 'Historia',
           'Workbook pointer': 'Al libro', 'Workbook pointer + activity': 'Al libro + actividad', 'Worked example': 'Ejemplo resuelto'}


def raw_es(raw):
    m = re.match(r'^(.*?)(?: \((.*)\))?$', raw)
    base, var = m.group(1), m.group(2)
    out = TYPE_ES.get(base, base)
    return f'{out} ({VARIANT.get(var, var)})' if var else out


def variant(s):
    m = re.search(r'\(([^)]*)\)', EN[s['id']]['rawType'])
    return VARIANT.get(m.group(1), m.group(1)) if m else ''


def timer_sec(s):
    """Timers come from the English source, so the clock never depends on wording."""
    return ORIG_TIMER(EN[s['id']])


def wb_ref(s):
    _, page = ORIG_WB(EN[s['id']])
    wm = re.search(r'^(.*?)\s*p\.\s?(\d+)', s['workbook'])
    book = wm.group(1).strip() if wm else ''
    return book, page or (wm.group(2) if wm else '')


def strip_meta(t):
    t = re.sub(r'(?:P[áa]gina|P[áa]g\.)\s*\d+\.\s*', '', t)
    t = re.sub(r'\s*\b\d+ minutos?( cada (uno|una|ronda)| por ronda)?\.', '', t, flags=re.I)
    t = re.sub(r'\s*\b\d+ segundos( cada (uno|una))?\.', '', t)
    return t.strip()


SCRIPT = {}
for f in sorted(glob.glob(os.path.join(HERE, 'fl_es', 'script_*.json'))):
    for e in json.load(open(f, encoding='utf-8')):
        SCRIPT[e['id']] = e['script']


BOOK = json.load(open(os.path.join(HERE, 'fl_es', 'booklet_pages.json'), encoding='utf-8'))
_LAST = {'day': None, 'ref': None}


def booklet_refs(s):
    """[(section, page)] from the English workbook field, in the order named."""
    w = EN[s['id']]['workbook']
    refs = []
    for m in re.finditer(r'(Opening|Open the Mind|Identity|Personal brand|Seguimiento|Social media|El motor|Buyers|Listings|Recap)\s*p\.\s?(\d+)', w):
        refs.append((m.group(1), int(m.group(2))))
    return refs


def booklet_head(s):
    """Where the room is in the printed booklet: 'Open the Mind · p.6 de 16 · Exercise · ...'."""
    if _LAST['day'] != s['day']:
        _LAST.update(day=s['day'], ref=None)
    refs = booklet_refs(s)
    w = EN[s['id']]['workbook']
    if not refs and re.search(r'Day 2 cover', w):
        _LAST['ref'] = 'la portada del Día 2'
        return 'Libro: portada del Día 2 (From knowing to doing)'
    m = re.search(r'Section cover (\d+)\s*\(([^)]*)\)', w)
    if not refs and m:
        _LAST['ref'] = f'la portada de {m.group(2)}'
        return f'Libro: portada de sección {m.group(1)} · {m.group(2)}'
    if not refs:
        return f"Libro: siguen en {_LAST['ref']}" if _LAST['ref'] else 'Libro: cerrado'
    out = []
    for sec, page in refs:
        b = BOOK.get(f'{sec}|{page}')
        out.append(f"{sec} · p.{page} de {b['total']} · {b['title']}" if b else f'{sec} · p.{page}')
    _LAST['ref'] = f'{refs[-1][0]} p.{refs[-1][1]}'
    return 'Libro: ' + ' + '.join(out)


def notes_for(s, extra_cues=()):
    """Booklet page and time on top, then the word-for-word script (cues in it start with '> ')."""
    mins = s['minutes']
    head = f"{booklet_head(s)} · {int(mins) if mins == int(mins) else mins} min"
    if s['id'] in SCRIPT:
        cues = [c for c in extra_cues if 'slot' not in c]
        return '\n'.join([f'> {head}'] + [f'> {c}' for c in cues]) + '\n\n' + SCRIPT[s['id']].replace('---', '-')
    cues = [f'> {head}'] + [f'> {c}' for c in extra_cues]
    if s['activity']:
        cues.append(f"> Actividad: {s['activity']}")
    return '\n'.join(cues) + '\n\n' + s['notes']


def foot(s):
    return f'<div class="foot"><span>Retiro de Agentes 2027 · Paso a paso.</span><span>{esc(s["blockTitle"])}</span></div>'


def sample_tag():
    return '<span class="tag sample-tag">Ejemplo · inventado</span>'


def worked(s, body, h=None):
    t = h or s['onScreen']
    inner = (f'<div class="frame"><div class="meta">{sample_tag()}</div><div class="head">{bd.eyebrow(s, s["blockTitle"] + " · Ejemplo resuelto")}'
             f'<h2 class="reveal d1">{bd.headline(t)}</h2></div><div class="body">{body}</div>{foot(s)}</div>')
    return bd.section(s, 'slide--worked bone', inner)


ORIG_TIMER, ORIG_WB, ORIG_FRAMEWORK = bd.timer_sec, bd.wb_ref, bd.r_framework


def r_framework(s):
    if s['id'] == 'D1-11':
        t = s['onScreen'].split(' / ')[-1].strip()
        inner = (f'<div class="frame center">{bd.eyebrow(s, "La regla · dos días")}'
                 f'<h1 class="reveal d1 s2">{bd.headline(t)}</h1>{foot(s)}</div>')
        return bd.section(s, 'slide--statement dark', inner)
    return ORIG_FRAMEWORK(s)


# ---------------------------------------------------------------- worked examples (Florida, Spanish)
def W_D1_25(s):
    body = ('<div class="row-sheet reveal d1"><div><p class="k">Fuente</p><p class="v">Open houses</p></div>'
            '<div><p class="k">Closings</p><p class="v">3</p></div><div><p class="k">GCI</p><p class="v">$21,000</p></div>'
            '<div><p class="k">Costo</p><p class="v">$450</p></div></div>'
            f'<p class="calc reveal d2">$21,000 ÷ $450 = {hl("como 47 a 1")}</p>')
    return worked(s, body)


def W_D1_32(s):
    body = ('<p class="calc wrong reveal d1"><s>$82,400 ÷ 75 = $1,099</s></p>'
            '<p class="calc reveal d2">$82,400 ÷ <span class="circ">0.75</span> = <b class="g">$109,867</b></p>'
            '<p class="note reveal d3">¿Te quedas con el 75%? Divide entre 0.75. Ese es el GCI que necesitas.</p>')
    return worked(s, body)


def W_D1_48(s):
    body = (f'<div class="card quote reveal d1"><p class="k">Soy el agente que…</p>'
            f'<p class="qt">{hl("le devuelve la llamada")} a cada lead antes de las 7 PM, aunque haya juego.</p></div>')
    return worked(s, body)


def W_D1_61(s):
    body = ('<div class="g2 cities stagger">'
            '<div class="card c-fl"><p class="k">Poinciana</p><p class="qt">Ayudo a los que alquilan en Poinciana a convertir su renta en un pago que es suyo.</p>'
            '<p class="eg">Lo pruebo con una hoja de pago antes de ver casas.</p></div>'
            '<div class="card"><p class="k">Kissimmee</p><p class="qt">Ayudo a familias en Kissimmee a mudarse a su primera casa sin vaciar sus ahorros.</p>'
            '<p class="eg">Lo pruebo con un plan de costos por escrito antes del pre-approval.</p></div></div>')
    return worked(s, body)


def W_D1_75(s):
    rows = [('La casa', 'Casa con piscina, Kissimmee'),
            ('El problema', 'La piscina verde en las fotos viejas'),
            ('El arreglo', 'La limpiamos y volvimos a tirar fotos al atardecer'),
            ('El resultado', 'Under contract en una semana')]
    body = '<ol class="steps story4 stagger">' + ''.join(
        f'<li><span class="n">{i}</span><span><b class="k">{a}</b> {esc(f)}</span></li>' for i, (a, f) in enumerate(rows, 1)) + '</ol>'
    return worked(s, body)


def W_D1_107(s):
    rows = [('Leads', 220, ''), ('Conversaciones', 90, '41%'), ('Citas', 36, '40%'), ('Se dieron', 27, '75%'),
            ('Firmados', 14, '52%'), ('Cerrados', 11, '79%')]
    out = []
    for name, n, pct in rows:
        low = pct == '40%'
        p = f'<span class="pct{" circ" if low else ""}">{pct}</span>' if pct else '<span class="pct"></span>'
        out.append(f'<li{" class=low" if low else ""}><span class="fn">{name}</span><span class="bar" style="--w:{n / 220:.3f}"><b>{n}</b></span>{p}</li>')
    body = '<ul class="funnel stagger">' + ''.join(out) + '</ul><p class="note reveal d3">El hoyo es el porciento más bajo: de conversación a cita.</p>'
    return worked(s, body)


def W_D2_11(s):
    rows = [('Cuotas de HOA', 'Todo el mundo dice que huyas de los HOA. Aquí te digo cuándo le recomiendo uno a un buyer.'),
            ('Contribución sobre la propiedad', 'Si estás peleando tu tasación sin esto, para.')]
    body = '<div class="rebuild stagger">' + ''.join(
        f'<div class="rb"><p class="rb-a"><span class="k">Aburrido</span>{esc(a)}</p><span class="arr">→</span><p class="rb-b"><span class="k">Rehecho</span>"{esc(b)}"</p></div>'
        for a, b in rows) + '</div>'
    return worked(s, body)


def W_D2_18(s):
    hooks = [('Opinión fuerte', 'Opinión impopular: los closing costs no son lo que da miedo.'),
             ('Mito', 'Todo el mundo dice que el seller paga los closing costs. No siempre.'),
             ('Historia', 'Casi pierdo un buyer en la mesa de closing por esto.')]
    body = ('<p class="k reveal">Tema: closing costs</p><div class="g3 stagger">' + ''.join(
        f'<div class="card"><p class="k">{a}</p><p class="qt sm">"{esc(b)}"</p></div>' for a, b in hooks) + '</div>')
    return worked(s, body)


def W_D2_25(s):
    eps = [('Ep 1', 'Lo que te dan $1,800 al mes'), ('Ep 2', 'El pronto, en serio'), ('Ep 3', 'Tu primer año, de las dos maneras')]
    body = '<div class="reels stagger">' + ''.join(
        f'<div class="reel"><p class="k">Viernes de alquilar vs. comprar · {e}</p><p class="rt">{esc(t)}</p></div>' for e, t in eps) + '</div>'
    return worked(s, body)


def W_D2_39(s):
    def card(cls, name, rows, hook):
        li = ''.join(f'<li><b>{a}</b> {esc(b)}</li>' for a, b in rows)
        return f'<div class="card {cls}"><p class="k">{name}</p><ul class="av">{li}</ul><p class="qt sm">"{esc(hook)}"</p></div>'
    a = card('c-fl', 'Buyer que alquila', [('11 PM:', 'mirando su crédito otra vez'),
                                          ('Probó:', 'una calculadora online que le dijo que no'), ('Le da miedo:', 'que el crédito lo tenga alquilando para siempre')],
             '¿Crees que tu crédito está muy bajo para comprar en Kissimmee? Vamos a verlo de verdad.')
    b = card('', 'Buyer que se muda de PR', [('11 PM:', 'viendo casas en Orlando desde Puerto Rico'),
                                             ('Probó:', 'llamar a 3 agentes que nunca contestaron'), ('Le da miedo:', 'comprar sin ver la casa en persona')],
             '¿Te mudas de Puerto Rico a Florida? Así compras sin perder un viaje.')
    return worked(s, f'<div class="g2 cities stagger">{a}{b}</div>')


def W_D2_99(s):
    rows = [('Precio de venta', '$415,000'), ('Saldo de hipoteca', '−$236,000'), ('Comisión', 'Lo acordado por escrito'),
            ('Closing costs', '−$5,200'), ('Contribuciones, prorrateadas', '−$3,100')]
    li = ''.join(f'<li><span>{a}</span><b{" class=blank" if a == "Comisión" else ""}>{b}</b></li>' for a, b in rows)
    body = f'<ul class="sheet reveal d1">{li}<li class="tot"><span>Lo que te llevas en mano</span><b class="blank-line"></b></li></ul>'
    return worked(s, body)


WORKED = {'D1-25': W_D1_25, 'D1-32': W_D1_32, 'D1-48': W_D1_48, 'D1-61': W_D1_61, 'D1-75': W_D1_75,
          'D1-107': W_D1_107, 'D2-11': W_D2_11, 'D2-18': W_D2_18, 'D2-25': W_D2_25, 'D2-39': W_D2_39, 'D2-99': W_D2_99}

# ---------------------------------------------------------------- quick checks
MC = {
    'D1-25': [dict(q='Marisol tiene dos fuentes. Portal: $1,200 de costo, 1 deal, $6,000 de GCI. Sphere: $300 de costo, 2 deals, $14,000 de GCI. ¿Cuál le devuelve más?',
                   o=['El portal, como 5 a 1', 'El sphere, como 47 a 1', 'Igual, los dos dieron deals', 'No se sabe sin más meses'], a=1,
                   why='GCI ÷ costo. $14,000 ÷ $300 es como 47. $6,000 ÷ $1,200 es 5.')],
    'D1-94': [dict(q='¿Cuál cuenta como un touch?',
                   o=['Un email automático de drip', 'Tu newsletter del mes', 'Un video text de 20 segundos que dice su nombre', 'Un like en su post'], a=2,
                   why='Un touch eres tú, en vivo o personal. Los mensajes automáticos y los likes no cuentan.')],
    'D1-97': [dict(q='Día 5. Ana no ha contestado. ¿Qué texto le mandas?',
                   o=['"¡Solo para saber cómo vas!"', '"Hola Ana, ¿alguna novedad?"',
                      '"Ana, hoy salieron 2 casas nuevas de 3 cuartos en Kissimmee. ¿Te mando los links?"', 'Esperar a que ella te escriba'], a=2,
                   why='Trae algo nuevo. Su nombre, una razón real, un sí fácil.')],
    'D2-37': [dict(q='¿Qué detalle va en tu buyer avatar?',
                   o=['Su edad', 'Su religión', 'Lo que mira en el celular a las 11 PM', 'Cuántos hijos tiene'], a=2,
                   why='La preocupación, no el dato demográfico. Y la religión o la familia nunca van en un anuncio.')],
    'D2-39': [dict(q='¿Cuál es el mejor hook?',
                   o=['"Llama al agente #1 de Central Florida"', '"¿Cansado de que la renta suba en cada lease? Vamos a ver cómo se ve un pago."',
                      '"Casas a la venta. Contáctame hoy."', '"¡Buenos intereses este mes!"'], a=1,
                   why='Nombra su problema con sus palabras y ofrece un solo paso pequeño.')],
    'D2-49': [dict(q='Día 7. Los mismos $180 en cada anuncio. Anuncio A: 20 leads, 1 cita. Anuncio B: 8 leads, 4 citas. ¿Cuál gana?',
                   o=['El A, más leads', 'El B, más citas'], a=1,
                   why='Anuncio B: $45 por cita. Anuncio A: $180. Cuenta sillas, no clicks.')],
    'D2-80': [dict(q='Esperas múltiples ofertas. ¿Qué haces primero?',
                   o=['Escribir el precio más alto', 'Llamar primero al listing agent', 'Una carta personal con foto de la familia', 'Quitar la inspección'], a=1,
                   why='Pregunta qué le importa al seller antes de escribir nada. Olvida la carta con foto, es un riesgo de Fair Housing.'),
              dict(q='El listing agent dice que el seller necesita 30 días después del closing. ¿Qué ofreces?',
                   o=['Un rent-back', 'Subir $5,000', 'Pedirle closing costs al seller', 'Una inspección más corta'], a=0,
                   why='Facilidad. Resuélvele su problema real y puedes ganar sin ser el que más paga.')],
    'D2-110': [dict(q='Tres showings. Ningún feedback después de 24 horas. ¿Qué haces?',
                    o=['Esperar, están ocupados', 'Llamar a cada agente del showing', 'Mandarle al seller cuántos showings hubo', 'Bajar el precio'], a=1,
                    why='Que no haya noticias también requiere una llamada. Busca el feedback y llévale números al seller.')],
}
assert set(MC) == set(bd.MC) and all(len(MC[k]) == len(bd.MC[k]) for k in MC)


def r_mc(s, mc, k):
    sid = f'{s["id"]}Q{k}' if k > 1 else f'{s["id"]}Q'
    opts = ''.join(
        f'<li class="opt{" ans" if i == mc["a"] else ""}"><b>{"ABCD"[i]}</b><span>{esc(o)}</span></li>'
        for i, o in enumerate(mc['o']))
    letters = "ABCD"[:len(mc["o"])]
    hands = ' '.join(f'¿Quién dice {x}?' for x in letters)
    notes = (f'> Pregunta rápida · Libro: siguen en {_LAST["ref"] or "cerrado"} · Respuesta: {"ABCD"[mc["a"]]}\n\n'
             f'Pregunta rápida. {mc["q"]}\n\n'
             + '\n'.join(f'{x}: {o.strip(chr(34))}.' if not o.endswith(('.', '?', '!', '"')) else f'{x}: {o.strip(chr(34))}' for x, o in zip(letters, mc['o']))
             + f'\n\nManos arriba. {hands}\n\n> Cuenta las manos. Clic para revelar.\n\n'
             f'La respuesta es la {"ABCD"[mc["a"]]}. {mc["why"]}')
    inner = (f'<div class="frame mc"><div class="meta"><span class="tag">Manos arriba</span></div><div class="head">'
             f'{bd.eyebrow(s, s["blockTitle"] + " · Pregunta rápida")}<h2 class="reveal d1 mc-q">{esc(mc["q"])}</h2></div>'
             f'<div class="body"><ol class="opts n{len(mc["o"])} stagger">{opts}</ol>'
             f'<p class="why frag"><b>{"ABCD"[mc["a"]]}.</b> {esc(mc["why"])}</p></div>{foot(s)}</div>')
    return (f'<!-- {sid} -->\n<section class="slide slide--mc bone" data-slide-id="{sid.lower()}" data-notes="{attr(notes)}">\n'
            f'{inner}\n</section>\n')


POLLS = {'D1-92': ['5 min', '1 hora', 'El mismo día', 'Mañana'],
         'D2-23': ['Pánico diario', 'Una vez a la semana', 'Cuando me acuerdo'],
         'D2-77': ['10', '20', '30 o más']}
BIGNUM_CAP = {'D1-24': 'Página de ejemplo: dólares de sphere de vuelta por cada dólar gastado',
              'D1-93': 'Touches personales en cuatro meses vs. donde la mayoría de los agentes para',
              'D2-54': 'Días del primer clic a las llaves',
              'D2-98': 'Seis meses esperando, en el ejemplo',
              'D2-107': 'Florida · pregúntame, las reglas del MLS cambian'}

# ---------------------------------------------------------------- cover, film, learn
COVER_FL = bd.COVER1
for a, b in [('Agent Retreat · 2027 plan · Day 1', 'Retiro de Agentes · Plan 2027 · Día 1'),
             ('Two days. One mindset. One plan. The systems to run it.', 'Dos días. Una mentalidad. Un plan. Los sistemas para correrlo.')]:
    assert a in COVER_FL, a
    COVER_FL = COVER_FL.replace(a, b)
COVER_FL = re.sub(r'<h1 class="reveal d1">.*?</h1>', f'<h1 class="reveal d1">Construye el año<br>antes de que el año<br>{hl("te construya a ti.")}</h1>',
                  COVER_FL, count=1, flags=re.S)
COVER_FL = re.sub(r'<[^<>]*>[^<>]*Milwaukee · Nov 19 to 20, 2026[^<>]*</[^<>]*>', '', COVER_FL, count=1)
COVER_FL = COVER_FL.replace('Florida · Dec 3 to 4, 2026', 'Florida · 3 y 4 de diciembre, 2026')
COVER_FL = re.sub(r'data-notes=".*?"', 'data-notes="' + attr(
    '> Portada arriba mientras la gente entra y se sienta.\n\n'
    'No saludes todavía. Cuando el salón esté listo, haz clic: el saludo va en la próxima.') + '"', COVER_FL, count=1, flags=re.S)


def cover2():
    c = COVER_FL.replace('data-slide-id="d1-cover"', 'data-slide-id="d2-cover"')
    c = c.replace('Retiro de Agentes · Plan 2027 · Día 1', 'Retiro de Agentes · Plan 2027 · Día 2')
    c = re.sub(r'data-notes=".*?"', 'data-notes="' + attr(
        '> Portada arriba mientras la gente entra y se sienta.\n\n'
        'No saludes todavía. Cuando el salón esté listo, haz clic: el saludo va en la próxima. '
        'Hoy el plan es: redes sociales, el motor, buyers, listings. Que tengan los libros abiertos.') + '"', c, count=1, flags=re.S)
    c = re.sub(r'<h1 class="reveal d1">.*?</h1>', f'<h1 class="reveal d1">De saber<br>a {hl("hacer.")}</h1>', c, count=1, flags=re.S)
    c = re.sub(r'<p class="lead reveal d2">.*?</p>', '<p class="lead reveal d2">Redes sociales. El motor. Buyers. Listings.</p>', c, count=1)
    return '<!-- D2 cover -->\n' + c + '\n'


FILM_ES = [('Every snowflake is different.', 'Cada copo de nieve es diferente.'),
           ('Every one forms the same way.', 'Todos se forman igual.'),
           ('Unique, yes.', 'Único, sí.'), ('Exempt, no.', 'Exento, no.'),
           ("Beat 1: sky only. Let it play. Don&#x27;t talk over it.", 'Parte 1: solo el cielo. Déjalo correr. No hables encima.'),
           ("Beat 1: sky only. Let it play. Don't talk over it.", 'Parte 1: solo el cielo. Déjalo correr. No hables encima.'),
           ('Beat 2 (click): one flake comes forward. Say:', 'Parte 2 (clic): un copo pasa al frente. Di:'),
           ('Beat 3 (click): two more join. Say:', 'Parte 3 (clic): se unen dos más. Di:'),
           ('Beat 4 (click):', 'Parte 4 (clic):'),
           ('Let the snap land. Say nothing for 3 seconds.', 'Deja que caiga el golpe. No digas nada por 3 segundos.')]


def r_film(s):
    out = ORIG_FILM(s)
    out = out.replace('<h2 data-b="2">No two alike.</h2>', '<h2 data-b="2">No hay dos iguales.</h2>')
    for a, b in FILM_ES:
        out = out.replace(a, b)
    return out


LEARN_ES = [('Seguimiento · Lesson 3 of 5 · The first 7 days', 'Seguimiento · Lección 3 de 5 · Los primeros 7 días'),
            ('Call in 5 minutes.', 'Llama en 5 minutos.'), ('Then every day for 7 days.', 'Después, todos los días por 7 días.'),
            ('MOST AGENTS QUIT HERE', 'AQUÍ SE RINDE LA MAYORÍA'), ('>TOUCHES<', '>TOUCHES<'),
            ('Call in 5 min', 'Llama en 5 min'), ('Evening call', 'Llamada en la noche'), ('Morning call', 'Llamada en la mañana'),
            ('3 homes text', 'Texto con 3 casas'), ('Midday call', 'Llamada al mediodía'), ('DM for ad leads', 'DM para leads de anuncios'),
            ('Days 4 to 6', 'Días 4 al 6'), ('1 call a day', '1 llamada al día'), ('New time each day', 'Hora distinta cada día'),
            ('Voicemail on call 4', 'Voicemail en la llamada 4'), ('Two-times text', 'Texto de dos opciones'),
            ("Counts: calls, texts, video texts, voicemails, your own DMs. Emails and automatic messages don't.",
             'Cuenta: llamadas, textos, video texts, voicemails, tus propios DMs. Los emails y los mensajes automáticos no.'),
            ('>Video text<', '>Video text<'), ('>Text<', '>Texto<'), ('>Call<', '>Llamada<')]


def r_r04(s):
    out = ORIG_R04(s)
    for a, b in LEARN_ES:
        out = out.replace(a, b)
    out = re.sub(r'>DAY (\d)<', r'>DÍA \1<', out)
    out = re.sub(r'>Day (\d)<', r'>Día \1<', out)
    out = re.sub(r'data-notes="> (\S+) · ([^\n]*)\n> Let the clip run once\. Point to day 3: most agents quit here\.',
                 r'data-notes="> \1 · \2\n> Deja correr el clip una vez. Señala el día 3: aquí se rinde la mayoría.', out)
    return out


ORIG_FILM, ORIG_R04 = bd.r_film, bd.r_r04


def r_pointer(s):
    t = s['onScreen']
    book, page = wb_ref(s)
    rest = strip_meta(t)
    en = EN[s['id']]
    sec = timer_sec(s) if 'activity' in en['rawType'] or re.search(r'minutes?\.', en['onScreen']) else 0
    big = f'<p class="wbp-n">p.&#8239;{page}</p>' if page else ''
    inner = (f'<div class="frame center"><div class="meta"><span class="tag">Abre el libro</span>{bd.timer(sec)}</div>'
             f'{bd.eyebrow(s, book or s["blockTitle"])}<div class="wbp reveal d1">{big}'
             f'<h2>{bd.headline(rest)}</h2></div>{foot(s)}</div>')
    return bd.section(s, 'slide--wbp bone', inner)

# ---------------------------------------------------------------- patch the module
for name, fn in dict(variant=variant, timer_sec=timer_sec, wb_ref=wb_ref, strip_meta=strip_meta, notes_for=notes_for,
                     foot=foot, sample_tag=sample_tag, worked=worked, r_framework=r_framework, r_mc=r_mc,
                     cover2=cover2, r_film=r_film, r_r04=r_r04, r_pointer=r_pointer).items():
    setattr(bd, name, fn)
bd.WORKED.clear()
bd.WORKED.update(WORKED)
bd.MC.clear()
bd.MC.update(MC)
bd.POLLS.clear()
bd.POLLS.update(POLLS)
bd.BIGNUM_CAP.clear()
bd.BIGNUM_CAP.update(BIGNUM_CAP)
bd.COVER1 = COVER_FL

# Labels written inline in the renderers.
LABELS = [
    ('<p class="k">Not this</p>', '<p class="k">Esto no</p>'), ('<p class="k">This</p>', '<p class="k">Esto sí</p>'),
    ('<span class="tag">Hands up</span>', '<span class="tag">Manos arriba</span>'),
    ('<span class="tag amber">Move</span>', '<span class="tag amber">Muévete</span>'),
    ('<span class="tag">Commit</span>', '<span class="tag">Compromiso</span>'),
    ('<span class="tag">Do it</span>', '<span class="tag">Hazlo</span>'),
    ('<span class="tag">Live</span>', '<span class="tag">En vivo</span>'),
    ('<span class="tag">Open the book</span>', '<span class="tag">Abre el libro</span>'),
    ('<p class="eyebrow reveal">Story</p>', '<p class="eyebrow reveal">Historia</p>'),
    ('<p class="eyebrow reveal">Live demo</p>', '<p class="eyebrow reveal">Demo en vivo</p>'),
    ('Click to play', 'Clic para ver'), ('Dramatization · made-up names', 'Dramatización · nombres inventados'),
    ('<span>Section</span>', '<span>Sección</span>'),
    ('<p class="eyebrow reveal">Workbook · ', '<p class="eyebrow reveal">Libro · '),
    ('<h2 class="reveal d1">Four corners</h2>', '<h2 class="reveal d1">Cuatro esquinas</h2>'),
]


def localize(out):
    for a, b in LABELS:
        out = out.replace(a, b)
    out = re.sub(r'<i>of (\d+)</i>', r'<i>de \1</i>', out)
    out = re.sub(r'(<p class="op-chip reveal">)Section ', r'\1Sección ', out)
    out = re.sub(r'(<p class="eyebrow reveal">Libro · [^<]*?)\bPage (\d+)', r'\1Página \2', out)
    out = re.sub(r'(data-sec="\d+">)(\d+) SEC<', r'\1\2 SEG<', out)
    out = re.sub(r'Photo slot: add (\S+) and rebuild\.', r'Espacio para foto: añade \1 y reconstruye.', out)
    out = re.sub(r'Story slot: tell it live, or drop (\S+) and rebuild\.', r'Espacio para historia: cuéntala en vivo, o añade \1 y reconstruye.', out)
    # Florida only: drop Milwaukee variants anywhere they remain.
    out = re.sub(r'<span class="city-mke">.*?</span>', '', out)
    out = out.replace('<html lang="en">', '<html lang="es">')
    return out


CITY_HEAD_FL = "<script>document.documentElement.setAttribute('data-city','fl');window.cityCycle=function(){};</script>"
bd.CITY_HEAD = CITY_HEAD_FL

DAYS = {
    'D1': dict(file='retreat-2027-fl-day-1.html', title='Día 1 · Abre la mente. Pon la meta.', session='1', date='2026-12-03'),
    'D2': dict(file='retreat-2027-fl-day-2.html', title='Día 2 · Construye la máquina.', session='2', date='2026-12-04'),
}


def renumber(out):
    """Drop outline ids (D1-25) from footers; the booklet page is the reference now."""
    return re.sub(r'(<div class="foot"><span>[^<]*</span><span>[^<]*?) · D[12]-\d+</span>', r'\1</span>', out)


def build(day):
    bd.DAYS = {day: DAYS[day]}
    f, n = bd.build(day)
    p = os.path.join(bd.PRES, f)
    out = open(p, encoding='utf-8').read()
    out = out.replace('| 2027 Agent Retreat</title>', '| Retiro de Agentes 2027 · Florida</title>')
    out = out.replace('content="2027 Agent Retreat"', 'content="Retiro de Agentes 2027 · Florida"')
    out = localize(out)
    out = renumber(out)
    open(p, 'w', encoding='utf-8').write(out)
    return f, n


if __name__ == '__main__':
    for d in ('D1', 'D2'):
        f, n = build(d)
        print(f'{f}: {n} slides')
