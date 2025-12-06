# app/common/responses.py

def success(message: str, data=None):
    return {
        "status": "success",
        "message": message,
        "data": data
    }

def error(message: str, details=None):
    return {
        "status": "error",
        "message": message,
        "details": details
    }
