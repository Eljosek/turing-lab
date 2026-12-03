import { useEffect, useMemo, useRef, useState } from 'react';
import { AnimatePresence, motion } from 'framer-motion';
import machinesData from './data/machines.json';
import { simulate, type Machine, type SimResult } from './lib/engine';
import StateGraph from './components/StateGraph';
import TuringDiagram from './components/TuringDiagram';
import TransitionPanel from './components/TransitionPanel';

const MACHINES = machinesData as unknown as Machine[];
const sym = (s: string) => (s === '_' ? '□' : s);

const GROUP = 'Grupo Octopus';
const TEAM = ['Darwin Tovar', 'Felipe Gonzales', 'Jose Herrera', 'Cristian Pescador'];

const CASES: Record<string, { input: string; label: string; expect: boolean }[]> = {
  E1_anbn: [
    { input: 'aabb', label: 'dos aes, dos bes', expect: true },
    { input: 'aaabbb', label: 'tres aes, tres bes', expect: true },
    { input: 'aab', label: 'sobran aes', expect: false },
    { input: 'abab', label: 'orden incorrecto', expect: false },
  ],
  E2_palindromo: [
    { input: '0110', label: 'espejo completo', expect: true },
    { input: '1001', label: 'espejo completo', expect: true },
    { input: '0011', label: 'no es espejo', expect: false },
    { input: '010', label: 'longitud impar', expect: false },
  ],
  E3_suma: [
    { input: '111+11', label: '3 + 2 = 5', expect: true },
    { input: '1+1', label: '1 + 1 = 2', expect: true },
    { input: '11+111', label: '2 + 3 = 5', expect: true },
  ],
  E4_0n1n2n: [
    { input: '001122', label: 'n = 2', expect: true },
    { input: '000111222', label: 'n = 3', expect: true },
    { input: '00112', label: 'faltan doses', expect: false },
  ],
};

const TIMELINE = [
  {
    year: '1900–1930',
    title: 'El problema de la decisión',
    body: 'Hilbert formula el Entscheidungsproblem: ¿existe un procedimiento general que determine si una fórmula de primer orden es un teorema? Un sí resolvería las leyes de la aritmética y la consistencia de los axiomas.',
    tag: 'El problema que llevó a Turing',
  },
  {
    year: '1931',
    title: 'Los teoremas de Gödel',
    body: 'Gödel demuestra que todo sistema suficientemente rico tiene enunciados que no se pueden probar dentro del sistema, y que no son decidibles por medios internos. La dream de la máquina universal empieza a tambalear.',
    tag: 'Indecidibilidad',
  },
  {
    year: '1936',
    title: 'On Computable Numbers',
    body: 'Alan Turing publica "On Computable Numbers, with an Application to the Entscheidungsproblem". Define un modelo de cómputo abstracto: una cinta infinita, un cabezal que lee y escribe, y un control finito de estados. Demuestra que ese modelo no puede resolver el Entscheidungsproblem y que toda función computable se puede describir con él.',
    tag: 'Nace la máquina de Turing',
  },
  {
    year: '1936',
    title: 'Church y el cálculo lambda',
    body: 'Alonzo Church introduce el cálculo lambda y demuestra que tampoco resuelve el problema de decisión. Turing y Church llegan a la misma conclusión por caminos distintos; hoy se habla de la tesis de Church-Turing.',
    tag: 'Convergencia independiente',
  },
  {
    year: '1948',
    title: 'Shannon y las máquinas de Turing',
    body: 'Claude Shannon publica "A Mathematical Theory of Communication" y describe la máquina de Turing como un modelo de la máquina de escribir: cinta conzerwaciones, cabezal de lectura y escritura. La abstracción se vuelve intuitiva y también analizable.',
    tag: 'El modelo se vuelve intuitivo',
  },
  {
    year: '1950',
    title: 'El problema de halting',
    body: 'Turing demuestra el teorema de halting: no existe un algoritmo general que decida si cualquier programa terminará o se detendrá en un bucle infinito. Es la demostración más directa de los límites de la computación.',
    tag: 'Límites demostrados',
  },
  {
    year: '1956',
    title: 'La jerarquía de Chomsky',
    body: 'Noam Chomsky clasifica los lenguajes formales en cuatro niveles según el tipo de autómata que los reconoce. Las máquinas de Turing ocupan el nivel más alto: todo lo que una MT reconoce, lo reconoce también una gramática sin restricciones.',
    tag: 'Conexión con la jerarquía',
  },
];

