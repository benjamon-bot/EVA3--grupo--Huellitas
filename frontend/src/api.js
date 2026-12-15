const base = (import.meta.env.VITE_API_URL || "http://localhost:8000/api")
  .replace(/\/+$/, "")

function mensajes(obj, campo = "") {
  if (!obj || typeof obj !== "object") return campo + " " + obj
  return Object.entries(obj).map(([clave, valor]) => {
    const nombre = Array.isArray(obj) ? campo : campo + " " + clave
    return mensajes(valor, nombre.trim())
  }).filter(Boolean).join(" · ")
}

export async function api(ruta, metodo = "GET", datos) {
  const headers = { Accept: "application/json" }
  if (metodo !== "GET") {
    const csrf = await api("auth/csrf/")
    headers["X-CSRFToken"] = csrf.csrfToken
  }
  if (datos) headers["Content-Type"] = "application/json"
  let respuesta
  try {
    respuesta = await fetch(base + "/" + ruta, {
      method: metodo, credentials: "include", headers,
      body: JSON.stringify(datos)
    })
  } catch {
    throw new Error("Sin conexión con Django. Revisa el servidor y la URL.")
  }
  if (respuesta.status === 204) return null
  const json = await respuesta.json().catch(() => null)
  if (respuesta.status === 401) {
    window.dispatchEvent(new Event("sin-sesion"))
  }
  if (!respuesta.ok || !json) {
    const texto = json?.mensaje || json?.detail || "Revisa la respuesta de la API."
    const detalle = mensajes(json?.errores || {})
    const error = new Error([respuesta.status, texto, detalle].join(" ").trim())
    error.status = respuesta.status
    throw error
  }
  return json
}

export async function todas(recurso) {
  const filas = []
  let pagina = 1
  while (true) {
    const parte = await api(recurso + "/?tamano=50&page=" + pagina)
    filas.push(...parte.results)
    if (!parte.next) return filas
    pagina++
  }
}
