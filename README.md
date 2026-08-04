# ERP Inmobiliario — Correcciones técnicas

Código funcional de las soluciones a los dos problemas identificados en el ERP Inmobiliario.

## Problemas resueltos

- **Problema 1 — BD:** Inconsistencias en el reporte de valor del portafolio. Suma multi-moneda sin segregación y contratos huérfanos por ausencia de FK.
- **Problema 2 — Permisos:** Fuga de acceso en endpoint HTMX. `module_dashboard_fragment` no validaba permisos de módulo.

## Archivos

```
erp-inmobiliario-fixes/
├── app/
│   ├── models.py       # Modelos corregidos: DecimalField, ForeignKey con PROTECT, status orphan
│   ├── decorators.py   # require_module_permission: whitelist + permiso + logging
│   └── views.py        # Vistas con decorador aplicado en dashboard y fragmento HTMX
└── reports/
    └── services.py     # Reportes segregados por moneda y health check de calidad de datos
```
