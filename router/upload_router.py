from fastapi import APIRouter, UploadFile, File
from fastapi.responses import StreamingResponse
import aiofiles

from middleware.wrap import native_response

router = APIRouter(tags=["文件相关接口"], prefix="/file")


@router.post("/upload")
async def upload(file: UploadFile):
    # 异步逐块读取并写入到指定文件中
    async with aiofiles.open(f"./data/{file.filename}", "wb") as f:
        while chunk := await file.read(1024 * 1024):
            await f.write(chunk)
    return f"上传成功, 文件名: {file.filename}, 文件大小: {file.size}字节"


@router.post("/uploadBatch")
async def upload_batch(files: list[UploadFile] = File(...)):
    for file in files:
        # 异步逐块读取并写入到文件中
        async with aiofiles.open(f"./data/{file.filename}", "wb") as f:
            while chunk := await file.read(1024 * 1024):
                await f.write(chunk)
        print(f"上传成功, 文件名: {file.filename}, 文件大小: {file.size}字节")
    return f"上传{len(files)}个文件成功"

@native_response
@router.get("/download")
async def download(filename: str):
    print(f"要下载的文件名为: {filename}")
    # 假设最终要下载的文件路径为path
    path = "./data/123.pdf"
    return StreamingResponse(
        content=read_file_chunk(path),
        headers={"Content-Disposition": f"attachment;filename={filename}"}
    )


async def read_file_chunk(file_path: str, chunk_size: int = 1024 * 1024):
    """
    按块读取文件
    :param file_path: 文件路径
    :param chunk_size: 每次读取的大小, 默认值为1024*1024, 单位:字节
    :return: 文件块数据流
    """
    with open(file_path, "rb") as f:
        while chunk := f.read(1024 * 1024):
            yield chunk
