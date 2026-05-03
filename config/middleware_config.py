from middleware.auth import create_auth_middleware
from middleware.wrap import create_wrap_middleware, register_exception_handlers
from fastapi.middleware.cors import CORSMiddleware

# 无需报文包装的相关接口
EXCLUDE_WRAP_PATHS = ["/docs", "/redoc", "/openapi.json", "/swagger"]
# 无需鉴权的相关接口
EXCLUDE_AUTH_PATHS = ["/docs", "/redoc", "/openapi.json", "/swagger", "/health"]


def setup_middleware(app):
    """
    配置各种中间件, 包括跨域, 响应报文封装, 鉴权等
    :param app: 应用
    :return: None
    """
    # 配置跨域资源共享
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"]
    )

    # 注册全局异常处理
    register_exception_handlers(app)

    # 配置应用程序中间件, 按添加顺序倒序执行
    app.middleware("http")(create_wrap_middleware(exclude_paths=EXCLUDE_WRAP_PATHS))
    app.middleware("http")(create_auth_middleware(exclude_paths=EXCLUDE_AUTH_PATHS))
