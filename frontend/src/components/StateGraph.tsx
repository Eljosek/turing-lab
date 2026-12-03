import { useEffect, useMemo, useRef, useState } from 'react';
import { buildGraph, edgePath, edgeMid, selfLoopPath, selfLoopMid, type GraphData } from '../lib/graph';

interface Props {
  Q: string[];
  q0: string;
  qAccept: string;
  qReject: string;
  edges: { from: string; to: string; label: string }[];
  current?: string;
  nextState?: string;
  onSelect?: (state: string) => void;
  selected?: string;
}

const NODE_W = 96;
const NODE_H = 40;

/** Separa verticalmente las etiquetas que se solapan. */
function declutter(points: { x: number; y: number }[], w = 72, h = 26): { x: number; y: number }[] {
  const out = points.map((p) => ({ ...p }));
  for (let pass = 0; pass < 120; pass++) {
    let moved = false;
    for (let i = 0; i < out.length; i++) {
      for (let j = i + 1; j < out.length; j++) {
        const a = out[i], b = out[j];
        if (Math.abs(a.x - b.x) < w && Math.abs(a.y - b.y) < h) {
          const dir = a.y <= b.y ? -1 : 1;
          const push = (h - Math.abs(a.y - b.y)) / 2 + 1.5;
          a.y += dir * push;
          b.y -= dir * push;
          moved = true;
        }
      }
    }
    if (!moved) break;
  }
  return out;
}

export default function StateGraph({ Q, q0, qAccept, qReject, edges, current, nextState, onSelect, selected }: Props) {
  const [drag, setDrag] = useState<{ id: string; dx: number; dy: number } | null>(null);
  const [pos, setPos] = useState<Record<string, { x: number; y: number }>>({});
  const [view, setView] = useState({ w: 800, h: 460 });
  const svgRef = useRef<SVGSVGElement>(null);

  const base: GraphData = useMemo(() => buildGraph(Q, q0, edges), [Q, q0, edges]);

  const nodes = base.nodes.map((n) => ({ ...n, ...(pos[n.id] ?? {}) }));
  const byId = new Map(nodes.map((n) => [n.id, n]));

  // Posiciones de etiquetas, ya separadas entre sí.
  const labelPos = useMemo(() => {
    const raw: { x: number; y: number }[] = [];
    base.edges.forEach((e) => {
      const a = byId.get(e.from)!;
      const b = byId.get(e.to)!;
      if (e.selfLoop) raw.push(selfLoopMid(a, e.index));
      else raw.push(edgeMid(a, b, e.index, e.total));
    });
    return declutter(raw);
  }, [base, byId]);

  // El viewBox se ajusta al contenido real dibujado (incluye bucles que suben).
  useEffect(() => {
    const svg = svgRef.current;
    if (!svg) return;
    const id = requestAnimationFrame(() => {
      let bb: DOMRect | null = null;
      try { bb = svg.getBBox(); } catch { bb = null; }
      if (bb && bb.width > 0) {
        const pad = 34;
        setView({
          w: Math.round(bb.width + pad * 2),
          h: Math.round(bb.height + pad * 2),
        });
        svg.setAttribute('viewBox', `${Math.round(bb.x - pad)} ${Math.round(bb.y - pad)} ${Math.round(bb.width + pad * 2)} ${Math.round(bb.height + pad * 2)}`);
      }
    });
    return () => cancelAnimationFrame(id);
  }, [nodes, base]);

  // Ancho mínimo en píxeles reales: evita que un grafo ancho se haga ilegible.
  const pixelW = Math.max(560, Math.round((view.w / Math.max(view.h, 1)) * 380));
  const pixelH = Math.max(280, Math.round((view.h / Math.max(view.w, 1)) * pixelW));

  const onPointerDown = (id: string) => (e: React.PointerEvent) => {
    const rect = svgRef.current!.getBoundingClientRect();
    const p = base.nodes.find((n) => n.id === id)!;
    setDrag({ id, dx: e.clientX - rect.left - p.x, dy: e.clientY - rect.top - p.y });
    (e.target as Element).setPointerCapture?.(e.pointerId);
  };
  const onPointerMove = (e: React.PointerEvent) => {
    if (!drag) return;
    const rect = svgRef.current!.getBoundingClientRect();
    const x = e.clientX - rect.left - drag.dx;
    const y = e.clientY - rect.top - drag.dy;
    setPos((p) => ({ ...p, [drag.id]: { x, y } }));
  };
  const onPointerUp = () => setDrag(null);

  const isAccept = (id: string) => id === qAccept;
  const isReject = (id: string) => id === qReject;

  return (
    <div className="graph-wrap">
      <svg
        ref={svgRef}
        viewBox={`0 0 ${view.w} ${view.h}`}
        className="graph"
        style={{ minWidth: pixelW, minHeight: pixelH }}
        onPointerMove={onPointerMove}
        onPointerUp={onPointerUp}
        onPointerLeave={onPointerUp}
      >
        <defs>
          <marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
            <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--g-edge)" />
          </marker>
          <marker id="arrow-hi" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
            <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--g-active)" />
          </marker>
        </defs>

        {base.edges.map((e, i) => {
          const a = byId.get(e.from)!;
          const b = byId.get(e.to)!;
          const hot = (current && e.from === current) || (nextState && e.to === nextState);
          const dim = selected && e.from !== selected && e.to !== selected;
          const lp = labelPos[i];
          if (e.selfLoop) {
            return (
              <g key={i} className={`edge ${hot ? 'hot' : ''} ${dim ? 'dim' : ''}`}>
                <path d={selfLoopPath(a, e.index)} fill="none" markerEnd={hot ? 'url(#arrow-hi)' : 'url(#arrow)'} />
                <text x={lp.x} y={lp.y} textAnchor="middle">{e.label}</text>
              </g>
            );
          }
          return (
            <g key={i} className={`edge ${hot ? 'hot' : ''} ${dim ? 'dim' : ''}`}>
              <path d={edgePath(a, b, e.index, e.total)} fill="none" markerEnd={hot ? 'url(#arrow-hi)' : 'url(#arrow)'} />
              <text x={lp.x} y={lp.y - 6} textAnchor="middle">{e.label}</text>
            </g>
          );
        })}

        {nodes.map((n) => {
          const isCur = current === n.id;
          const isNext = nextState === n.id;
          const sel = selected === n.id;
          return (
            <g
              key={n.id}
              className={`node ${isCur ? 'current' : ''} ${isNext ? 'next' : ''} ${isAccept(n.id) ? 'accept' : ''} ${isReject(n.id) ? 'reject' : ''} ${sel ? 'selected' : ''}`}
              transform={`translate(${n.x - NODE_W / 2}, ${n.y - NODE_H / 2})`}
              onPointerDown={onPointerDown(n.id)}
              onClick={() => onSelect?.(n.id)}
            >
              <rect width={NODE_W} height={NODE_H} rx={isAccept(n.id) || isReject(n.id) ? 20 : 6} />
              <text x={NODE_W / 2} y={NODE_H / 2 + 5} textAnchor="middle">{n.id}</text>
              {n.id === q0 && <circle cx={-7} cy={NODE_H / 2} r={4} />}
            </g>
          );
        })}
      </svg>
      <p className="graph-hint">
        Arrastra los estados para reorganizar el diagrama. Haz clic en un estado para aislar sus transiciones.
        Los estados con doble círculo son finales de aceptación.
      </p>
    </div>
  );
}
