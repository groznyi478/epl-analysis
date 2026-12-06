from load_data import ROOT, load_rows


def clean_rows(rows):
    return [
        r for r in rows
        if r["FTHG"].isdigit() and r["FTAG"].isdigit() and r["FTR"] in ("H", "D", "A")
    ]


def mean(values):
    return sum(values) / len(values)


def average_home_goals(rows):
    return mean([int(r["FTHG"]) for r in rows])


def total_goals_per_match(rows):
    return [int(r["FTHG"]) + int(r["FTAG"]) for r in rows]


if __name__ == "__main__":
    all_rows = load_rows()
    rows = clean_rows(all_rows)
    print("Строк в файле:", len(all_rows))
    print("Матчей с полными данными:", len(rows))
    print("Среднее число голов хозяев:", round(average_home_goals(rows), 2))
    print("Среднее число голов за матч:", round(mean(total_goals_per_match(rows)), 2))