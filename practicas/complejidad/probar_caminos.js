const { esMayorEdad } = require('./esMayorEdad');
const casos = [
  ['Camino 1 (1-2-6)   edad>=18', 20, true],
  ['Camino 2 (1-3-5-6) 0<=edad<18', 10, false],
  ['Camino 3 (1-3-4-5-6) edad<0', -1, false],
];
let ok = true;
for (const [nombre, entrada, esperado] of casos) {
  console.log(`\n>>> ${nombre}: esMayorEdad(${entrada})`);
  const r = esMayorEdad(entrada);
  console.log(`    devuelve ${r} (esperado ${esperado}) -> ${r === esperado ? 'OK' : 'FALLO'}`);
  ok = ok && r === esperado;
}
console.log('\nValores limite adicionales:');
for (const e of [17, 18, -1, 0]) console.log(`  esMayorEdad(${e}) ->`, esMayorEdad(e));
process.exit(ok ? 0 : 1);
