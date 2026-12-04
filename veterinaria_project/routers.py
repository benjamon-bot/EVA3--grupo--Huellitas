"""
Router de bases de datos de Huellitas.

default: SQLite.
Almacena usuarios, grupos, permisos,
sesiones y tokens de Django.

negocio: Oracle.
Almacena duenos, mascotas, servicios,
atenciones y detalle_atencion.

El router impide ejecutar migraciones
sobre las tablas de Oracle.
"""
APPS_NEGOCIO = {"veterinaria"}

class NegocioRouter:
    
    def db_for_read(self, model, **hints):
        return "negocio" if model._meta.app_label in APPS_NEGOCIO else "default"
    
    def db_for_write(self, model, **hints):
        return "negocio" if model._meta.app_label in APPS_NEGOCIO else "default"
    
    def allow_relation(self, obj1, obj2, **hints):
        # Solo se relacionan modelos que viven en la misma base
        return self.db_for_read(type(obj1)) == self.db_for_read(type(obj2))
    
    def allow_migrate(self, db, app_label, model_name=None, **hints):
    # Nada se migra en Oracle. En SQLite van las tablas de Django; los
    # modelos de negocio no, porque sus tablas ya estan en tu esquema.
        if db == "negocio":
            return False
        return app_label not in APPS_NEGOCIO