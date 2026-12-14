import csv


def is_out_of_spec(value, low, high):
    """Value 超出[low, high] 回傳True。"""
    try:
        v = float(value)
    except (ValueError, TypeError):
        return False
    if low is not None and v < low:
        return True
    if high is not None and v > high:
        return True
    return False

def to_float(text):
    """把字串轉成 float; 空字串或轉不了就回傳 None。"""
    try:
        return float(text)
    except (ValueError,TypeError):
        return None
        


def read_log(path):
    """讀取測試log,回傳(limits, rows)"""
    low_row = None
    high_row = None
    rows = []
    with open(path, encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        columns = reader.fieldnames
        for row in reader:
            if row["SN"] == "LowLimit":
                low_row = row
            elif row["SN"] == "HighLimit":
                high_row = row
            else:
                rows.append(row)
    limits = {}      
    if low_row is None:
        low_row = {}
    if high_row is None:
        high_row = {}
    for col in columns:
        low = to_float(low_row.get(col))
        high = to_float(high_row.get(col))
        if low is None and high is None:
            continue
        limits[col] = (low,high)
    return limits, rows
    
    

