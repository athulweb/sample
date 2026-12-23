from fastapi import FastAPI
import uvicorn
from pycloudflared import try_cloudflare

import files

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Welcome server"}

@app.get("/system/list-files")
def read_files(data : dict):
    directory = data.get("directory", ".")
    files_list = files.list_files(directory)
    return {"files": files_list}

@app.get("/system/read-file/{file_path:path}")
def read_file(file_path: str):
    content = files.read_file(file_path)
    return {"content": content}

@app.post("/system/write-file")
def write_file(data: dict):
    file_path = data.get("file_path")
    content = data.get("content")

    files.write_file(file_path, content)
    return {"message": f"Content written to {file_path}."}

@app.delete("/system/delete-file/{file_path:path}")
def delete_file(file_path: str):
    files.delete_file(file_path)
    return {"message": f"The file {file_path} has been deleted."}

@app.post("/system/create-directory")
def create_directory(data: dict):
    directory = data.get("directory")
    files.create_directory(directory)
    return {"message": f"Directory created: {directory}"}

@app.delete("/system/delete-directory/{directory:path}")
def delete_directory(directory: str):
    files.delete_directory(directory)
    return {"message": f"The directory {directory} has been deleted."}

@app.put("/system/rename-file")
def rename_file(data: dict):
    old_file_path = data.get("old_file_path")
    new_file_path = data.get("new_file_path")

    files.rename_file(old_file_path, new_file_path)
    return {"message": f"The file has been renamed from {old_file_path} to {new_file_path}."}, 200

@app.put("/system/rename-directory")
def rename_directory(data: dict):
    old_directory_path = data.get("old_directory_path")
    new_directory_path = data.get("new_directory_path")

    files.rename_directory(old_directory_path, new_directory_path)
    return {"message": f"The directory has been renamed from {old_directory_path} to {new_directory_path}."}, 200

@app.get("/system/get-file-size/{file_path:path}")
def get_file_size(file_path: str):
    size = files.get_file_size(file_path)
    return {"size": size}, 200

@app.get("/system/get-directory-size/{directory:path}")
def get_directory_size(directory: str):
    size = files.get_directory_size(directory)
    return {"size": size}, 200

@app.post("/system/move-file")
def move_file(data: dict):
    source = data.get("source_path")
    destination = data.get("destination_path")

    files.move_file(source, destination)
    return {"message": f"The file has been moved from {source} to {destination}."}, 200

@app.post("/system/move-directory")
def move_directory(data: dict):
    source = data.get("source_path")
    destination = data.get("destination_path")

    files.move_directory(source, destination)
    return {"message": f"The directory has been moved from {source} to {destination}."}, 200

@app.post("/system/compress-directory")
def compress_directory(data: dict):
    file_path = data.get("directory")
    output_path= data.get("output_file")

    files.compress_directory(file_path, output_path)
    return {"message": f"The directory {file_path} has been compressed to {output_path}."}, 200

@app.post("/system/decompress-file")
def decompress_file(data: dict):
    file_path = data.get("compressed_file")
    output_path = data.get("output_directory")

    files.decompress_file(file_path, output_path)
    return {"message": f"The file {file_path} has been decompressed to {output_path}."}, 200


if __name__ == "__main__":
    
    url = try_cloudflare(port=8000)

    print("Public URL:", url)
    uvicorn.run(app, host="127.0.0.1", port=8000)
