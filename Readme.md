CLI для формирования отчёта по метрикам YouTube-видео из CSV-файлов.

Кликбейтные видео определяются по условиям:
CTR > 15 и retention_rate < 40.

Архитектура позволяет добавлять новые типы отчётов через параметр --report.



## Пример запуска

```bash
python tz.py --files data1.csv data2.csv --report clickbait
