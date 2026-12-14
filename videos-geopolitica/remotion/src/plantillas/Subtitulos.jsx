import React from 'react';
import {useCurrentFrame, useVideoConfig, spring, interpolate} from 'remotion';
import {ESTILOS} from './estilos';

// palabras: [{t: 'texto', ini: seg, fin: seg, clave?: true}] (sale de Whisper por palabra: datos.py)
// Bloques de 1 a maxPalabras; corta también en pausas > 0,35 s o tras . , ? !
export const agruparBloques = (palabras, max = 3) => {
  const bloques = []; let b = [];
  palabras.forEach((p, i) => {
    b.push(p);
    const sig = palabras[i + 1];
    const corte = b.length >= max || !sig || sig.ini - p.fin > 0.35 || /[.,?!…:;]$/.test(p.t);
    if (corte) { bloques.push(b); b = []; }
  });
  return bloques;
};

export const Subtitulos = ({palabras, canal = 'shorts', estilo: e2 = {}}) => {
  const f = useCurrentFrame(); const {fps, width, height} = useVideoConfig();
  const e = {...ESTILOS[canal], ...e2}; const t = f / fps;
  const bloques = React.useMemo(() => agruparBloques(palabras, e.maxPalabras), [palabras, e.maxPalabras]);
  const bloque = bloques.find((b, i) => t >= b[0].ini && t < (bloques[i + 1] ? bloques[i + 1][0].ini : b[b.length - 1].fin + 0.4));
  if (!bloque) return null;
  const tam = Math.round(width * e.subTam);
  return (
    <div style={{position: 'absolute', left: width * 0.08, right: width * 0.08, top: height * e.subY, transform: 'translateY(-50%)',
      display: 'flex', flexWrap: 'wrap', justifyContent: 'center', textAlign: 'center'}}>
      {bloque.map((p, i) => {
        const fr = Math.round(p.ini * fps);
        // pop elástico por palabra (está en la referencia Zost, sección 6)
        const s = spring({frame: f - fr, fps, config: {damping: 9, stiffness: 220, mass: 0.6}});
        const visible = f >= fr;
        return (
          <React.Fragment key={i}>{i > 0 && <span style={{display: 'inline-block', width: tam * 0.5}} />}<span style={{fontFamily: e.fuente, fontWeight: e.peso, fontSize: tam, lineHeight: 1.05,
            color: p.clave ? e.subClave : e.subBlanco, textTransform: 'uppercase',
            WebkitTextStroke: `${e.subBordePx * 2}px ${e.subBorde}`, paintOrder: 'stroke fill',
            textShadow: `0 ${tam * 0.06}px ${tam * 0.12}px rgba(0,0,0,.45)`,
            opacity: visible ? 1 : 0, display: 'inline-block',
            transform: `scale(${visible ? interpolate(s, [0, 1], [0.55, 1]) : 0.55})`}}>{p.t}</span></React.Fragment>
        );
      })}
    </div>
  );
};
