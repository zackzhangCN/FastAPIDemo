from fastapi import Request
from typing import Iterable


def create_auth_middleware(exclude_paths: Iterable[str]):
    """
    创建认证鉴权中间件
    :param exclude_paths: 无需鉴权的接口列表
    :return: auth_middleware 函数
    """
    exclude = set(exclude_paths)

    async def auth_middleware(request: Request, call_next):
        """
        对请求进行认证鉴权
        :param request: http请求，取请求头Authorization进行鉴权
        :param call_next: 鉴权通过后继续执行下一步接口逻辑
        :return:
        """
        if any(request.url.path.startswith(p) for p in exclude):
            return await call_next(request)

        token = request.headers.get("Authorization")
        print(f"收到请求，请求头中的Authorization为: {token}")
        # todo 具体的鉴权逻辑

        # 鉴权完成，放行接口
        response = await call_next(request)
        return response

    return auth_middleware
