from rest_framework.permissions import BasePermission, SAFE_METHODS

class PermisoClinica(BasePermission):
    def has_permission(self, request, view):
        user = request.user
        if not user.is_authenticated:
            return False
        if user.is_superuser or user.groups.filter(name="veterinario").exists():
            return True
        if not user.groups.filter(name="recepcion").exists():
            return False
        if request.method in SAFE_METHODS:
            return True
        if view.basename in ('duenos', 'mascotas'):
            return view.action in ('create', 'partial_update')
        if view.basename == 'atenciones':
            if view.action == 'create':
                return True
            if view.action == 'estado':
                estado = request.data.get('estado') if isinstance(request.data, dict) else None
                return estado in ('PAGADA', 'CANCELADA')
        return False

