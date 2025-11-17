import time
import pytest

@pytest.mark.parametrize("i", range(100))
def test_busy_wait(i: int):
    start_time = time.time()
    while time.time() - start_time < 10:
        pass