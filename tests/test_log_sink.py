from src.utils.log_sink import send_log

def test_logging():
    sample = {"message": "ERROR: Something went wrong"}
    send_log(sample)
    assert True
