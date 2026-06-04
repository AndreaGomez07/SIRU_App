# SIRU - Sistema de Información y Registro Universitario

## Descripción

SIRU es un sistema académico universitario diseñado bajo una arquitectura cliente-servidor de tres capas, utilizando un backend monolítico modular para garantizar mantenibilidad, organización y facilidad operativa.

La solución busca soportar procesos académicos críticos como:

- Gestión de matrículas
- Historial académico
- Gestión financiera
- Generación de documentos oficiales
- Reportes institucionales
- Auditoría y trazabilidad

---

# Arquitectura

El sistema implementa:

- Arquitectura de tres capas (3-Tier Architecture)
- Backend monolítico modular

## Capas principales

### 1. Capa de presentación

Responsable de la interacción con los usuarios mediante interfaces web y móviles.

### 2. Capa de lógica de negocio

Implementada mediante módulos internos desacoplados que representan los principales dominios funcionales del sistema.

### 3. Capa de persistencia

Gestiona el almacenamiento y recuperación de la información institucional.

---

# Estructura del proyecto

```text
├── backend/
│   └── src/
│       ├── common/
│       │   ├── config/
│       │   └── utils/
│       │
│       └── modules/
│           ├── academic_history/
│           ├── audit/
│           ├── auth/
│           ├── documents/
│           ├── enrollment/
│           ├── payments/
│           └── reports/
│   
├── frontend/
│   ├── public/
│   └── src/
│   
├── database/
│   
├── docs/
│   
└── infrastructure/