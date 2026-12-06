# Анализ результатов английской Премьер-лиги

**Автор:** Грозный Владислав, ММ-7

## Данные
CSV-файл с результатами матчей английской Премьер-лиги, сезоны 1993-94 – 2021-22
(11 113 матчей). Источник: Kaggle, набор English Premier League Results
(irkaal/english-premier-league-results), файл results.csv, сохранён как
data/source.csv. Кодировка файла: latin-1.

## Вопрос исследования
Какие команды и сезоны набирают больше очков в английской Премьер-лиге
и чем отличаются матчи дома и в гостях?

## Структура проекта
- data/source.csv: исходные данные
- src/load_data.py: чтение CSV
- src/analysis.py: подсчёты, запись results/answers.txt
- src/numpy_part.py: блок NumPy
- src/charts.py: графики Matplotlib
- results/answers.txt: результаты расчётов
- charts/: графики
- dashboard/: ссылка на дашборд и скриншот
- report.md: выводы

## Как запустить
1. Установить библиотеки: `pip install numpy matplotlib`
2. Запустить расчёты: `python src/analysis.py` (результаты печатаются и пишутся в results/answers.txt)
3. Запустить блок NumPy: `python src/numpy_part.py`
4. Построить графики: `python src/charts.py` (файлы сохраняются в charts/)

## Дашборд
Дашборд в Yandex DataLens: ссылка в файле dashboard/LINK.txt,
скриншот в dashboard/dashboard.png.