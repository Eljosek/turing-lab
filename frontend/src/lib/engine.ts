// Motor local TS (espejo del backend FastAPI) para demo offline + Vercel.
// Soporta monocinta y multicinta 1-3 cintas, comodin '*'.

export type Move = 'L' | 'R' | 'S';
export interface MonoT { state: string; read: string; next: string; write: string; move: Move }
export interface MultiT { state: string; reads: string[]; next: string; writes: string[]; moves: Move[] }
export interface Machine {
  id: string; name: string; description: string; author: string;
  type: 'mono' | 'multi'; num_tapes: number;
  Q: string[]; Sigma: string[]; Gamma: string[]; blank: string;
  q0: string; q_accept: string; q_reject: string;
  transitions: any[];
}
export interface TraceStep {
  step: number; state: string; reads: string[]; writes: string[]; moves: string[];
  next_state: string; heads: number[]; head_idx: number[]; tapes_window: string[]; tapes_full: string[];
  explanation: string; halted: boolean;
}
export interface SimResult {
  accepted: boolean; reason: string; steps_taken: number;
  final_state: string; final_tapes: string[]; trace: TraceStep[];
}

const match = (p: string, a: string) => p === '*' || p === a;

function findTrans(m: Machine, state: string, reads: string[]): any[] {
  const out: any[] = [];
  for (const t of m.transitions) {
    if (t.state !== state) continue;
    if (m.type === 'mono' || m.num_tapes === 1) {
      if (match(t.read, reads[0])) out.push(t);
    } else {
      if (t.reads.length !== reads.length) continue;
      if (t.reads.every((p: string, i: number) => match(p, reads[i]))) out.push(t);
    }
  }
  return out;
}

const DIR_ES: Record<string, string> = { L: 'izquierda (L)', R: 'derecha (R)', S: 'quieto (S)' };

function explain(state: string, reads: string[], writes: string[], moves: string[], nxt: string, k: number): string {
  if (k === 1) {
    const [r] = reads, [w] = writes, [mv] = moves;
    const cont = state === nxt ? 'permanezco en el mismo estado' : `paso a \`${nxt}\``;
    if (r === w && mv === 'S') return `En \`${state}\` leo \`${r}\`: no cambio nada y ${cont}.`;
    return `En \`${state}\` leo \`${r}\`, escribo \`${w}\`, me muevo a ${DIR_ES[mv] ?? mv} y ${cont}.`;
  }
  const parts = reads.map((r, i) => `cinta${i + 1} \`${r}\`→\`${writes[i]}\` ${moves[i]}`).join(', ');
  return `En \`${state}\` [${parts}] y paso a \`${nxt}\`.`;
}

export function simulate(m: Machine, input: string | string[], maxSteps = 800): SimResult {
  const blank = m.blank || '_';
  const k = m.type === 'multi' ? m.num_tapes : 1;
  const cells: Map<number, string>[] = Array.from({ length: k }, () => new Map());
  const heads = Array(k).fill(0);
  // Entrada: string simple (cinta 0) o un string por cinta.
  const perTape: string[] = Array.isArray(input)
    ? input
    : [input];
  perTape.forEach((s, i) => {
    if (i >= k) return;
    for (let j = 0; j < s.length; j++) {
      if (s[j] !== blank) cells[i].set(j, s[j]);
    }
  });
  const read = (i: number) => cells[i].get(heads[i]) ?? blank;
  const full = (i: number) => {
    if (cells[i].size === 0) return '';
    const ks = [...cells[i].keys()];
    const lo = Math.min(...ks), hi = Math.max(...ks);
    let out = '';
    for (let p = lo; p <= hi; p++) out += cells[i].get(p) ?? blank;
    return out.replace(new RegExp(`^${blank}+|${blank}+$`, 'g'), '') || '';
  };
  const window = (i: number) => {
    // La ventana muestra la cinta completa alrededor del cabezal, pero
    // anclada para que el contenido original quede visible a la izquierda.
    const content = cells[i];
    const minC = content.size ? Math.min(...content.keys()) : 0;
    const maxC = content.size ? Math.max(...content.keys()) : 0;
    const start = Math.min(minC - 4, heads[i] - 6);
    const end = Math.max(maxC + 4, heads[i] + 6);
    let out = '';
    for (let p = start; p <= end; p++) out += cells[i].get(p) ?? blank;
    return out;
  };
  // índice del cabezal dentro de la ventana
  const headIdx = (i: number) => {
    const content = cells[i];
    const minC = content.size ? Math.min(...content.keys()) : 0;
    const start = Math.min(minC - 4, heads[i] - 6);
    return heads[i] - start;
  };
  let state = m.q0;
  const trace: TraceStep[] = [];
  for (let step = 0; step < maxSteps; step++) {
    const reads = Array.from({ length: k }, (_, i) => read(i));
    if (state === m.q_accept)
      return { accepted: true, reason: 'Llego al estado de aceptacion.', steps_taken: trace.length, final_state: state, final_tapes: Array.from({ length: k }, (_, i) => full(i)), trace };
    if (state === m.q_reject)
      return { accepted: false, reason: 'Llego al estado de rechazo.', steps_taken: trace.length, final_state: state, final_tapes: Array.from({ length: k }, (_, i) => full(i)), trace };
    const cands = findTrans(m, state, reads);
    if (cands.length === 0) {
      trace.push({
        step, state, reads, writes: [...reads], moves: Array(k).fill('S'),
        next_state: m.q_reject, heads: [...heads], head_idx: Array.from({length:k},(_,i)=>headIdx(i)),
        tapes_window: Array.from({ length: k }, (_, i) => window(i)),
        tapes_full: Array.from({ length: k }, (_, i) => full(i)),
        explanation: `En \`${state}\` leo \`${reads.join(',')}\` y no hay transicion: RECHAZA.`, halted: true,
      });
      return { accepted: false, reason: 'Sin transicion aplicable (rechazo por bloqueo).', steps_taken: trace.length, final_state: m.q_reject, final_tapes: Array.from({ length: k }, (_, i) => full(i)), trace };
    }
    const t = cands[0];
    let wr: string[], mv: string[], nxt: string;
    if (m.type === 'mono' || k === 1) { wr = [t.write ?? reads[0]]; mv = [t.move ?? 'S']; nxt = t.next; }
    else { wr = [...t.writes]; mv = [...t.moves]; nxt = t.next; }
    const exp = explain(state, reads, wr, mv, nxt, k) + (cands.length > 1 ? ` [NDTM: habia ${cands.length} opciones]` : '');
    for (let i = 0; i < k; i++) {
      if (wr[i] === blank) cells[i].delete(heads[i]); else cells[i].set(heads[i], wr[i]);
    }
    for (let i = 0; i < k; i++) {
      if (mv[i] === 'L') heads[i]--; else if (mv[i] === 'R') heads[i]++;
    }
    trace.push({
      step, state, reads, writes: wr, moves: mv, next_state: nxt, heads: [...heads],
      head_idx: Array.from({ length: k }, (_, i) => headIdx(i)),
      tapes_window: Array.from({ length: k }, (_, i) => window(i)),
      tapes_full: Array.from({ length: k }, (_, i) => full(i)),
      explanation: exp, halted: false,
    });
    state = nxt;
  }
  return { accepted: state === m.q_accept, reason: `Limite de ${maxSteps} pasos alcanzado.`, steps_taken: trace.length, final_state: state, final_tapes: Array.from({ length: k }, (_, i) => full(i)), trace };
}
