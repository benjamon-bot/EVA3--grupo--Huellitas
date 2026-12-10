from django.urls import path
from .views.reportes import ReporteIngresos
from rest_framework.routers import SimpleRouter
from veterinaria.adaptadores.views.maestras import DuenoViewSet, MascotaViewSet, ServicioViewSet
from veterinaria.adaptadores.views.atenciones import AtencionViewSet

router = SimpleRouter()
router.register("duenos", DuenoViewSet, basename="duenos")
router.register("mascotas", MascotaViewSet, basename="mascotas")
router.register("servicios", ServicioViewSet, basename="servicios")
router.register("atenciones", AtencionViewSet, basename="atenciones")
urlpatterns = router.urls + [
    path("reportes/ingresos-por-servicio/", ReporteIngresos.as_view()),
]
