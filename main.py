import uvicorn
from fastapi import FastAPI
from router import demo_router, upload_router, health_router
from config.middleware_config import setup_middleware
from config.openapi_config import setup_openapi

# OpenAPI在线文档开关（按需开启）
ENABLE_OPENAPI = True

# 创建FastAPI应用
app = FastAPI(
    docs_url="/docs" if ENABLE_OPENAPI else None,
    redoc_url="/redoc" if ENABLE_OPENAPI else None,
    openapi_url="/openapi.json" if ENABLE_OPENAPI else None,
)

# 配置中间件
setup_middleware(app)

# 配置OpenAPI在线文档
if ENABLE_OPENAPI:
    setup_openapi(app)

# 添加路由
app.include_router(health_router.router)
app.include_router(demo1_router.router)
app.include_router(upload_router.router)

if __name__ == "__main__":
    if ENABLE_OPENAPI:
        print("OpenAPI在线文档已启用")
    else:
        print("OpenAPI在线文档已禁用")
    # 使用unicorn启动应用，支持热重载
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
