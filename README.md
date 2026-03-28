EQUIPO LCK

Lizbeth
Christian
Kato

http://192.168.0.157:8000/docs


# API para Ejecución Controlada de Comandos Linux

## 📌 Descripción

API REST desarrollada con FastAPI que permite ejecutar comandos Linux predefinidos de forma segura.

---

## 🚀 Ejecución

```bash
pip install fastapi uvicorn
uvicorn main:app --reload
```

---

## 🌐 Acceso

* API: http://127.0.0.1:8000
* Docs: http://192.168.0.157:8000/docs

---

## 📡 Endpoint

### POST `/system/execute`

**Request:**

```json
{
  "command": "uptime",
  "params": []
}
```

**Response:**

```json
{
  "output": "resultado",
  "error": ""
}
```

---

## 🔐 Seguridad

* Solo comandos permitidos (`uptime`, `whoami`, `date`)
* No se permiten parámetros
* Uso seguro de `subprocess`
* Timeout de ejecución

---
