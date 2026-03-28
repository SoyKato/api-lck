EQUIPO LCK

Lizbeth
Christian
Kato

http://192.168.0.157:8000/docs


# :page_facing_up: Análisis de Servicio Web en Red Local

## :jigsaw: Descripción General

En esta actividad se realizó la exploración de un servicio web disponible dentro de una red local privada. El objetivo fue identificar servicios activos, analizar su comportamiento y obtener información relevante sobre su funcionamiento interno.

---

## :globe_with_meridians: Conexión a la Red

Se estableció conexión a una red protegida mediante autenticación por contraseña, lo que permitió acceder a dispositivos dentro del rango de direcciones IP privadas.

---

## :mag: Identificación del Servicio

Se identificó un host activo en la siguiente dirección:

```
192.168.0.242
```

Con un servicio web expuesto en el puerto:

```
4096
```

---

## :satellite: Interacción con el Servicio

Se realizó una solicitud HTTP tipo **POST** al endpoint:

```
/doc
```

### :test_tube: Ejemplo de solicitud:

```
POST http://192.168.0.242:4096/doc
```

---

## :inbox_tray: Respuesta del Servidor

El servidor respondió con un documento HTML que corresponde a una aplicación web moderna (Single Page Application).

### :receipt: Características detectadas:

* Uso de JavaScript modular (`type="module"`)
* Carga de archivos estáticos desde `/assets/`
* Interfaz renderizada dinámicamente en el cliente
* Nombre de la aplicación identificado como:

```
OpenCode
```

---

## :gear: Tecnologías Identificadas

A partir del análisis del HTML, se infiere el uso de:

* Framework frontend (posiblemente React, Vue o similar)
* Archivos compilados y minimizados:

  ```
  /assets/index-DybCx3KW.js
  /assets/index-CP8IOdEh.css
  ```
* Aplicación tipo SPA (Single Page Application)

---

## :mag_right: Análisis Realizado

Durante la exploración se realizaron las siguientes acciones:

* Conexión a red privada
* Identificación de host activo
* Detección de puerto abierto (4096)
* Envío de solicitud HTTP (POST)
* Análisis de respuesta HTML
* Identificación de estructura frontend

---

## :pushpin: Observaciones

* El endpoint `/doc` no corresponde a una API REST, sino que devuelve la interfaz web.
* Es probable que los endpoints reales estén definidos dentro del archivo JavaScript principal.
* La aplicación requiere ejecución de JavaScript para su correcto funcionamiento.

---

## :rocket: Recomendaciones

Para continuar con el análisis se sugiere:

1. Inspeccionar el archivo JavaScript principal:

   ```
   /assets/index-DybCx3KW.js
   ```

2. Buscar posibles endpoints internos como:

   * `/api`
   * `/login`
   * `/token`
   * `/graphql`

3. Realizar pruebas adicionales con métodos GET en:

   ```
   /
   /doc
   ```

4. Utilizar herramientas de enumeración de directorios para descubrir rutas ocultas.

---

## :brain: Conclusión

Se logró identificar un servicio web activo en la red local, así como determinar que se trata de una aplicación moderna basada en frontend dinámico. Aunque no se accedió directamente a una API funcional, se obtuvieron indicios suficientes para continuar con un análisis más profundo del sistema.

---
