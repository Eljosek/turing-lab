/**
 * Esquema del modelo de Turing (1936), dibujado en SVG puro.
 * Cinta semiinfinita, cabezal de lectura/escritura y control finito de estados.
 *
 * Coordenadas: el cabezal y la celda que lee comparten el mismo centro (380).
 */
const CW = 44;        // ancho de celda
const N = 11;         // número de celdas visibles
const HEAD_IDX = 4;   // celda bajo el cabezal
const X0 = 182;       // cinta: X0 + HEAD_IDX * CW + CW / 2 = 380
const TAPE_Y = 196;
const TAPE_H = 44;
const HEAD_X = X0 + HEAD_IDX * CW + CW / 2; // 380
const SYMS = ['a', 'a', 'b', 'b', 'b', '□', '□', '□', '□', '□', '□'];

export default function TuringDiagram() {
  return (
    <svg
      viewBox="0 0 720 330"
      className="diagram"
      role="img"
      aria-label="Esquema de la máquina de Turing: el control de estados se comunica con el cabezal, que lee y escribe sobre una celda de la cinta infinita"
    >
      <defs>
        <marker id="td-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto">
          <path d="M0 0 L10 5 L0 10 z" fill="var(--brass)" />
        </marker>
        <marker id="td-arrow-mute" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto">
          <path d="M0 0 L10 5 L0 10 z" fill="var(--muted)" />
        </marker>
      </defs>

      {/* ---------- control de estados ---------- */}
      <g>
        <rect x={HEAD_X - 144} y={12} width={288} height={58} rx={7} className="d-ctrl" />
        <text x={HEAD_X} y={38} textAnchor="middle" className="d-ctrl-title">control de estados</text>
        <text x={HEAD_X} y={57} textAnchor="middle" className="d-ctrl-state">estado actual: q₀</text>
      </g>

      {/* control → cabezal, con la etiqueta del estado al costado */}
      <path d={`M ${HEAD_X} 70 L ${HEAD_X} 126`} className="d-link" markerEnd="url(#td-arrow)" />
      <path d={`M ${HEAD_X + 26} 80 C ${HEAD_X + 62} 94, ${HEAD_X + 62} 112, ${HEAD_X + 34} 124`} className="d-link d-link-quiet" markerEnd="url(#td-arrow-mute)" />
      <text x={HEAD_X + 68} y={104} className="d-note">estado</text>

      {/* ---------- cabezal ---------- */}
      <g>
        <rect x={HEAD_X - 32} y={128} width={64} height={32} rx={4} className="d-head-box" />
        <text x={HEAD_X} y={149} textAnchor="middle" className="d-head-label">cabezal</text>
        <path d={`M ${HEAD_X} 160 L ${HEAD_X} 174`} className="d-link" />
        <polygon points={`${HEAD_X},196 ${HEAD_X - 14},172 ${HEAD_X + 14},172`} className="d-head" />
      </g>

      {/* ---------- operaciones ---------- */}
      <g>
        <text x={HEAD_X - 82} y={149} textAnchor="end" className="d-op-label">escribe</text>
        <path d={`M ${HEAD_X - 66} 132 L ${HEAD_X - 66} 170`} className="d-op-arrow" markerEnd="url(#td-arrow-mute)" />
        <text x={HEAD_X + 72} y={128} className="d-op-label">avanza →</text>
        <path d={`M ${HEAD_X + 68} 144 L ${HEAD_X + 108} 144`} className="d-op-arrow" markerEnd="url(#td-arrow-mute)" />
      </g>

      {/* ---------- cinta ---------- */}
      <g>
        {Array.from({ length: N }, (_, i) => {
          const x = X0 + i * CW;
          const isHead = i === HEAD_IDX;
          return (
            <g key={i}>
              <rect x={x} y={TAPE_Y} width={CW} height={TAPE_H} className={isHead ? 'd-cell-head' : 'd-cell'} />
              <text x={x + CW / 2} y={TAPE_Y + 29} textAnchor="middle" className={isHead ? 'd-glyph-head' : 'd-glyph'}>
                {SYMS[i]}
              </text>
            </g>
          );
        })}
        <text x={X0 - 28} y={TAPE_Y + 29} className="d-dots">···</text>
        <text x={X0 + N * CW + 16} y={TAPE_Y + 29} className="d-dots">···</text>
      </g>

      {/* ---------- anotaciones ---------- */}
      <text x={HEAD_X} y={TAPE_Y + TAPE_H + 26} textAnchor="middle" className="d-reads">
        lee « b »
      </text>
      <text x={X0} y={TAPE_Y + TAPE_H + 54} className="d-note d-note-left">
        cinta infinita a la izquierda y a la derecha
      </text>
    </svg>
  );
}
