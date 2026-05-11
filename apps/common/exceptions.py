from rest_framework.views import exception_handler


def custom_exception_handler(exc, context):
    response = exception_handler(exc, context)
    if response is not None:
        response.data = {
            "status_code": response.status_code,
            "error": response.data,
            "path": context.get("request").path if context.get("request") else None,
        }
    return response
