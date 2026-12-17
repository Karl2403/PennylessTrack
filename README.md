# 💰 PennylessTrack

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Build](https://img.shields.io/badge/build-passing-brightgreen.svg)
![Security](https://img.shields.io/badge/security-Gitleaks-brightgreen.svg)
![Status](https://img.shields.io/badge/status-active-success.svg)

PennylessTrack es una aplicación orientada al seguimiento, control y gestión de finanzas y gastos personales de forma sencilla, intuitiva y segura.

---

## 📖 Descripción del proyecto
PennylessTrack proporciona a los usuarios una herramienta centralizada para monitorear presupuestos, registrar transacciones cotidianas, clasificar gastos e ingresos por categorías y visualizar el balance financiero mensual en tiempo real.

### Características principales
- Registro ágil y categorización de movimientos monetarios.
- Resúmenes y métricas de balance mensual.
- Enfoque riguroso en privacidad y seguridad de datos.

---

## 🛠️ Tecnologías utilizadas
- **Lenguajes:** JavaScript / TypeScript / Python
- **Entorno / Frameworks:** Node.js / React
- **Control de versiones:** Git y GitHub
- **Seguridad:** Gitleaks (escaneo preventivo de secretos y credenciales)

---

## ⚙️ Instalación y ejecución

### Prerrequisitos
- [Git](https://git-scm.com/) instalado en tu equipo.
- [Node.js](https://nodejs.org/) (versión 18 o superior).

### Pasos para instalar y ejecutar
1. Clona el repositorio en tu máquina local:
   ```bash
   git clone [https://github.com/Karl2403/PennylessTrack.git](https://github.com/Karl2403/PennylessTrack.git)
   cd PennylessTrack

---

## Prácticas de Puesta en Producción Segura

Autor: **Carlos Quiles Gil de Avalle** — Curso de Especialización en Ciberseguridad.

Las entregas en PDF están en [`entregas/`](entregas/). Las evidencias (logs de ejecución, capturas y ficheros de laboratorio) están en [`evidencias/`](evidencias/) y [`practicas/`](practicas/).

| # | Práctica | Entrega (PDF) | Dónde se ejecutó |
|---|----------|---------------|------------------|
| 1 | Caja negra: particiones de equivalencia y valores límite | [`01-caja-negra-PE-AVL.pdf`](entregas/01-caja-negra-PE-AVL.pdf) | Local (pytest) |
| 2 | Complejidad ciclomática | [`02-complejidad-ciclomatica.pdf`](entregas/02-complejidad-ciclomatica.pdf) | Local (Node.js) |
| 3 | Esqueleto andante (`/health`, `/version`, CI) | [`03-esqueleto-andante.pdf`](entregas/03-esqueleto-andante.pdf) | Local + GitHub Actions |
| 4 | Imagen Docker y publicación en GHCR | [`04-imagen-docker-GHCR.pdf`](entregas/04-imagen-docker-GHCR.pdf) | GitHub Actions |
| 5 | Despliegue blue-green | [`05-despliegue-blue-green.pdf`](entregas/05-despliegue-blue-green.pdf) | GitHub Actions (`lab-bluegreen.yml`) |
| 6 | Semgrep (SAST) | [`06-semgrep-SAST.pdf`](entregas/06-semgrep-SAST.pdf) | GitHub Actions (`semgrep.yml`) |
| 7 | Fuzzing con AFL sobre Fuzzgoat | [`07-informe-fuzzing.pdf`](entregas/07-informe-fuzzing.pdf) | GitHub Actions (`lab-fuzzing.yml`) |
| 8 | Sandbox (Docker y Firejail) | [`08-sandbox.pdf`](entregas/08-sandbox.pdf) | GitHub Actions (`lab-sandbox.yml`) |
| 9 | Matriz comparativa de lenguajes (C, Python, Java, Rust) | [`09-matriz-comparativa-lenguajes.pdf`](entregas/09-matriz-comparativa-lenguajes.pdf) | GitHub Actions (`lab-lenguajes.yml`) |

La rama `demo-vulnerabilidad` contiene código vulnerable a propósito para la práctica de Semgrep; no debe fusionarse en `main`.
