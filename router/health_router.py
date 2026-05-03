from fastapi import APIRouter

from middleware.wrap import native_response

router = APIRouter(tags=["系统接口"])


@router.get("/health",
            summary="健康检查",
            description="检查服务是否正常运行",
            response_description="返回ok表示服务正常"
            )
@native_response
async def health_check():
    return {"ok"}
