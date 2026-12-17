function esMayorEdad ( edad  )
{
  if ( edad >= 18 )
  {
    console.log("Es mayor de edad");
    return true;
  } else if ( edad < 0 ) {
    console.error(`La edad "${edad}" es incorrecta`);
  }
  return false;
}
module.exports = { esMayorEdad };
