import React, { useState } from "react"
import { api, todas } from "./api"
import { Aviso, dinero, useAccion } from "./comun"
import Nueva from "./Nueva"
import Lista from "./Lista"

const estados = ["AGENDADA", "REALIZADA", "PAGADA", "CANCELADA"]
const fecha = x => new Date(x.fecha).toLocaleString("es-CL", {
  timeZone: "America/Santiago", dateStyle: "short", timeStyle: "short"
})

export default function Atenciones({ vet }) {
  const [registro, ver] = useState(null)
  const [opciones, crear] = useState(null)
  const [version, recargar] = useState(0)
  const { estado, ejecutar, limpiar } = useAccion()
  function guardar(x) {
    crear(null)
    ver(x)
    recargar(v => v + 1)
  }
  function nueva() {
    ejecutar(async () => {
      const [mascotas, lista] = await Promise.all([todas("mascotas"), todas("servicios")])
      const servicios = lista.filter(s => s.activo)
      if (!mascotas.length || !servicios.length) {
        throw new Error("Registra una mascota y un servicio activo antes de agendar.")
      }
      crear({ mascotas, servicios })
    })
  }
  function cambiar(destino) {
    if (!confirm("¿Cambiar la atención a " + destino + "?")) return
    ejecutar(async () => {
      const url = "atenciones/" + registro.id + "/estado/"
      guardar(await api(url, "PATCH", { estado: destino }))
    }, "Estado actualizado.")
  }
  function volver() {
    crear(null)
    ver(null)
    limpiar()
  }
  const acciones = registro?.estado === "AGENDADA"
    ? (vet ? ["REALIZADA", "CANCELADA"] : ["CANCELADA"])
    : registro?.estado === "REALIZADA" ? ["PAGADA"] : []
  return <>
    {opciones ? <Nueva {...opciones} ejecutar={ejecutar} cerrar={volver}
      guardar={guardar} ocupado={estado.carga} /> :
      registro ? <section className="panel">
        <h2>{registro.mascota} · {registro.estado}</h2>
        <p>{registro.dueno} · {fecha(registro)} · {registro.motivo}</p>
        {registro.diagnostico && <p>{registro.diagnostico}</p>}
        {registro.detalles.map(d => <p key={d.servicio_id}>
          {d.servicio} · {d.cantidad} × {dinero(d.precio_unitario)} = {dinero(d.subtotal)}
        </p>)}
        <h2>Total {dinero(registro.total)}</h2>
        {acciones.map(a => <button key={a} disabled={estado.carga}
          onClick={() => cambiar(a)}>
          {{ REALIZADA: "Marcar realizada", PAGADA: "Cobrar", CANCELADA: "Cancelar cita" }[a]}
        </button>)}
        <button className="suave" onClick={volver} disabled={estado.carga}>Volver</button>
      </section> : <button onClick={nueva} disabled={estado.carga}>+ Nueva atención</button>}
    <Aviso estado={estado} />
    {!opciones && !registro && <Lista tipo="atenciones" filtro="estado"
      opciones={estados} version={version}
      columnas={["Mascota", "Fecha", "Estado", "Total", "Detalle"]}
      fila={x => <tr key={x.id}>
        <td>{x.mascota}</td><td>{fecha(x)}</td><td>{x.estado}</td><td>{dinero(x.total)}</td>
        <td><button className="suave" disabled={estado.carga}
          onClick={() => ejecutar(async () => ver(await api("atenciones/" + x.id + "/")))}>
          Ver detalle
        </button></td>
      </tr>} />}
  </>
}
