// Layout por niveles (BFS) para dibujar el grafo de estados.
// Estados iniciales a la izquierda, finales a la derecha, como en los libros.

export interface GraphNode { id: string; x: number; y: number; }
export interface GraphEdge {
  from: string; to: string; label: string; index: number; total: number; selfLoop: boolean;
}

export interface GraphData {
  nodes: GraphNode[];
  edges: GraphEdge[];
  width: number; height: number;
}

const COL_W = 175;   // separación horizontal entre columnas
const ROW_H = 92;    // separación vertical entre estados de una misma columna
const PAD_X = 95;
const PAD_Y = 78;
const NODE_W = 96;
const NODE_H = 40;

export function buildGraph(
  Q: string[],
  q0: string,
  edgesRaw: { from: string; to: string; label: string }[],
): GraphData {
  // 1. nivel de cada estado: BFS desde q0
  const level = new Map<string, number>();
  level.set(q0, 0);
  const queue = [q0];
  while (queue.length) {
    const cur = queue.shift()!;
    const l = level.get(cur)!;
    for (const e of edgesRaw) {
      if (e.from !== cur) continue;
      if (!level.has(e.to)) { level.set(e.to, l + 1); queue.push(e.to); }
    }
  }
  let maxL = 0;
  for (const v of level.values()) maxL = Math.max(maxL, v);
  for (const q of Q) {
    if (!level.has(q)) level.set(q, maxL + 1);
  }

  // 2. agrupar por columna
  const buckets = new Map<number, string[]>();
  for (const q of Q) {
    const l = level.get(q)!;
    if (!buckets.has(l)) buckets.set(l, []);
    buckets.get(l)!.push(q);
  }
  const levels = [...buckets.keys()].sort((a, b) => a - b);

  // 3. posición vertical centrada dentro de cada columna
  const tallest = Math.max(...levels.map((l) => buckets.get(l)!.length), 1);
  const totalH = (tallest - 1) * ROW_H;
  const nodes: GraphNode[] = [];
  levels.forEach((l, li) => {
    const qs = buckets.get(l)!;
    const h = (qs.length - 1) * ROW_H;
    qs.forEach((q, qi) => {
      nodes.push({
        id: q,
        x: PAD_X + li * COL_W,
        y: PAD_Y + totalH / 2 + qi * ROW_H - h / 2,
      });
    });
  });

  // 4. aristas: índice para separar las múltiples entre el mismo par
  const pairCount = new Map<string, number>();
  const edges: GraphEdge[] = edgesRaw.map((e) => {
    const key = `${e.from}->${e.to}`;
    const idx = pairCount.get(key) ?? 0;
    pairCount.set(key, idx + 1);
    return { ...e, index: idx, total: 0, selfLoop: e.from === e.to };
  });
  const totals = new Map<string, number>();
  edges.forEach((e) => {
    const key = `${e.from}->${e.to}`;
    totals.set(key, (totals.get(key) ?? 0) + 1);
  });
  edges.forEach((e) => { e.total = totals.get(`${e.from}->${e.to}`)!; });

  const width = PAD_X * 2 + (levels.length - 1) * COL_W;
  const height = PAD_Y * 2 + totalH;
  return { nodes, edges, width, height };
}

/** Curva para una arista normal entre dos estados distintos. */
export function edgePath(a: GraphNode, b: GraphNode, index: number, total: number): string {
  const dx = b.x - a.x;
  const dy = b.y - a.y;
  const dist = Math.hypot(dx, dy) || 1;
  const r = NODE_W / 2 + 2;
  const ax = a.x + (dx / dist) * r;
  const ay = a.y + (dy / dist) * r;
  const bx = b.x - (dx / dist) * r;
  const by = b.y - (dy / dist) * r;
  const off = total > 1 ? (index - (total - 1) / 2) * 40 : 0;
  const mx = (ax + bx) / 2;
  const my = (ay + by) / 2 + off;
  return `M ${ax} ${ay} Q ${mx} ${my} ${bx} ${by}`;
}

/** Posición de la etiqueta, desplazada en perpendicular para no superponerse. */
export function edgeMid(a: GraphNode, b: GraphNode, index: number, total: number) {
  const dx = b.x - a.x;
  const dy = b.y - a.y;
  const dist = Math.hypot(dx, dy) || 1;
  const off = total > 1 ? (index - (total - 1) / 2) * 40 : 0;
  // perpendicular unitaria
  const px = -dy / dist;
  const py = dx / dist;
  return {
    x: (a.x + b.x) / 2 + px * off,
    y: (a.y + b.y) / 2 + py * off,
  };
}

/** Bucle sobre un mismo estado: arco por encima del nodo. */
export function selfLoopPath(a: GraphNode, index: number): string {
  const lift = 36 + index * 34;
  const x1 = a.x - NODE_W / 2 + 12;
  const x2 = a.x + NODE_W / 2 - 12;
  const y = a.y - NODE_H / 2;
  return `M ${x1} ${y} C ${x1 - 18} ${y - lift} ${x2 + 18} ${y - lift} ${x2} ${y}`;
}

export function selfLoopMid(a: GraphNode, index: number): { x: number; y: number } {
  // la etiqueta va justo encima de su arco
  return { x: a.x, y: a.y - NODE_H / 2 - 36 - index * 34 + 14 };
}
