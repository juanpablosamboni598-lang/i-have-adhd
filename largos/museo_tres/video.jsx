// Lo que el motor necesita de este video. Al añadir una escena, se importa aquí.
import planos from './planos.json'; import tiempos from './tiempos.json';
import e01 from './escenas/01.jsx'; import e02 from './escenas/02.jsx'; import e03 from './escenas/03.jsx';
export default { planos, tiempos, escenas: { 1: e01, 2: e02, 3: e03 },
  // lo que lleva grabado la placa del marco en cada momento
  estado: (p) => (p.decorado !== 'retratos' ? {} : { etiqueta: p.i < 7 ? '' : p.escena < 17 ? 'M' : 'Muchacho que llegó tarde' }) };
