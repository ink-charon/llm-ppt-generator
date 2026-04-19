def validate_query(query):
    if not query or not query.strip():
        return False, "查询内容不能为空"

    if len(query) > 500:
        return False, "查询内容过长（最多500字符）"

    return True, ""

def validate_settings(settings):
    if not isinstance(settings, dict):
        return False, "设置格式错误"

    return True, ""
