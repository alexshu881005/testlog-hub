import csv




def is_out_of_spec(value, low, high):
    """Value 超出[low, high] 回傳True。"""
    #TODO1
    try:
        v = float(value)
    except (ValueError, TypeError):
        return False
    #TODO2
    if low is not None and v < low:
       return True
    #TODO3
    if high is not None and v > high:
       return True
    #TODO4
    return False

def to_float(text):
    """把字串轉成 float; 空字串或轉不了就回傳 None。"""
    #TODO C-1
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
            #TODO B
            if row["SN"] == "LowLimit":
                low_row= row
            elif row["SN"] == "HighLimit":
                high_row = row
            else:
                rows.append(row)
            #TODO C:
        limit = {}
        
    if low_row is None:
        low_row = {}
    if high_row is None:
        high_row = {}
    for col in columns:
        low = to_float(low_row.get(col))
        high = to_float(high_row.get(col))
        #TODO C-2a: 如果low 和 high 都是 None，跳過這個欄位(用continue)
        if low is None and high is None:
            continue
        #TODO C-2b: 把 (low,high)存進 limits[col]
        limit[col] = (low,high)
    return limit, rows
    
    