const COMPARE = [
  {
    modelo: 'Autómata finito determinista',
    memoria: 'finita (estados)',
    cinta: 'no tiene',
    reconoce: 'Tipo 3 — regulares',
    limite: 'No cuenta. No puede emparejar cantidades.',
  },
  {
    modelo: 'Autómata de pila',
    memoria: 'pila LIFO',
    cinta: 'entrada de solo lectura',
    reconoce: 'Tipo 2 — independientes del contexto',
    limite: 'La pila es ciega: no puede mirar dos posiciones.',
  },
  {
    modelo: 'Máquina de Turing',
    memoria: 'cinta infinita',
    cinta: 'lectura y escritura',
    reconoce: 'Tipo 0 — recursivamente enumerables',
    limite: 'El enunciado de halting muestra que no todo es decidible.',
  },
];

export default function App() {
  const [tab, setTab] = useState<'contexto' | 'laboratorio' | 'equipo'>('contexto');
  const [mid, setMid] = useState('E1_anbn');
  const machine = useMemo(() => MACHINES.find((m) => m.id === mid)!, [mid]);
  const [input, setInput] = useState('aaabbb');
  const [tapeInputs, setTapeInputs] = useState<string[]>(['aaabbb']);
  const [result, setResult] = useState<SimResult | null>(null);
  const [resultFor, setResultFor] = useState<string>('');
  const [cursor, setCursor] = useState(0);
  const [playing, setPlaying] = useState(false);
  const [speed, setSpeed] = useState(5);
  const [voice, setVoice] = useState(false);
  const [selState, setSelState] = useState<string | null>(null);
  const [quizPick, setQuizPick] = useState<number | null>(null);
  const [quizState, setQuizState] = useState<'idle' | 'ok' | 'no'>('idle');
  const [cmpB, setCmpB] = useState('E4_0n1n2n');
  const [cmpOut, setCmpOut] = useState('');
  const [apiOk, setApiOk] = useState<boolean | null>(null);
  const [apiBase] = useState<string>(import.meta.env.VITE_API_URL ?? '');
  const timer = useRef<number | null>(null);
  const tapeRef = useRef<HTMLDivElement>(null);

  // La API puede estar desplegada en el mismo origen (/api) o en otro host.
  useEffect(() => {
    fetch(`${apiBase}/api/health`)
      .then((r) => setApiOk(r.ok))
      .catch(() => setApiOk(false));
  }, [apiBase]);

  useEffect(() => {
    const k = machine.type === 'multi' ? machine.num_tapes : 1;
    const s = CASES[mid]?.[1]?.input ?? '';
    setInput(s);
    setTapeInputs(Array.from({ length: k }, (_, i) => (i === 0 ? s : '')));
    setResult(null); setResultFor(''); setCursor(0); setPlaying(false); setSelState(null); setQuizState('idle'); setQuizPick(null);
  }, [mid, machine.type, machine.num_tapes]);

  const run = (inp?: string) => {
    const k = machine.type === 'multi' ? machine.num_tapes : 1;
    const vals = inp !== undefined
      ? Array.from({ length: k }, (_, i) => (i === 0 ? inp : tapeInputs[i] ?? ''))
      : (machine.type === 'multi' ? tapeInputs : [input]);
    setCursor(0); setPlaying(false); setQuizState('idle'); setQuizPick(null);

    // 1) Respuesta inmediata con el motor local: el simulador NUNCA se queda
    //    en blanco, aunque el backend no esté disponible.
    const local = simulate(machine, vals, 900);
    setResult(local); setResultFor(machine.id);

    // 2) Si el backend está disponible, se pide la traza verificada por él.
    //    Con tiempo límite: si no responde, se conserva la traza local.
    if (!apiOk) return;
    const ctrl = new AbortController();
    const timeout = window.setTimeout(() => ctrl.abort(), 4000);
    fetch(`${apiBase}/api/simulate/run`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ machine_id: machine.id, input: vals[0], inputs: vals, max_steps: 900 }),
      signal: ctrl.signal,
    })
      .then((r) => (r.ok ? r.json() : Promise.reject(new Error(`HTTP ${r.status}`))))
      .then((data) => {
        clearTimeout(timeout);
        if (data && Array.isArray(data.trace) && data.trace.length > 0) {
          setResult(data as unknown as SimResult);
          setResultFor(machine.id);
        }
      })
      .catch(() => {
        clearTimeout(timeout);
        setApiOk(false); // el backend no respondió: seguimos con el motor local
      });
  };

  const active = resultFor === machine.id ? result : null;

  useEffect(() => {
    if (playing && active && cursor < active.trace.length - 1) {
      timer.current = window.setTimeout(() => setCursor((c) => Math.min(c + 1, (active?.trace.length ?? 1) - 1)), Math.max(70, 1000 - speed * 115));
    } else if (active && cursor >= active.trace.length - 1) setPlaying(false);
    return () => { if (timer.current) clearTimeout(timer.current); };
  }, [playing, cursor, result, speed]);

  useEffect(() => {
    tapeRef.current?.querySelector('.cell.head')?.scrollIntoView({ block: 'nearest', inline: 'center', behavior: 'smooth' });
  }, [cursor]);

  useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      const tag = (e.target as HTMLElement)?.tagName;
      if (tag === 'INPUT' || tag === 'SELECT' || tag === 'TEXTAREA') return;
      if (e.code === 'Space') { e.preventDefault(); setPlaying((p) => !p); }
      if (e.key === 'ArrowRight') { e.preventDefault(); setCursor((c) => Math.min((active?.trace.length ?? 1) - 1, c + 1)); }
      if (e.key === 'ArrowLeft') { e.preventDefault(); setCursor((c) => Math.max(0, c - 1)); }
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [result]);

  const cur = active?.trace[cursor];
  const tapes = machine.type === 'multi' ? machine.num_tapes : 1;

  const graphEdges = useMemo(() => machine.transitions.map((t: any) => {
    if (machine.type === 'mono') return { from: t.state, to: t.next, label: `${sym(t.read)}→${sym(t.write)},${t.move}` };
    return { from: t.state, to: t.next, label: `${t.reads.map(sym).join('')}→${t.writes.map(sym).join('')}` };
  }), [machine]);

  const quiz = useMemo(() => {
    if (!cur) return null;
    const right = `escribir ${cur.writes.map(sym).join(' ')} y mover ${cur.moves.join(' ')}, yendo a ${cur.next_state}`;
    const opts = [
      right,
      `aceptar inmediatamente la cadena`,
      `rechazar inmediatamente la cadena`,
      `quedarse en ${cur.state} sin escribir nada`,
    ];
    return { q: `El cabezal está en el estado ${cur.state} y lee ${cur.reads.map(sym).join(' ')}. ¿Qué hace la máquina?`, opts, right };
  }, [cur]);

  const speak = (text: string) => {
    try {
      speechSynthesis.cancel();
      const u = new SpeechSynthesisUtterance(text.replace(/[`*_]/g, ' '));
      u.lang = 'es-ES'; u.rate = 1;
      speechSynthesis.speak(u);
    } catch { /* sin soporte de voz */ }
  };
  useEffect(() => { if (voice && cur) speak(cur.explanation); }, [cursor]); // eslint-disable-line

  const exportTrace = () => {
    if (!result) return;
    const md = [
      `### Traza — ${machine.id} · entrada \`${input}\``,
      `Resultado: ${active?.accepted ? 'acepta' : 'rechaza'} en ${active?.steps_taken} pasos. ${active?.reason}`,
      '',
      '| paso | estado | lee | escribe | mueve | estado siguiente |',
      '|---|---|---|---|---|---|',
      ...active!.trace.slice(0, 80).map((t) => `| ${t.step} | ${t.state} | ${t.reads.map(sym).join(' ')} | ${t.writes.map(sym).join(' ')} | ${t.moves.join(' ')} | ${t.next_state} |`),
    ].join('\n');
    navigator.clipboard?.writeText(md);
    alert('Traza copiada en Markdown.');
  };

  return (
    <div className="shell">
      <header className="masthead">
        <div className="mast-inner">
          <div className="brand">
            <span className="brand-mark">TM</span>
            <div>
              <h1>Máquinas de <em>Turing</em></h1>
              <p className="brand-sub">{GROUP} · Proyecto teórico-práctico · Gramáticas y Lenguajes Formales</p>
            </div>
          </div>
          <nav className="mainnav">
            <button className={tab === 'contexto' ? 'on' : ''} onClick={() => setTab('contexto')}>Contexto histórico</button>
            <button className={tab === 'laboratorio' ? 'on' : ''} onClick={() => setTab('laboratorio')}>Laboratorio</button>
            <button className={tab === 'equipo' ? 'on' : ''} onClick={() => setTab('equipo')}>Los cuatro ejemplos</button>
          </nav>
        </div>
        <div className="mast-status">
          <span className={`pill-status ${apiOk ? 'ok' : 'warn'}`}>
            {apiOk === null ? 'conectando…' : apiOk ? 'API FastAPI verificada' : 'motor local (sin backend)'}
          </span>
        </div>
      </header>

      <main className="content">
        {tab === 'contexto' && <Contexto onGo={() => setTab('laboratorio')} />}

        {tab === 'laboratorio' && (
          <>
            <section className="panel">
              <div className="panel-head">
                <div>
                  <h2>{machine.name}</h2>
                  <p className="muted">{machine.description} · Responsable: <b>{machine.author}</b></p>
                </div>
                <div className="tuples">
                  <span><i>Q</i>{machine.Q.length} estados</span>
                  <span><i>Σ</i>{machine.Sigma.map(sym).join(' ')}</span>
                  <span><i>Γ</i>{machine.Gamma.map(sym).join(' ')}</span>
                  <span><i>q₀</i>{machine.q0}</span>
                </div>
              </div>

              <div className="runbar">
                {machine.type === 'multi' ? (
                  tapeInputs.map((v, i) => (
                    <input
                      key={i}
                      className="entry"
                      value={v}
                      onChange={(e) => {
                        const nx = [...tapeInputs];
                        nx[i] = e.target.value;
                        setTapeInputs(nx);
                        if (i === 0) setInput(e.target.value);
                      }}
                      placeholder={`cinta ${i + 1}`}
                      aria-label={`Entrada de la cinta ${i + 1}`}
                    />
                  ))
                ) : (
                  <input
                    className="entry"
                    value={input}
                    onChange={(e) => setInput(e.target.value)}
                    spellCheck={false}
                    placeholder="entrada"
                    aria-label="Cadena de entrada"
                  />
                )}
                <button className="btn primary" onClick={() => run()}>Simular</button>
                <button className="btn" disabled={!active} onClick={() => setCursor((c) => Math.max(0, c - 1))}>◀ Anterior</button>
                <button className="btn" disabled={!active} onClick={() => setCursor((c) => Math.min((result?.trace.length ?? 1) - 1, c + 1))}>Siguiente ▶</button>
                <button className="btn" disabled={!active} onClick={() => setPlaying((p) => !p)}>{playing ? 'Pausar' : 'Ejecutar'}</button>
                <label className="speed">Velocidad
          <input type="range" min={1} max={9} value={speed} onChange={(e) => setSpeed(+e.target.value)} />
        </label>
                <label className="chk"><input type="checkbox" checked={voice} onChange={(e) => setVoice(e.target.checked)} /> Narrar</label>
                <button className="btn" disabled={!active} onClick={exportTrace}>Copiar traza</button>
              </div>

              <div className="cases">
                <span className="cases-label">Casos de prueba</span>
                {CASES[mid].map((c, i) => (
                  <button
                    key={i}
                    className={`case ${input === c.input ? 'on' : ''} ${c.expect ? 'yes' : 'no'}`}
                    onClick={() => {
                      setInput(c.input);
                      setTapeInputs((t) => t.map((v, idx) => (idx === 0 ? c.input : v)));
                      run(c.input);
                    }}
                  >
                    <code>{c.input.split('').map(sym).join('')}</code>
                    <span>{c.label}</span>
                    <em>{c.expect ? 'acepta' : 'rechaza'}</em>
                  </button>
                ))}
              </div>

              {active && (
                <div className={`status ${active?.accepted ? 'ok' : 'bad'}`}>
                  <div className="status-row">
                    <strong>{active?.accepted ? 'ACEPTA' : 'RECHAZA'}</strong>
                    <span>Paso {cursor + 1} de {active?.trace.length ?? 0} · {active?.reason}</span>
                  </div>
                  <div className="stepdots" aria-hidden>
                    {(active?.trace ?? []).map((_, i) => (
                      <button
                        key={i}
                        className={`dot ${i < cursor ? 'past' : ''} ${i === cursor ? 'now' : ''}`}
                        onClick={() => setCursor(i)}
                        title={`Paso ${i + 1}`}
                        aria-label={`Ir al paso ${i + 1}`}
                      />
                    ))}
                  </div>
                  <input
                    className="scrub"
                    type="range"
                    min={0}
                    max={Math.max(0, (active?.trace.length ?? 1) - 1)}
                    value={cursor}
                    onChange={(e) => setCursor(+e.target.value)}
                  />
                  <p className="kbd">Espacio reproduce · las flechas ← → avanzan paso a paso · los puntos saltan a cualquier paso</p>
                </div>
              )}
            </section>

            <section className="panel">
              <h3 className="sec"><span className="sec-num">01</span> Las cintas</h3>
              {!active && <p className="muted">Ejecuta una simulación para ver las cintas.</p>}
              <div ref={tapeRef}>
                <AnimatePresence mode="popLayout">
                  {cur && Array.from({ length: tapes }, (_, i) => (
                    <motion.div
                      key={`${mid}-${i}-${cursor}`}
                      initial={{ opacity: 0.55 }}
                      animate={{ opacity: 1 }}
                      transition={{ duration: 0.18 }}
                      className="tape-block"
                    >
                      <div className="tape-meta">
                        <span>Cinta {i + 1}</span>
                        <span>Cabezal en la posición {cur.heads[i]}</span>
                        <span>Contenido: <code>{cur.tapes_full[i].split('').map(sym).join('') || '—'}</code></span>
                      </div>
                      <div className="tape">
                        {cur.tapes_window[i].split('').map((ch, j) => {
                          const head = j === (cur.head_idx?.[i] ?? 14);
                          return (
                            <div
                              key={j}
                              className={`cell ${head ? 'head' : ''} ${ch !== '_' ? 'filled' : 'blank'}`}
                            >
                              {head && <span className="pointer">▲</span>}
                              <span className="glyph">{sym(ch)}</span>
                            </div>
                          );
                        })}
                      </div>
                    </motion.div>
                  ))}
                </AnimatePresence>
              </div>

              {cur && (
                <>
                  <div className="step-line">
                    <span className="qbox">{cur.state}</span>
                    <span className="op">lee {cur.reads.map(sym).join(' · ')} &nbsp;→&nbsp; escribe {cur.writes.map(sym).join(' · ')} &nbsp;→&nbsp; avanza {cur.moves.join(' · ')}</span>
                    <span className={`qbox next ${cur.next_state.includes('accept') ? 'ok' : cur.next_state.includes('reject') ? 'bad' : ''}`}>{cur.next_state}</span>
                    <button className="link" onClick={() => speak(cur.explanation)}>Escuchar</button>
                  </div>
                  <p className="explain">{cur.explanation.replace(/`/g, '')}</p>
                </>
              )}
            </section>

            <section className="panel">
              <h3 className="sec"><span className="sec-num">02</span> Transiciones</h3>
              <TransitionPanel
                machine={machine}
                current={cur ? { state: cur.state, reads: cur.reads } : undefined}
                onPick={(s) => setSelState((p) => (p === s ? null : s))}
              />
            </section>

            <div className="two-col">
              <section className="panel">
                <h3 className="sec"><span className="sec-num">03</span> Diagrama de estados</h3>
                <StateGraph
                  Q={machine.Q}
                  q0={machine.q0}
                  qAccept={machine.q_accept}
                  qReject={machine.q_reject}
                  edges={graphEdges}
                  current={cur?.state}
                  nextState={cur?.next_state}
                  selected={selState ?? undefined}
                  onSelect={(s) => setSelState((p) => (p === s ? null : s))}
                />
              </section>

              <section className="panel">
                <h3 className="sec"><span className="sec-num">04</span> Ejercicio: anticipa la transición</h3>
                {!quiz && <p className="muted">Simula una máquina para activar el ejercicio.</p>}
                {quiz && cur && (
                  <div className="quiz">
                    <p className="quiz-q">{quiz.q}</p>
                    {quiz.opts.map((o, i) => (
                      <button
                        key={i}
                        className={quizPick === i ? 'picked' : ''}
                        onClick={() => { setQuizPick(i); setQuizState(o === quiz.right ? 'ok' : 'no'); }}
                      >
                        {o}
                      </button>
                    ))}
                    {quizState !== 'idle' && (
                      <p className={`verdict ${quizState}`}>
                        {quizState === 'ok'
                          ? 'Correcto. Esa es exactamente la regla que aplica la tabla.'
                          : 'No es esa. Vuelve a la tabla y busca la fila con el estado y el símbolo que acabas de ver.'}
                      </p>
                    )}
                    <button className="link" onClick={() => { setQuizPick(null); setQuizState('idle'); }}>Otra pregunta</button>
                  </div>
                )}
              </section>

              <section className="panel">
                <h3 className="sec"><span className="sec-num">05</span> Coste de la simulación</h3>
                <p className="muted">
                  La misma entrada, dos máquinas distintas. El número de pasos mide la eficiencia, no el poder:
                  todas las máquinas de Turing reconocen los mismos conjuntos de cadenas.
                </p>
                <div className="runbar">
                  <select value={cmpB} onChange={(e) => setCmpB(e.target.value)}>
                    {MACHINES.map((m) => <option key={m.id} value={m.id}>{m.id}</option>)}
                  </select>
                  <button className="btn" onClick={() => {
                    const other = MACHINES.find((m) => m.id === cmpB)!;
                    const a = simulate(machine, input, 900);
                    const b = simulate(other, input, 900);
                    setCmpOut(`${machine.id}: ${a.steps_taken} pasos, ${a.accepted ? 'acepta' : 'rechaza'}. ${other.id}: ${b.steps_taken} pasos, ${b.accepted ? 'acepta' : 'rechaza'}.`);
                  }}>Comparar</button>
                </div>
                {cmpOut && <p className="cmp-out">{cmpOut}</p>}
              </section>
            </div>
          </>
        )}

        {tab === 'equipo' && <Equipo onPick={(id) => { setMid(id); setTab('laboratorio'); }} />}
      </main>

      <footer className="foot">
        <div>
          <b>{GROUP}</b> — {TEAM.join(' · ')}
        </div>
        <div className="muted">
          Simulador propio: FastAPI (motor formal) + React (interfaz) · código y trazas en el repositorio ·{' '}
          <a href="./informe.html">informe de simulaciones</a> · <a href="./TABLAS_DELTA.md">tablas δ</a>
        </div>
      </footer>
    </div>
  );
}

function Contexto({ onGo }: { onGo: () => void }) {
  const [step, setStep] = useState(0);
  const t = TIMELINE[step];
  return (
    <>
      <section className="panel intro">
        <h2>¿Qué es una máquina de Turing?</h2>
        <p>
          Es un modelo matemático de cómputo. Una cinta teñida de forma infinita por los dos lados, un cabezal que
          puede leer y escribir una celda y desplazarse a izquierda o derecha, y un control con un número finito de
          estados. Nada más. Sin más, esa máquina es incapaz de nada interesante; su fuerza aparece cuando se le
          permite un número ilimitado de operaciones.
        </p>
        <p>
          Turing construyó ese modelo en 1936 con un objetivo muy concreto: demostrar que hay problemas que ninguna
          máquina, por potente que sea, puede resolver. Para eso tuvo que definir primero qué significa
          <em> computar</em>, y al hacerlo incidentally inventó la computadora moderna.
        </p>
        <div className="concept-grid">
          <div className="ic">
            <span className="ic-num">01</span>
            <h4>La cinta</h4>
            <p>Infinita a ambos lados. Se escribe y se borra. Es la única memoria del modelo, y su tamaño no tiene cota.</p>
          </div>
          <div className="ic">
            <span className="ic-num">02</span>
            <h4>El cabezal</h4>
            <p>Lee el símbolo bajo él, escribe uno nuevo y avanza una celda a la izquierda o a la derecha.</p>
          </div>
          <div className="ic">
            <span className="ic-num">03</span>
            <h4>El control</h4>
            <p>Un número finito de estados. En cada estado hay una regla para cada símbolo que se pueda leer.</p>
          </div>
        </div>
        <div className="figure">
          <TuringDiagram />
          <figcaption>
            Esquema del modelo de Turing (1936). En cada paso la máquina lee un símbolo, escribe uno nuevo y
            desplaza el cabezal; el estado se actualiza según la tabla de transiciones.
          </figcaption>
        </div>
        <button className="btn primary" onClick={onGo}>Ir al laboratorio</button>
      </section>

      <section className="panel">
        <h2 className="sec"><span className="sec-num">01</span> De dónde viene</h2>
        <div className="timeline">
          <div className="tl-nav">
            {TIMELINE.map((e, i) => (
              <button key={i} className={i === step ? 'on' : ''} onClick={() => setStep(i)}>
                <span className="tl-year">{e.year}</span>
                <span className="tl-title">{e.title}</span>
              </button>
            ))}
          </div>
          <motion.div key={step} initial={{ opacity: 0, y: 10 }} animate={{ opacity: 1, y: 0 }} className="tl-detail">
            <span className="tl-tag">{t.tag}</span>
            <h3>{t.title}</h3>
            <p>{t.body}</p>
          </motion.div>
        </div>
      </section>

      <section className="panel">
        <h2 className="sec"><span className="sec-num">02</span> La definición formal</h2>
        <p className="muted" style={{ maxWidth: '68ch' }}>
          Toda máquina de Turing queda descrita por una 7-tupla. La notación que usamos en el proyecto es la
          siguiente, y es la que implementa el motor del simulador.
        </p>
        <div className="formula-big">
          <span className="f-symbol">M</span>
          <span className="f-eq">=</span>
          <span className="f-tuple">( Q, Σ, Γ, δ, q₀, □, F )</span>
        </div>
        <div className="table-scroll">
          <table className="compare">
            <thead>
              <tr><th>Símbolo</th><th>Nombre</th><th>Qué representa</th><th>En nuestro simulador</th></tr>
            </thead>
            <tbody>
              <tr><td className="mono">Q</td><td>Estados</td><td>Conjunto finito de estados del control</td><td className="mono">6 a 8 según la máquina</td></tr>
              <tr><td className="mono">Σ</td><td>Alfabeto de entrada</td><td>Símbolos permitidos en la cadena inicial</td><td className="mono">a, b / 0, 1 / 1, + / 0, 1, 2</td></tr>
              <tr><td className="mono">Γ</td><td>Alfabeto de cinta</td><td>Símbolos que la máquina puede escribir</td><td className="mono">Σ ∪ {'{'}X, Y, □{'}'}</td></tr>
              <tr><td className="mono">δ</td><td>Función de transición</td><td>Regla que dice qué hacer en cada situación</td><td className="mono">δ(q,a) = (q′, b, D)</td></tr>
              <tr><td className="mono">q₀</td><td>Estado inicial</td><td>Estado en el que empieza la cómputo</td><td className="mono">q0</td></tr>
              <tr><td className="mono">□</td><td>Símbolo blanco</td><td>Celda vacía de la cinta infinita</td><td className="mono">_</td></tr>
              <tr><td className="mono">F</td><td>Estados finales</td><td>Estados en los que la máquina acepta</td><td className="mono">q_accept, q_reject</td></tr>
            </tbody>
          </table>
        </div>
        <div className="grid2" style={{ marginTop: 18 }}>
          <div className="mini-panel">
            <h4>Monocinta</h4>
            <p className="mono">δ : Q × Γ → Q × Γ × {'{'}L, R{'}'}</p>
            <p className="muted">Al leer <code>a</code> en el estado <code>q</code>, escribe <code>b</code>, avanza en la dirección <code>D</code> y queda en <code>q′</code>.</p>
          </div>
          <div className="mini-panel">
            <h4>Multicinta</h4>
            <p className="mono">δ : Q × Γᵏ → Q × (Γ × {'{'}L, R{'}'})ᵏ</p>
            <p className="muted">Una regla por cinta: lee <code>[a₁…aₖ]</code>, escribe <code>[b₁…bₖ]</code> y cada cabezal se mueve por su cuenta.</p>
          </div>
        </div>
      </section>

      <section className="panel">
        <h2 className="sec"><span className="sec-num">03</span> Dónde encaja con lo que ya vistas</h2>
        <div className="table-scroll">
          <table className="compare">
            <thead>
              <tr><th>Modelo</th><th>Memoria</th><th>Cinta</th><th>Reconoce</th><th>Limitación</th></tr>
            </thead>
            <tbody>
              {COMPARE.map((c) => (
                <tr key={c.modelo}>
                  <td><b>{c.modelo}</b></td><td>{c.memoria}</td><td>{c.cinta}</td><td>{c.reconoce}</td><td>{c.limite}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
        <p className="muted note">
          La máquina de Turing ocupa el nivel 0 de la jerarquía de Chomsky: toda gramática sin restricciones genera
          un lenguaje que una máquina de Turing reconoce, y a la inversa. Es el punto más alto de la jerarquía, y
          también donde aparece el límite: el problema de halting demuestra que hay problemas que ni siquiera este
          modelo tan potente puede resolver.
        </p>
      </section>
    </>
  );
}

function Equipo({ onPick }: { onPick: (id: string) => void }) {
  return (
    <>
      <section className="panel">
        <h2>Los cuatro ejemplos del equipo</h2>
        <p className="muted">
          Cada integrante diseñó, implementó y explica una máquina distinta. Todas corren en el mismo simulador
          y comparten el mismo motor formal.
        </p>
      </section>
      <div className="machine-grid">
        {MACHINES.map((m) => (
          <article key={m.id} className="mcard2">
            <header>
              <span className="mid">{m.id}</span>
              <span className="kind">{m.type === 'mono' ? 'Monocinta' : `Multicinta (${m.num_tapes})`}</span>
            </header>
            <h3>{m.name}</h3>
            <p className="muted">{m.description}</p>
            <dl>
              <div><dt>Responsable</dt><dd>{m.author}</dd></div>
              <div><dt>Alfabeto de entrada</dt><dd className="mono">{m.Sigma.map(sym).join(' ')}</dd></div>
              <div><dt>Alfabeto de cinta</dt><dd className="mono">{m.Gamma.map(sym).join(' ')}</dd></div>
              <div><dt>Estados</dt><dd className="mono">{m.Q.length}</dd></div>
              <div><dt>Transiciones</dt><dd className="mono">{m.transitions.length}</dd></div>
            </dl>
            <button className="btn" onClick={() => onPick(m.id)}>Abrir en el laboratorio</button>
          </article>
        ))}
      </div>
    </>
  );
}
