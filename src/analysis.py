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


def goals_by_season(rows):
    groups = {}
    for r in rows:
        groups.setdefault(r["Season"], []).append(int(r["FTHG"]) + int(r["FTAG"]))
    return {season: mean(values) for season, values in sorted(groups.items())}


def home_away_goals_by_season(rows):
    groups = {}
    for r in rows:
        groups.setdefault(r["Season"], []).append((int(r["FTHG"]), int(r["FTAG"])))
    return {
        season: (mean([h for h, a in pairs]), mean([a for h, a in pairs]))
        for season, pairs in sorted(groups.items())
    }


def home_vs_away(rows):
    home_goals = mean([int(r["FTHG"]) for r in rows])
    away_goals = mean([int(r["FTAG"]) for r in rows])
    home_win_share = sum(1 for r in rows if r["FTR"] == "H") / len(rows) * 100
    return home_goals, away_goals, home_win_share


def build_answers(all_rows, rows):
    points = points_by_team(rows)
    matches = matches_by_team(rows)
    ppm = points_per_match(points, matches)
    top_team = max(points, key=points.get)
    top_ppm_team = max(ppm, key=ppm.get)
    home_goals, away_goals, home_win_share = home_vs_away(rows)

    lines = [
        f"Строк прочитано из файла: {len(all_rows)}",
        f"Матчей с полными данными: {len(rows)}",
        f"Среднее число голов хозяев за матч: {average_home_goals(rows):.2f}",
        f"Больше всего очков: {top_team} ({points[top_team]})",
        f"Лучшие очки за матч: {top_ppm_team} ({ppm[top_ppm_team]:.2f})",
        "Среднее число голов за матч по сезонам:",
    ]
    for season, value in goals_by_season(rows).items():
        lines.append(f"  {season}: {value:.2f}")
    lines += [
        f"Хозяева забивают в среднем {home_goals:.2f}, гости {away_goals:.2f} гола за матч",
        f"Доля побед хозяев: {home_win_share:.1f}%",
        f"Среднее число голов за матч: "
        f"{mean(total_goals_per_match(rows)):.2f}",
    ]
    return lines


def write_answers(lines):
    out_dir = ROOT / "results"
    out_dir.mkdir(exist_ok=True)
    (out_dir / "answers.txt").write_text("\n".join(lines), encoding="utf-8")


def main():
    all_rows = load_rows()
    rows = clean_rows(all_rows)
    lines = build_answers(all_rows, rows)
    print("\n".join(lines))
    write_answers(lines)

if __name__ == "__main__":
    main()