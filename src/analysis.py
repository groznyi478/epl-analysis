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


def points_by_team(rows):
    points = {}
    for r in rows:
        home, away, result = r["HomeTeam"], r["AwayTeam"], r["FTR"]
        points.setdefault(home, 0)
        points.setdefault(away, 0)
        if result == "H":
            points[home] += 3
        elif result == "A":
            points[away] += 3
        else:
            points[home] += 1
            points[away] += 1
    return points


def matches_by_team(rows):
    counts = {}
    for r in rows:
        for team in (r["HomeTeam"], r["AwayTeam"]):
            counts[team] = counts.get(team, 0) + 1
    return counts


def points_per_match(points, matches, min_matches=100):
    return {
        team: points[team] / matches[team]
        for team in points
        if matches[team] >= min_matches
    }


if __name__ == "__main__":
    all_rows = load_rows()
    rows = clean_rows(all_rows)
    print("Строк в файле:", len(all_rows))
    print("Матчей с полными данными:", len(rows))
    print("Среднее число голов хозяев:", round(average_home_goals(rows), 2))
    print("Среднее число голов за матч:", round(mean(total_goals_per_match(rows)), 2))