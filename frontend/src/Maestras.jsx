import React, { useState } from "react"
import { api, todas } from "./api"
import { Aviso, dinero, useAccion } from "./comun"
import { fichas } from "./campos"
import Lista from "./Lista"

export default function Maestras({ tipo, vet }) {
  const ficha = fichas[tipo]
  const editable = vet || tipo !== "servicios"
  const [actual, abrir] = useState(null)
  const [duenos, cargar] = useState([])
  const [version, actualizar] = useState(0)
  const { estado, ejecutar, limpiar } = useAccion()
  const clave = x => x.id ?? x.rut
  function editar(x) {
    ejecutar(async () => {
      if (tipo === "mascotas") cargar(await todas("duenos"))
      abrir(x)
      window.scrollTo(0, 0)
    })
  }
  function guardar(e) {
    e.preventDefault()
    const datos = new FormData(e.currentTarget)
    const id = clave(actual)
    ejecutar(async () => {
      const cuerpo = {}
      for (const [campo, etiqueta, clase] of ficha.campos) {
        const valor = datos.get(campo)
        if (clase === "checkbox") cuerpo[campo] = datos.has(campo)
        else if (valor) cuerpo[campo] = valor
        else if (actual[campo] && campo !== "rut") {
          throw new Error("El servidor requiere conservar o reemplazar " + etiqueta)
        }
      }
      if (id) await api(tipo + "/" + id + "/", "PATCH", cuerpo)
      else await api(tipo + "/", "POST", cuerpo)
      abrir(null)
      actualizar(v => v + 1)
    }, "Registro guardado.")
  }
  function eliminar(x) {
    if (!confirm("¿Eliminar a " + x.nombre + "?")) return
    ejecutar(async () => {
      await api(tipo + "/" + clave(x) + "/", "DELETE")
      actualizar(v => v + 1)
    }, "Registro eliminado.")
  }
  const ocupado = estado.carga || !!actual
  return <>
    {editable && !actual && <button disabled={estado.carga}
      onClick={() => editar({})}>+ Crear {ficha.nombre}</button>}
    {actual && <form className="panel" onSubmit={guardar}>
      <h2>{clave(actual) ? "Editar" : "Crear"} {ficha.nombre}</h2>
      <div className="campos">
        {ficha.campos.map(([campo, texto, clase, requerido]) => {
          const valor = actual[campo] ?? ""
          return <label key={campo}>{texto}{requerido && " *"}
            {Array.isArray(clase) ? <select name={campo} required={requerido}
              defaultValue={valor}>
              <option value="">Selecciona</option>
              {campo === "rut_dueno" ? duenos.map(d =>
                <option key={d.rut} value={d.rut}>{d.nombre} · {d.rut}</option>) :
                clase.map(o => <option key={o}>{o}</option>)}
            </select> : clase === "checkbox" ?
              <input name={campo} type="checkbox" defaultChecked={actual.activo ?? true} /> :
              <input name={campo} type={clase} defaultValue={valor} required={requerido}
                readOnly={campo === "rut" && !!actual.rut} step="any" />}
          </label>
        })}
      </div>
      <button disabled={estado.carga}>Guardar</button>
      <button type="button" className="suave" disabled={estado.carga}
        onClick={() => { abrir(null); limpiar() }}>Cancelar</button>
    </form>}
    <Aviso estado={estado} />
    <Lista tipo={tipo} version={version} filtro={ficha.filtro} opciones={ficha.opciones}
      columnas={[...ficha.columnas, "Acciones"]} fila={x =>
        <tr key={clave(x)}>
          <td><b>{x.nombre}</b>{x.activo === false && " · Inactivo"}</td>
          <td>{x.rut ?? x.especie ?? x.codigo}</td>
          <td>{tipo === "servicios" ? dinero(x.precio) : x.dueno || x.email || "—"}</td>
          <td>{editable ? <button className="suave" disabled={ocupado}
            onClick={() => editar(x)}>Editar</button> : "Solo lectura"}
            {vet && <button className="rojo" disabled={ocupado}
              onClick={() => eliminar(x)}>Eliminar</button>}</td>
        </tr>} />
  </>
}