import React, { useState } from "react"
import { api } from "./api"
import { dinero } from "./comun"

export default function Nueva({ mascotas, servicios, ejecutar, cerrar, guardar, ocupado }) {
  const vacia = () => ({ servicio_id: "", cantidad: 1 })
  const [lineas, cambiar] = useState([vacia()])
  function editar(i, campo, valor) {
    cambiar(lineas.map((l, j) => j === i ? { ...l, [campo]: valor } : l))
  }
  function subtotal(l) {
    const s = servicios.find(x => x.id === Number(l.servicio_id))
    return Math.round(Number(s?.precio || 0) * 100) * Number(l.cantidad)
  }
  const total = lineas.reduce((suma, l) => suma + subtotal(l), 0)
  function enviar(e) {
    e.preventDefault()
    const datos = Object.fromEntries(new FormData(e.currentTarget))
    ejecutar(async () => {
      if (new Set(lineas.map(l => l.servicio_id)).size !== lineas.length) {
        throw new Error("Servicio repetido. Ajusta la cantidad en una sola línea.")
      }
      datos.detalles = lineas
      if (!datos.diagnostico) delete datos.diagnostico
      guardar(await api("atenciones/", "POST", datos))
    }, "Atención agendada.")
  }
  return <form className="panel" onSubmit={enviar}>
    <h2>Nueva atención</h2>
    <div className="campos">
      <label>Mascota<select name="mascota_id" required>
        <option value="">Selecciona</option>
        {mascotas.map(m => <option key={m.id} value={m.id}>
          {m.nombre} · {m.dueno} (#{m.id})
        </option>)}
      </select></label>
      <label>Fecha y hora de Chile<input type="datetime-local" name="fecha" required /></label>
      <label>Motivo<input name="motivo" required /></label>
      <label>Diagnóstico<input name="diagnostico" /></label>
    </div>
    {lineas.map((l, i) => <div className="fila" key={i}>
      <label>Servicio {i + 1}<select required value={l.servicio_id}
        onChange={e => editar(i, "servicio_id", e.target.value)}>
        <option value="">Selecciona</option>
        {servicios.map(s => <option key={s.id} value={s.id}>
          {s.nombre} · {dinero(s.precio)}
        </option>)}
      </select></label>
      <label>Cantidad<input type="number" min="1" required value={l.cantidad}
        onChange={e => editar(i, "cantidad", e.target.value)} /></label>
      <b>{dinero(subtotal(l) / 100)}</b>
      <button type="button" className="rojo" disabled={lineas.length === 1}
        onClick={() => cambiar(lineas.filter((_, j) => j !== i))}>Quitar</button>
    </div>)}
    <button className="suave" type="button"
      onClick={() => cambiar([...lineas, vacia()])}>+ Agregar servicio</button>
    <h2>Total estimado {dinero(total / 100)}</h2>
    <button disabled={ocupado}>Agendar</button>
    <button type="button" className="suave" onClick={cerrar} disabled={ocupado}>
      Volver
    </button>
  </form>
}
