import React, { useState } from "react"
import { api } from "./api"
import { Aviso, dinero, useAccion } from "./comun"

export default function Reporte() {
  const [filas, mostrar] = useState(null)
  const { estado, ejecutar } = useAccion()
  function consultar(e) {
    e.preventDefault()
    const rango = new URLSearchParams(new FormData(e.currentTarget))
    mostrar(null)
    ejecutar(async () => {
      mostrar(await api("reportes/ingresos-por-servicio/?" + rango))
    }, "Consulta completada.")
  }
  return <section className="panel">
    <h2>Ingresos por servicio</h2>
    <p>Atenciones pagadas según su fecha de atención en Chile.</p>
    <form className="fila" onSubmit={consultar}>
      <label>Desde<input type="date" name="desde" required /></label>
      <label>Hasta<input type="date" name="hasta" required /></label>
      <button disabled={estado.carga}>Consultar</button>
    </form>
    <Aviso estado={estado} />
    {filas && (filas.length === 0 ? <p>Sin ingresos en el período.</p> :
      <table>
        <thead><tr><th>Servicio</th><th>Ingresos</th></tr></thead>
        <tbody>{filas.map(s => <tr key={s.servicio_id}>
          <td>{s.servicio}</td><td>{dinero(s.ingresos)}</td>
        </tr>)}</tbody>
        <tfoot><tr><th>Total</th><th>{dinero(filas.reduce(
          (suma, s) => suma + Math.round(Number(s.ingresos) * 100), 0) / 100)}
        </th></tr></tfoot>
      </table>)}
  </section>
}
