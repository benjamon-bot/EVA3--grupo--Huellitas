import React, { useState } from "react"

export function dinero(valor) {
  return "$" + Number(valor).toLocaleString("es-CL", {
    maximumFractionDigits: 2
  })
}

export function Aviso({ estado }) {
  if (estado.carga) return <p role="status">Procesando…</p>
  if (estado.error) return <p role="alert">{estado.error}</p>
  if (estado.ok) return <p role="status">{estado.ok}</p>
  return null
}

export function useAccion() {
  const [estado, cambiar] = useState({})
  async function ejecutar(accion, mensaje) {
    cambiar({ carga: true })
    try {
      await accion()
      cambiar({ ok: mensaje })
    } catch (error) {
      cambiar({ error: error.message })
    }
  }
  return { estado, ejecutar, limpiar: () => cambiar({}) }
}
