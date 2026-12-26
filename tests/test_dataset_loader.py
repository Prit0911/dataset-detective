from io import BytesIO, StringIO

import pytest
from core.dataset_loader import DatasetLoadError, load_csv


def test_loads_valid_csv():
    df = load_csv(StringIO("a,b\n1,2\n"))
    assert df.shape == (1, 2)


@pytest.mark.parametrize("text", ["", "a,b\n", "a,b\n1,2,3\n", "a,b\n1,2\n3,4,5\n"])
def test_rejects_bad_csv(text):
    with pytest.raises(DatasetLoadError):
        load_csv(StringIO(text))


def test_rejects_non_utf8_file():
    with pytest.raises(DatasetLoadError):
        load_csv(BytesIO(b"name\n\xff\n"))