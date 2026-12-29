# New Moon · Steel plate calculator

[![Tests](https://github.com/taksazebammehr-byte/new-moon/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/taksazebammehr-byte/new-moon/actions/workflows/tests.yml)
![Python](https://img.shields.io/badge/Python-3.8%2B-326891)
![Dependencies](https://img.shields.io/badge/dependencies-standard_library-206657)

Estimate the mass and material cost of a batch of identical rectangular steel plates. Run it from a terminal or import one Python function.

[راهنمای فارسی](#fa) · [Python API](#python-api) · [Tests](#tests)

## Quick start

Download [plate.py](plate.py) and run this command from the same directory. On Windows, you can use `py` in place of `python`.

```sh
python plate.py 1320 300 25 --count 4 --price 100
```

```text
310.860 kg
Cost: 31,086.00
```

| Input | Example | Meaning |
| --- | ---: | --- |
| Length × width × thickness | 1320 × 300 × 25 | Positive dimensions in millimetres |
| `--count` | 4 | Whole plates, defaults to 1 |
| `--price` | 100 | Price per kg in any currency. Omit for mass only |

## How the estimate works

The calculator uses a steel density of **7,850 kg/m³**. Dividing by 10⁹ converts cubic millimetres to cubic metres.

```text
mass (kg) = length × width × thickness × count × 7850 / 10⁹
cost      = mass × price per kg
```

One plate in the example weighs **77.715 kg**. Four weigh **310.860 kg**. These are nominal masses before holes or cutouts. Allow separately for cutting waste, stock sizes and thickness tolerances when planning a purchase.

## Python API

```python
from plate import estimate

kg, cost = estimate(1320, 300, 25, count=4, price_per_kg=100)
```

The function returns unrounded numeric values. An omitted price yields zero cost. Invalid dimensions, counts or prices raise `ValueError`.

## Tests

From the repository root, run the unit tests and the examples embedded in the module.

```sh
python -m unittest -v
python -m doctest -v plate.py
```

<a id="fa"></a>

## راهنمای فارسی

برای محاسبه وزن ورق فولادی، طول، عرض و ضخامت را به‌ترتیب بر حسب میلی‌متر وارد کنید. دستور زیر وزن چهار ورق ۱۳۲۰ × ۳۰۰ با ضخامت ۲۵ میلی‌متر را در ویندوز محاسبه می‌کند.

```powershell
py plate.py 1320 300 25 --count 4
```

وزن هر ورق **۷۷٫۷۱۵ کیلوگرم** و وزن کل **۳۱۰٫۸۶ کیلوگرم** است. برای محاسبه هزینه، گزینه `--price` و قیمت هر کیلو را به انتهای دستور اضافه کنید. اگر قیمت را به تومان وارد کنید، مبلغ کل هم به تومان محاسبه می‌شود.

این برآورد بر اساس ابعاد اسمی ورق است. برای خرید، ابعاد ورق مادر، پرت برش و تلرانس ضخامت را جداگانه در نظر بگیرید.
