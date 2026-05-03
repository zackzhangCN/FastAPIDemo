from fastapi import APIRouter, Query

from config.error_code_config import ErrorCode
from middleware.wrap import BusinessException

router = APIRouter(tags=["业务1相关接口"], prefix="/demo")


@router.get("/test1",
            summary="接口1",
            description="第一个接口",
            response_description="code=200表示正常"
            )
async def test():
    print("业务1收到请求")
    return "ok"


@router.get(
    "/test2",
    summary="测试接口2",
    description="第二个接口，演示业务异常抛出场景",
    response_description="返回用户名或业务异常",
    responses={
        200: {
            "description": "成功响应",
            "content": {
                "application/json": {
                    "examples": {
                        "正常情况": {
                            "summary": "用户名不是张三",
                            "value": {"code": 200, "msg": "success", "data": "李四"}
                        },
                        "业务异常": {
                            "summary": "用户名是张三",
                            "value": {"code": 1001, "msg": "用户不存在", "data": None}
                        }
                    }
                }
            }
        }
    }
)
async def test2(
        username: str = Query(
            ...,
            description="用户名",
            examples=["李四", "张三"],
            min_length=1,
            max_length=50
        )
):
    print("业务2收到请求")
    if username == '张三':
        raise BusinessException(ErrorCode.USER_NOT_FOUND)
    return username
