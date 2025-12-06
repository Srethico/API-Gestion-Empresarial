# app/common/helpers.py

from datetime import datetime

def to_datetime_str(dt: datetime):
    return dt.strftime("%Y-%m-%d %H:%M:%S")
