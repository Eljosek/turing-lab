import { useState } from 'react';
import type { Machine } from '../lib/engine';

interface Props {
  machine: Machine;
  current?: { state: string; reads: string[] };
  onPick?: (state: string) => void;
}

type View = 'estados' | 'matriz' | 'formal';

const sym = (s: string) => (s === '_' ? '□' : s);

/** Formato compacto de lectura / escritura: con comas cuando hay varias cintas. */
const fmt = (arr: string[], multi: boolean) => arr.map(sym).join(multi ? ',' : ' ');

/** Normaliza una transición a la forma { from, reads, write, move, to }. */
function normalize(machine: Machine) {
  const multi = machine.type === 'multi' && machine.num_tapes > 1;
  return machine.transitions.map((t: any) => {
    if (multi) {
      return {
        from: t.state as string,
        reads: t.reads as string[],
        writes: t.writes as string[],
        moves: t.moves as string[],
        to: t.next as string,
      };
    }
    return {
      from: t.state as string,
      reads: [t.read],
      writes: [t.write],
      moves: [t.move],
      to: t.next as string,
    };
  });
}

export default function TransitionPanel({ machine, current, onPick }: Props) {
  const [view, setView] = useState<View>('estados');
  const [pinned, setPinned] = useState<string[]>([]);
  const rows = normalize(machine);
  const multi = machine.type === 'multi' && machine.num_tapes > 1;

  // agrupar por estado de origen
  const byState = machine.Q.map((q) => ({ q, rules: rows.filter((r) => r.from === q) }));

  // columnas de la matriz: las combinaciones de lectura que existen
  const cols: string[][] = [];
  for (const r of rows) {
    const key = r.reads.join(' ');
    if (!cols.some((c) => c.join(' ') === key)) cols.push(r.reads);
  }
  const matrixOk = cols.length <= 10;

  const isActiveRule = (r: { from: string; reads: string[] }) =>
    !!current && current.state === r.from && current.reads.join(' ') === r.reads.join(' ');

  const toggle = (q: string) => {
    setPinned((p) => (p.includes(q) ? p.filter((x) => x !== q) : [...p, q]));
    onPick?.(q);
  };
  const isOpen = (q: string) => current?.state === q || pinned.includes(q);

  return (
    <div className="tp">
      <div className="tp-head">
        <div className="seg" role="tablist" aria-label="Vista de transiciones">
          <button className={view === 'estados' ? 'on' : ''} onClick={() => setView('estados')}>Por estados</button>
          <button className={view === 'matriz' ? 'on' : ''} onClick={() => setView('matriz')} disabled={!matrixOk}
            title={matrixOk ? '' : 'Demasiadas combinaciones de lectura para una matriz'}>
            Matriz
          </button>
          <button className={view === 'formal' ? 'on' : ''} onClick={() => setView('formal')}>Tabla formal</button>
        </div>
        <span className="tp-count">{rows.length} reglas</span>
      </div>

      {/* ---------------- vista por estados ---------------- */}
      {view === 'estados' && (
        <div className="tp-states">
          {byState.map(({ q, rules }) => {
            const open = isOpen(q);
            const active = current?.state === q;
            return (
              <div key={q} className={`tp-card ${active ? 'active' : ''} ${open ? 'open' : ''}`}>
                <button className="tp-card-head" onClick={() => toggle(q)} aria-expanded={open}>
                  <span className="tp-caret">{open ? '▾' : '▸'}</span>
                  <span className="tp-q">{q}</span>
                  <span className="tp-n">{rules.length}</span>
                </button>
                {open ? (
                  <ul className="tp-rules">
                    {rules.map((r, i) => (
                      <li key={i} className={isActiveRule(r) ? 'hot' : ''}>
                        <span className="tp-read">{fmt(r.reads, multi)}</span>
                        <span className="tp-arrow">→</span>
                        <span className="tp-write">{fmt(r.writes, multi)}</span>
                        <span className="tp-move">{r.moves.join('')}</span>
                        <span className="tp-arrow">▸</span>
                        <span className="tp-to">{r.to}</span>
                      </li>
                    ))}
                  </ul>
                ) : (
                  <div className="tp-chips">
                    {rules.map((r, i) => (
                      <span key={i} className="tp-chip">
                        <b>{fmt(r.reads, multi)}</b>→{fmt(r.writes, multi)},{r.moves.join('')}
                        <i>▸ {r.to}</i>
                      </span>
                    ))}
                  </div>
                )}
              </div>
            );
          })}
        </div>
      )}

      {/* ---------------- vista matriz ---------------- */}
      {view === 'matriz' && (
        <div className="tp-matrix-wrap">
          <table className="tp-matrix">
            <thead>
              <tr>
                <th />
                {cols.map((c, i) => <th key={i}>{c.map(sym).join(' ')}</th>)}
              </tr>
            </thead>
            <tbody>
              {machine.Q.map((q) => (
                <tr key={q}>
                  <th className={current?.state === q ? 'now' : ''}>{q}</th>
                  {cols.map((c, ci) => {
                    const rule = rows.find((r) => r.from === q && r.reads.join(' ') === c.join(' '));
                    const hot = !!current && current.state === q && current.reads.join(' ') === c.join(' ');
                    return (
                      <td key={ci} className={hot ? 'hot' : ''}
                        title={rule ? `δ(${q}, ${c.map(sym).join(' ')}) = (${rule.to}, ${rule.writes.map(sym).join(' ')}, ${rule.moves.join('')})` : ''}>
                        {rule ? (
                          <>
                            <span className="m-w">{fmt(rule.writes, multi)}</span>
                            <span className="m-m">{rule.moves.join('')}</span>
                            <span className="m-next">▸ {rule.to}</span>
                          </>
                        ) : (
                          <span className="m-none">—</span>
                        )}
                      </td>
                    );
                  })}
                </tr>
              ))}
            </tbody>
          </table>
          <p className="tp-note">
            Cada celda indica el símbolo que se escribe y la dirección en que avanza el cabezal. El estado siguiente
            se obtiene con la regla formal δ.
          </p>
        </div>
      )}

      {/* ---------------- tabla formal ---------------- */}
      {view === 'formal' && (
        <div className="table-scroll">
          <table className="tp-formal">
            <thead>
              <tr>
                <th>Estado</th>
                <th>Lee</th>
                <th>Escribe</th>
                <th>Avanza</th>
                <th>Siguiente</th>
              </tr>
            </thead>
            <tbody>
              {rows.map((r, i) => (
                <tr key={i} className={isActiveRule(r) ? 'hot' : ''}>
                  <td className="mono">{r.from}</td>
                  <td className="mono big">{r.reads.map(sym).join(' ')}</td>
                  <td className="mono big">{r.writes.map(sym).join(' ')}</td>
                  <td className="mono">{r.moves.join(' ')}</td>
                  <td className="mono">{r.to}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}

      {!multi && view === 'estados' && (
        <p className="tp-note">
          El estado en el que está la máquina aparece desplegado con todas sus reglas; los demás quedan resumidos en
          una línea. Haz clic en cualquier estado para desplegarlo o contraerlo.
        </p>
      )}
    </div>
  );
}
