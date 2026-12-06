from testlog.parser import read_log

SAMPLE = """SN,Station,TestTime,Voltage,Current,Temp
LowLimit,,,3.20,0.50,20
HighLimit,,,3.40,1.20,45
SN0001,ST01,2026-11-24 09:00:00,3.31,0.82,30.5
SN0002,ST01,2026-11-24 09:01:10,3.45,0.79,31.0
"""


def write_csv(tmp_path, text):
    """在暫存資料夾寫一個 CSV，回傳它的路徑。"""
    path = tmp_path / "log.csv"
    path.write_text(text, encoding="utf-8")
    return path


def test_read_log_builds_limits(tmp_path):
    path = write_csv(tmp_path, SAMPLE)
    limits, rows = read_log(path)
    assert limits == {
        "Voltage": (3.2, 3.4),
        "Current": (0.5, 1.2),
        "Temp": (20.0, 45.0),
    }
    
    
    
def test_read_log_rows_exclude_spec_rows(tmp_path):
    path = write_csv(tmp_path, SAMPLE)
    limit, rows = read_log(path)
    #TODO1 
    count = len(rows)
    assert count == 2
    #TODO2
    assert rows[0]["SN"] == "SN0001"
    
    
def test_read_log_missing_high_limit(tmp_path):
    text = """SN,Voltage,Temp
LowLimit,3.20,20
HighLimit,3.40,
SN0001,3.31,30.5
"""
    path = write_csv(tmp_path, text)
    limits, rows = read_log(path)
    # TODO 3：Temp 只有下限沒有上限，limits["Temp"] 應該是什麼？
    assert limits["Temp"] == (20 , None)
    
    
    
    
def test_read_log_without_low_limit_row(tmp_path):
    text = """SN,Voltage
HighLimit,3.40
SN0001,3.31
"""
    path = write_csv(tmp_path, text)
    limits, rows = read_log(path)
    assert limits["Voltage"] == (None , 3.40)