<div align="center">

# 📡 Skywave FT8

**Una cara moderna, oscura y en una sola ventana para WSJT-X — mapa mundial en vivo, banderas y ayudas para tus primeros contactos en FT8.**

[![Última versión](https://img.shields.io/github/v/release/eddyv73/skywave-ft8?style=flat-square&color=F0B429&label=versión)](https://github.com/eddyv73/skywave-ft8/releases/latest)
[![Basado en WSJT-X 3.0.1](https://img.shields.io/badge/basado%20en-WSJT--X%203.0.1-2F81F7?style=flat-square)](https://wsjt.sourceforge.io/wsjtx.html)
[![Plataforma](https://img.shields.io/badge/plataforma-macOS%20(Apple%20Silicon)-7DA6FF?style=flat-square)](#compilar-en-macos)
[![Qt 5](https://img.shields.io/badge/Qt-5-41CD52?style=flat-square)](https://www.qt.io)
[![Licencia: GPL v3](https://img.shields.io/badge/licencia-GPL%20v3-17C964?style=flat-square)](COPYING)

[Descargar](#descargar) · [Qué trae](#qué-trae) · [Recorrido](#recorrido) · [Compilar](#compilar-en-macos) · [Primeros pasos](#primeros-pasos) · [Créditos](#créditos-y-licencia) · [English](README.md)

</div>

![Ventana principal de Skywave FT8](docs/screenshots/hero.png)

**Skywave FT8** es una versión **no oficial** de [WSJT-X](https://wsjt.sourceforge.io/wsjtx.html)
3.0.1 que rehace la interfaz con una idea: la banda se tiene que *ver*. Todo vive en una sola
ventana oscura con paneles acoplables — tabla de decodificaciones con banderas y distancias,
mapa en vivo con la línea gris, un letrero grande de "¿voy a transmitir?" y la cascada —
mientras el decodificador, la transmisión y el control del radio son los de WSJT-X, sin cambios.

> ⚠️ **Skywave FT8 no es el WSJT-X oficial ni está afiliado a su equipo.** El decodificador, la
> transmisión y el control del radio son los de WSJT-X, sin cambios. Lo que cambia es la
> interfaz. Si buscas el programa oficial, descárgalo de <https://wsjt.sourceforge.io>.

## Descargar

**[⬇ Descarga el instalador más reciente](https://github.com/eddyv73/skywave-ft8/releases/latest)** — macOS 15 o más nuevo, Apple Silicon (M1/M2/M3/M4…).

1. Descarga `Skywave-FT8-…-macOS-arm64.pkg` y ábrelo con doble clic.
2. El instalador no está notarizado por Apple, así que la primera vez macOS no lo deja abrir.
   Ve a **Ajustes del Sistema → Privacidad y seguridad**, baja hasta el final, haz clic en
   **Abrir de todos modos** y vuelve a abrirlo.
3. Abre **Skywave FT8** desde Aplicaciones.

Skywave FT8 guarda su propia configuración (perfil "Skywave"), así que nunca toca un WSJT-X
oficial instalado en la misma Mac. Cada versión la compila [GitHub Actions](.github/workflows/skywave-release.yml)
directamente desde este repositorio.

## Qué trae

- 🪟 **Una sola ventana con paneles acoplables** — cabecera tipo tablero, actividad de la banda,
  transmisión, mapa en vivo, cascada y "Mi QSO". Arrastra el título de un panel para sacarlo
  como ventana; doble clic lo regresa. El acomodo se guarda al salir.
- 📋 **Tabla de actividad** — UTC, barrita de señal, DT, Hz, estación con bandera, mensaje, país
  y distancia. Doble clic contesta; clic derecho para contestar, copiar el indicativo o el
  mensaje, o buscarlo en QRZ.com. Cada ciclo de 15 s va separado para leerlo de un vistazo.
- 🗺 **Mapa en vivo** — cuatro proyecciones: **centrado en tu estación** (azimutal: rumbo y
  distancia reales), **plano** (cilíndrica de Miller), **cónica** y **globo 3D** que se gira
  arrastrando. Las estaciones "laten" al llegar y se desvanecen con el tiempo; color por banda,
  tamaño por señal y borde blanco si llaman CQ.
- 🌗 **Línea gris** — sombra de la noche y la franja dorada del amanecer y el atardecer,
  actualizadas cada minuto.
- 🎯 **¿A quién le contesto?** — quienes llaman CQ ahorita, ordenados por probabilidad de
  contacto (se oyen fuerte y nadie les contesta).
- 📶 **Medidor de bandas** — abierta, regular, floja o cerrada, según lo oído en los últimos
  15 minutos.
- 🔴 **Letrero Armado / Al aire** — dice en grande si el siguiente ciclo **va a transmitir**
  (NO ARMADO · EN ESPERA · ARMADO · AL AIRE), con botón **Desarmar**.
- 🔔 **Avisos de macOS** — cuando aparece un país nuevo o alguien te contesta.
- 👂 **¿Quién me oye?** — los reportes de tu señal en PSK Reporter, dibujados en el mapa (solo
  consulta, nunca publica nada).
- 🌊 **Cascada** con paleta oscura nueva "XE". Los controles clásicos de WSJT-X siguen a un clic,
  en su propio panel.

## Recorrido

**Actividad de la banda — cada decodificación con bandera, país y distancia.** La barrita va de
rojo a verde; `~` marca una distancia estimada por el prefijo cuando la estación no mandó su
cuadrícula.

![Actividad de la banda](docs/screenshots/activity.png)

**Mapa en vivo — hacia dónde está abierta la banda, en este momento.** Línea gris, medidor de
bandas y la lista "¿A quién le contesto?". Aquí, 40 m de noche: Japón, Australia y Nueva Zelanda.

![Mapa en vivo](docs/screenshots/map.png)

**Transmisión — bandas, el letrero de armado y tus mensajes.** Un botón por banda; el letrero te
dice claramente si estás por salir al aire.

<p align="center"><img src="docs/screenshots/transmit.png" alt="Panel de transmisión" width="300"></p>

**Cascada y Mi QSO — lo que mandas y lo que te contestan en tu frecuencia RX.**

![Cascada y Mi QSO](docs/screenshots/waterfall.png)

## Compilar en macOS

Probado en macOS 15+ (Apple Silicon) con Homebrew.

```sh
brew install qt@5 boost gcc fftw libusb cmake autoconf automake libtool pkg-config

# Hamlib 4.7.1, compilado aparte
git clone --depth 1 --branch 4.7.1 https://github.com/Hamlib/Hamlib.git hamlib-src
cd hamlib-src && ./bootstrap && ./configure --prefix="$PWD/../hamlib-prefix" \
  --disable-shared --enable-static --without-cxx-binding
make -j"$(sysctl -n hw.ncpu)" && make install && cd ..

# Skywave FT8
git clone https://github.com/eddyv73/skywave-ft8.git
cmake -S skywave-ft8 -B build -DCMAKE_BUILD_TYPE=Release \
  -DCMAKE_OSX_DEPLOYMENT_TARGET=14.0 \
  -DCMAKE_Fortran_COMPILER="$(brew --prefix gcc)/bin/gfortran" \
  -DCMAKE_PREFIX_PATH="$PWD/hamlib-prefix;$(brew --prefix qt@5);$(brew --prefix libusb);$(brew --prefix fftw);$(brew --prefix boost)"
cmake --build build -j"$(sysctl -n hw.ncpu)"
cmake --install build --prefix instalado
codesign --force --deep -s - instalado/wsjtx.app
```

- `CMAKE_OSX_DEPLOYMENT_TARGET=14.0` es necesario: el valor original (10.12) ya no compila con
  el libc++ actual.
- `cmake --install` puede mostrar errores de `fixup_bundle`; la app funciona igual.
- Esa compilación usa las librerías de Homebrew de tu Mac. Para armar una app completa como la
  que se publica, sigue los pasos del [pipeline de publicación](.github/workflows/skywave-release.yml)
  (`macdeployqt` más [Darwin/bundle_deps.py](Darwin/bundle_deps.py)).

## Primeros pasos

1. [Descarga](#descargar) el instalador, o compílalo tú mismo (arriba).
2. Abre **Skywave FT8** y pon en Ajustes tu indicativo, cuadrícula, radio y tarjeta de sonido,
   igual que en WSJT-X. Usa su propio perfil ("Skywave"); para abrir otro al mismo tiempo, usa
   `open -n "/Applications/Skywave FT8.app" --args --rig-name=OTRO`.
3. Elige banda con los botones y presiona **Monitor**. En un ciclo de 15 s verás las
   decodificaciones en la tabla y en el mapa.
4. Para contestarle a alguien, doble clic en su línea. Fíjate en el letrero: no sale nada al
   aire hasta que diga **ARMADO**.

> Skywave FT8 transmite igual que WSJT-X. Antes de activar la transmisión, revisa que tu antena
> esté sintonizada y que tu licencia permita esa banda.

## Estructura del proyecto

Skywave FT8 conserva el árbol de código de WSJT-X; la interfaz nueva vive en unos cuantos widgets:

```
.
├── widgets/
│   ├── XeHeader.*           # cabecera: frecuencia, banda, barra del ciclo, estado
│   ├── XeDecodeTable.*      # tabla de actividad con banderas, país y distancia
│   ├── MapWindow.*          # mapa en vivo, proyecciones, línea gris, "¿a quién le contesto?"
│   └── mainwindow.*         # una sola ventana con paneles acoplables, letrero de armado
├── contrib/QDarkStyleSheet/ # tema oscuro
├── docs/screenshots/        # imágenes del README
└── README-WSJT-X.md         # el README original de WSJT-X
```

Para ver todos los cambios contra el código original:

```sh
git diff upstream-3.0.1 HEAD
```

## Ideas a futuro

Para continuar (las contribuciones son bienvenidas):

- Un instalador notarizado, y versiones para Mac Intel, Linux y Windows.
- Interfaz en inglés (traducciones).
- Bitácora con los países trabajados en el mapa.

## Créditos y licencia

WSJT-X es obra de Joe Taylor, K1JT, Steve Franke, K9AN, Bill Somerville, G4WJS, y el equipo de
desarrollo de WSJT. Ver [README-WSJT-X.md](README-WSJT-X.md) y [AUTHORS](AUTHORS).

Skywave FT8 se distribuye bajo la misma licencia, **GNU GPL v3** (ver [COPYING](COPYING)). El
historial de git empieza con el código original de WSJT-X 3.0.1 sin cambios (etiqueta
`upstream-3.0.1`). Los contornos de los continentes del mapa son de dominio público (Natural Earth).
