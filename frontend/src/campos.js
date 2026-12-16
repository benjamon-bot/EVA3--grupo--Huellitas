const especies = ["PERRO", "GATO", "AVE", "CONEJO", "OTRO"]
export const fichas = {
  duenos: {
    nombre: "dueño", filtro: "rut", columnas: ["Nombre", "RUT", "Correo"],
    campos: [
      ["rut", "RUT", "text", true], ["nombre", "Nombre", "text", true],
      ["telefono", "Teléfono", "tel"], ["email", "Correo", "email"],
      ["direccion", "Dirección", "text"]
    ]
  },
  mascotas: {
    nombre: "mascota", filtro: "especie", opciones: especies,
    columnas: ["Nombre", "Especie", "Dueño"],
    campos: [
      ["nombre", "Nombre", "text", true], ["rut_dueno", "Dueño", [], true],
      ["especie", "Especie", especies, true], ["raza", "Raza", "text"],
      ["sexo", "Sexo", ["MACHO", "HEMBRA"]],
      ["fecha_nacimiento", "Nacimiento", "date"], ["activo", "Activo", "checkbox"]
    ]
  },
  servicios: {
    nombre: "servicio", filtro: "activo", opciones: ["true", "false"],
    columnas: ["Nombre", "Código", "Precio"],
    campos: [
      ["nombre", "Nombre", "text", true], ["codigo", "Código", "text", true],
      ["precio", "Precio", "number", true], ["descripcion", "Descripción", "text"],
      ["activo", "Activo", "checkbox"]
    ]
  }
}
