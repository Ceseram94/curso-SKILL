---
name: nueva-seccion
description: Agrega una nueva sección de contenido al sitio de Agent Skills. Usar cuando el usuario quiera agregar una lección, tema, concepto o bloque de contenido nuevo a la página web. También usar cuando diga "agrega", "crea una sección", "escribe sobre X tema del curso".
allowed-tools: Read, Edit, Write
---

# Skill: Nueva Sección

Este sitio explica cómo funcionan los Agent Skills de Claude Code. Está construido con HTML/CSS/JS vanilla.

## Estructura de una sección

Cada sección del sitio sigue este patrón HTML:

```html
<section class="lesson" id="nombre-leccion">
  <div class="container">
    <div class="lesson-header">
      <span class="lesson-number">Lección N</span>
      <h2>Título de la Lección</h2>
      <p class="lesson-desc">Descripción breve de lo que aprenderás.</p>
    </div>
    <div class="lesson-body">
      <!-- bloques de contenido aquí -->
    </div>
  </div>
</section>
```

## Bloques de contenido disponibles

### Bloque de texto con icono
```html
<div class="content-block">
  <div class="block-icon">📁</div>
  <div class="block-text">
    <h3>Título</h3>
    <p>Descripción...</p>
  </div>
</div>
```

### Bloque de código
```html
<div class="code-block">
  <div class="code-header">SKILL.md</div>
  <pre><code>---
name: nombre-skill
description: Descripción del skill.
---

Instrucciones aquí.</code></pre>
</div>
```

### Lista de puntos clave
```html
<div class="key-points">
  <h3>Puntos clave</h3>
  <ul>
    <li><strong>Concepto:</strong> Explicación breve</li>
  </ul>
</div>
```

### Comparativa (tabla)
```html
<div class="comparison-table">
  <table>
    <thead>
      <tr><th>Feature</th><th>Cuándo usar</th></tr>
    </thead>
    <tbody>
      <tr><td>Skills</td><td>Tarea específica, bajo demanda</td></tr>
    </tbody>
  </table>
</div>
```

## Pasos para agregar una sección

1. Lee el archivo `index.html` para ver dónde va la nueva sección
2. Inserta la sección antes del cierre de `<main>` o después de la última `<section>`
3. Agrega el link al nav: `<a href="#nombre-leccion">Título</a>`
4. Usa los bloques de contenido que mejor representen la información
5. Mantén el español como idioma del sitio
