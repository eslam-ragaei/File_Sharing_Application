import os
from fastapi import FastAPI, UploadFile, File
from fastapi.responses import HTMLResponse, FileResponse
import uvicorn
import config

app = FastAPI()

os.makedirs(config.UPLOAD_FOLDER, exist_ok=True)


# -------------------------
# HOME PAGE
# -------------------------
@app.get("/", response_class=HTMLResponse)
def home():

    files = os.listdir(config.UPLOAD_FOLDER)

    file_list = ""
    for f in files:
        file_list += f"""
        <li>
            {f}
            <a href="/download/{f}" target="_blank">⬇ Download</a>
            <button onclick="deleteFile('{f}')">🗑 Delete</button>
        </li>
        """

    return f"""
<!DOCTYPE html>
<html>
<head>
    <title>Secure LAN File Share</title>
</head>

<body>

<h2>Upload File</h2>

<input type="file" id="fileInput">
<button onclick="uploadFile()">Upload</button>

<p id="msg"></p>

<hr>

<h2>Available Files</h2>
<ul>
{file_list}
</ul>

<script>

// ---------------- UPLOAD ----------------
async function uploadFile() {{
    const fileInput = document.getElementById("fileInput");
    const msg = document.getElementById("msg");

    if (!fileInput.files.length) {{
        msg.innerText = "Please select a file";
        return;
    }}

    const formData = new FormData();
    formData.append("file", fileInput.files[0]);

    msg.innerText = "Uploading...";

    try {{
        const res = await fetch("/upload", {{
            method: "POST",
            body: formData
        }});

        const data = await res.json();
        msg.innerText = "Uploaded: " + data.file;

        setTimeout(() => {{
            location.reload();
        }}, 500);

    }} catch (err) {{
        msg.innerText = "Upload failed";
    }}
}}


// ---------------- DELETE ----------------
async function deleteFile(filename) {{

    const msg = document.getElementById("msg");

    if (!confirm("Delete " + filename + "?")) {{
        return;
    }}

    try {{
        const res = await fetch("/delete/" + filename);
        const data = await res.json();

        msg.innerText = data.status + ": " + filename;

        setTimeout(() => {{
            location.reload();
        }}, 500);

    }} catch (err) {{
        msg.innerText = "Delete failed";
    }}
}}

</script>

</body>
</html>
"""


# -------------------------
# UPLOAD FILE
# -------------------------
@app.post("/upload")
async def upload(file: UploadFile = File(...)):

    safe_name = os.path.basename(file.filename)
    path = os.path.join(config.UPLOAD_FOLDER, safe_name)

    with open(path, "wb") as f:
        f.write(await file.read())

    return {"status": "uploaded", "file": safe_name}


# -------------------------
# DOWNLOAD FILE
# -------------------------
@app.get("/download/{filename}")
def download(filename: str):

    safe_name = os.path.basename(filename)
    path = os.path.join(config.UPLOAD_FOLDER, safe_name)

    return FileResponse(path, filename=safe_name)


# -------------------------
# DELETE FILE
# -------------------------
@app.get("/delete/{filename}")
def delete_file(filename: str):

    safe_name = os.path.basename(filename)
    path = os.path.join(config.UPLOAD_FOLDER, safe_name)

    if os.path.exists(path):
        os.remove(path)
        return {"status": "deleted", "file": safe_name}

    return {"status": "file not found"}


# -------------------------
# RUN SERVER
# -------------------------
if __name__ == "__main__":

    uvicorn.run(
        "server:app",
        host=config.HOST,
        port=config.PORT,
        ssl_certfile="ssl_cert.pem",
        ssl_keyfile="ssl_key.pem",
    )