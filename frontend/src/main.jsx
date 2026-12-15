import React, { useEffect, useState } from "react"
import { createRoot } from "react-dom/client"
import { PawPrint, Users, Stethoscope, ChartColumn, HeartPulse } from "lucide-react"
import { api } from "./api"
import { Aviso, useAccion } from "./comun"
import Maestras from "./Maestras"
import Atenciones from "./Atenciones"
import Reporte from "./Reporte"
import "./estilos.css"

const menu = {
  mascotas: ["Mascotas", PawPrint], duenos: ["Dueños", Users],
  servicios: ["Servicios", Stethoscope], atenciones: ["Atenciones", HeartPulse],
  reporte: ["Ingresos", ChartColumn]
}
function ruta() {
  const clave = location.hash.slice(2)
  return Object.hasOwn(menu, clave) ? clave : "mascotas"
}
function App() {
  const [usuario, sesion] = useState(undefined)
  const [vista, navegar] = useState(ruta)
  const { estado, ejecutar, limpiar } = useAccion()
  useEffect(() => {
    function salir() {
      sesion(null)
      location.hash = "/login"
    }
    function cambio() {
      navegar(ruta())
    }
    window.addEventListener("sin-sesion", salir)
    window.addEventListener("hashchange", cambio)
    ejecutar(async () => {
      try {
        sesion(await api("auth/me/"))
      } catch (error) {
        salir()
        if (error.status !== 401) throw error
      }
    })
    return () => {
      window.removeEventListener("sin-sesion", salir)
      window.removeEventListener("hashchange", cambio)
    }
  }, [])
  useEffect(() => {
    if (usuario === null) location.hash = "/login"
    if (usuario && location.hash !== "#/" + vista) location.hash = "/" + vista
    function proteger() {
      if (!usuario) location.hash = "/login"
      else if (location.hash === "#/login") location.hash = "/mascotas"
    }
    window.addEventListener("hashchange", proteger)
    return () => window.removeEventListener("hashchange", proteger)
  }, [usuario, vista])
  function entrar(evento) {
    evento.preventDefault()
    const datos = Object.fromEntries(new FormData(evento.currentTarget))
    ejecutar(async () => {
      await api("auth/login/", "POST", datos)
      sesion(await api("auth/me/"))
      location.hash = "/mascotas"
    })
  }
  function cerrar() {
    ejecutar(async () => {
      await api("auth/logout/", "POST")
      sesion(null)
    })
  }
  const marca = <strong className="marca"><PawPrint /> Huellitas</strong>
  if (usuario === undefined) return <main>Recuperando sesión…</main>
  if (!usuario) return <main className="acceso">
    <form className="panel" onSubmit={entrar}>
      {marca}<h1>Iniciar sesión</h1>
      <label>Usuario<input name="username" autoComplete="username" required /></label>
      <label>Contraseña<input name="password" type="password" required
        autoComplete="current-password" /></label>
      <Aviso estado={estado} />
      <button disabled={estado.carga}>Ingresar</button>
    </form>
  </main>
  const vet = usuario.roles.includes("veterinario")
  const recepcion = usuario.roles.includes("recepcion")
  return <>
    <header>{marca}
      <span>{usuario.username} · {usuario.roles.join(", ") || "Sin grupo"}</span>
      <button className="suave" disabled={estado.carga} onClick={cerrar}>Salir</button>
    </header>
    <main>
      <Aviso estado={estado} />
      {vet || recepcion ? <>
        <nav>{Object.entries(menu).map(([id, [texto, Icono]]) =>
          <a key={id} href={"#/" + id} onClick={limpiar}
            aria-current={vista === id ? "page" : undefined}>
            <Icono size={18} />{texto}
          </a>)}</nav>
        <h1>{menu[vista][0]}</h1>
        {vista === "reporte" ? <Reporte /> :
          vista === "atenciones" ? <Atenciones vet={vet} /> :
          <Maestras key={vista} tipo={vista} vet={vet} />}
      </> : <p role="alert">Usa una cuenta del grupo veterinario o recepcion.</p>}
    </main>
  </>
}
createRoot(document.getElementById("root")).render(<App />)
