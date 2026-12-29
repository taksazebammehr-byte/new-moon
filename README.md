# New Moon

محاسبه وزن و قیمت ورق فولادی مستطیلی با پایتون، بدون نصب کتابخانه اضافی.

Run with Python 3.8+ using length, width and thickness in millimetres. Price is per kilogram in your chosen currency.

```sh
python plate.py 1320 300 25 --count 4 --price 100
```

Four plates weigh **310.860 kg** and cost **31,086.00** at the example rate. The estimate assumes 7,850 kg/m³ and excludes holes, cutting waste and thickness tolerances.

برای محاسبه وزن بدون قیمت، گزینه `--price 100` را حذف کنید.

Run the examples as tests with `python -m doctest -v plate.py`.
