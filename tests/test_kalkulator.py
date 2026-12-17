import pytest

from src.kalkulator import bagi, kali, kurang, tambah


def test_tambah() -> None:
    assert tambah(5, 3) == 8


def test_kurang() -> None:
    assert kurang(5, 3) == 2


def test_kali() -> None:
    assert kali(5, 3) == 15


def test_bagi() -> None:
    assert bagi(6, 3) == 2


def test_bagi_dengan_nol() -> None:
    with pytest.raises(ValueError):
        bagi(6, 0)
