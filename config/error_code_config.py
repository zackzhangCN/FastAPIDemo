from enum import Enum

class ErrorCode(Enum):
    USER_NOT_FOUND = (1001, "用户不存在")
    INVALID_TOKEN = (1002, "无效的令牌")
    PERMISSION_DENIED = (1003, "没有访问权限")
    PARAMS_MISSING = (1004, "缺少必要参数")
    SYSTEM_ERROR = (9999, "系统内部错误")

    def __init__(self, code: int, msg: str):
        self.code = code
        self.msg = msg