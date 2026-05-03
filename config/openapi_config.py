from fastapi import FastAPI


def setup_openapi(app: FastAPI):
    """
    自定义 OpenAPI 配置，添加全局调试 Header
    :param app: FastAPI 应用实例
    """

    def custom_openapi():
        if app.openapi_schema:
            return app.openapi_schema

        from fastapi.openapi.utils import get_openapi
        openapi_schema = get_openapi(
            title="FastAPIDemo API",
            version="1.0.0",
            routes=app.routes,
        )

        openapi_schema["components"]["securitySchemes"] = {
            "Token认证": {
                "type": "apiKey",
                "in": "header",
                "name": "Authorization",
                "description": "请在下方输入你的Authorization，将自动添加到所有请求的Header中"
            }
        }

        for path in openapi_schema["paths"].values():
            for operation in path.values():
                operation["security"] = [{"Token认证": []}]

        app.openapi_schema = openapi_schema
        return app.openapi_schema

    app.openapi = custom_openapi
