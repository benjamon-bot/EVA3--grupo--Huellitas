import React, { useState, useEffect } from "react"
import { api } from "./api"

export default function Lista({ tipo, filtro, opciones, version, columnas, fila }) {
  const [pagina, ir] = useState(1)
  const [consulta, buscar] = useState("")
  const [datos, guardar] = useState(null)
  const [error, fallo] = useState("")
  useEffect(() => { ir(1) }, [version])
  useEffect(() => {
    let vigente = true
    guardar(null)
    fallo("")
    api(tipo + "/?page=" + pagina + "&" + consulta)
      .then(res => { if (vigente) guardar(res) })
      .catch(e => { if (vigente) fallo(e.message) })
    return () => { vigente = false }
  }, [tipo, consulta, pagina, version])
  function aplicar(e) {
    e.preventDefault()
    const campos = new FormData(e.currentTarget)
    buscar(new URLSearchParams(campos).toString())
    ir(1)
  }
  return <section className="panel">
    <form className="fila" onSubmit={aplicar}>
      <label>Buscar<input name="buscar" type="search" placeholder="Escribe aquí" /></label>
      <label>Filtrar por {filtro}
        {opciones ? <select name={filtro}>
          <option value="">Todos</option>
          {opciones.map(o => <option key={o} value={o}>
            {o === "true" ? "Activo" : o === "false" ? "Inactivo" : o}
          </option>)}
        </select> : <input name={filtro} placeholder="RUT sin puntos" />}
      </label>
      <button>Buscar</button>
      <button type="reset" className="suave"
        onClick={() => { buscar(""); ir(1) }}>Limpiar</button>
    </form>
    {error ? <p role="alert">{error}</p> : !datos ? <p>Cargando…</p> :
      !datos.count ? <p>Sin resultados.</p> : <>
        <div className="tabla"><table>
          <thead><tr>{columnas.map(c => <th key={c}>{c}</th>)}</tr></thead>
          <tbody>{datos.results.map(fila)}</tbody>
        </table></div>
        <footer>
          <span>{datos.count} registros · Página {pagina}</span>
          <button className="suave" disabled={!datos.previous}
            onClick={() => ir(pagina - 1)}>Anterior</button>
          <button className="suave" disabled={!datos.next}
            onClick={() => ir(pagina + 1)}>Siguiente</button>
        </footer>
      </>}
  </section>
}
