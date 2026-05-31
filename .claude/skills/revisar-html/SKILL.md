---
name: revisar-html
description: Revisa el HTML del sitio de Agent Skills para verificar consistencia, accesibilidad básica y estructura correcta. Usar cuando el usuario diga "revisa el html", "checa el código", "está bien estructurado?", "hay errores?", o pida feedback sobre el código del sitio.
allowed-tools: Read, Grep
---

# Skill: Revisar HTML

Este es un sitio estático HTML/CSS/JS vanilla. El usuario sabe HTML y CSS básico, es su primer proyecto con skills.

## Qué revisar

### Estructura
- Cada `<section>` tiene `id` único
- Cada sección tiene `class="lesson"` o la clase que corresponda
- El nav tiene links a todas las secciones (`href="#id"`)
- No hay tags sin cerrar

### Consistencia
- Todas las secciones usan `.container` como wrapper
- Los títulos siguen jerarquía: `h1` solo en hero, `h2` en secciones, `h3` en bloques
- Los bloques de código usan siempre `.code-block > .code-header + pre > code`

### Accesibilidad básica
- Las imágenes tienen `alt`
- Los links tienen texto descriptivo (no "click aquí")
- El `<html>` tiene `lang="es"`

## Cómo reportar

Da feedback en este formato:
1. **Lo que está bien** — menciona 2-3 cosas correctas
2. **Problemas encontrados** — lista con línea aproximada y qué arreglar
3. **Sugerencia de mejora** — una sola, la más importante

Sé directo y breve. El usuario está aprendiendo, así que explica el *por qué* de cada problema.
