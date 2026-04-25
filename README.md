# 📁 LAN Secure File Sharing (FastAPI)

A lightweight **local network file sharing system** built with FastAPI.  
It allows devices connected to the same network (or Windows hotspot) to:

- Upload files  
- Download files  
- Delete files  
- Access via browser (HTTP or HTTPS)  

---

# Project Structure

```
project/
│
├── server.py
├── config.py
├── ssl_cert.pem
├── ssl_key.pem
├── uploads/
├── requirements.txt
└── README.md
```
---

# 🚀 Features

- 🌐 Works over LAN or Windows Mobile Hotspot  
- 📤 File upload from any device (phone / laptop)  
- 📥 File download via browser  
- 🗑 File deletion from UI  
- 🔐 Optional HTTPS support  
- ⚡ Fast and lightweight (no database required)  

---

# 🖥️ How It Works (Important Concept)

## 📌 IMPORTANT SETUP REQUIREMENT (HOTSPOT MODE)

## Step 1 — Enable Windows Hotspot

1. Go to **Settings**
2. Open **Network & Internet**
3. Enable **Mobile Hotspot**
4. Connect your other device (phone/laptop)

---

## Step 2 — Identify IP Address

**After enabling hotspot and connected the other device you can see it and its ip**:

- Connected device IP for example:
```

192.168.137.10

```
- *So your PC (server) IP should be:*

```

192.168.137.1

```
---

## Step 3 — Open in Browser

On any connected device:

```

[http://192.168.137.1:9050](http://192.168.137.1:9050)

````

---

# ⚙️ Installation

## 1. Install dependencies

```bash
pip install -r requirements.txt
````

---

## 2. Run HTTP Server (Recommended)

```bash
uvicorn server:app --host 0.0.0.0 --port 9050
```

---

# 🌐 How to Access the App

After starting the server:

```

http://<192.168.137.1>:9050 --> **change 192.168.137.1 with your pc ip after enable the hospot as mentioned before**

```

---



# 🔄 HTTP vs HTTPS Mode

## ✅ HTTP Mode (Easier)

* No certificate setup required
* Best for LAN / hotspot usage
* Faster and simpler

👉 To enable HTTP mode, remove SSL from FastAPI run in the `server.py file` this find at the end of the code:

**replace this :**


```python
   uvicorn.run(
        "server:app",
        host=config.HOST,
        port=config.PORT,
        ssl_certfile="ssl_cert.pem",
        ssl_keyfile="ssl_key.pem",
    )
```
**`with`**
```python
uvicorn.run(
    "server:app",
    host="0.0.0.0",
    port=9050
)
```

---

## 🔐 HTTPS Mode (Secure)

* Requires SSL certificate
* More secure communication
* Slightly harder setup


---

# 📤 Features Usage

## Upload File

* Choose file
* Click Upload
* File appears instantly

## Download File

* Click file link
* File downloads immediately

## Delete File

* Click 🗑 delete button
* File removed from server

---

# ⚠️ Notes

* Devices MUST be on the same network (WiFi or hotspot)
* Firewall must allow port `9050`
* Use `0.0.0.0` for LAN access
* Some routers may block device-to-device communication (disable AP isolation)

---

# 🧠 Why Hotspot Mode is Recommended

Using Windows hotspot ensures:

* Same subnet: `192.168.137.x`
* Direct device communication
* No router isolation issues
* Reliable LAN file sharing



