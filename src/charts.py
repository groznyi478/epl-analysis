import matplotlib.pyplot as plt

from load_data import ROOT, load_rows
from analysis import (
    clean_rows,
    total_goals_per_match,
    points_by_team,
    matches_by_team,
    points_per_match,
    goals_by_season,
    home_away_goals_by_season,
)

CHARTS_DIR = ROOT / "charts"


def save(fig, name):
    CHARTS_DIR.mkdir(exist_ok=True)
    fig.savefig(CHARTS_DIR / name, dpi=160, bbox_inches="tight")
    plt.close(fig)


def line_by_season(rows):
    data = goals_by_season(rows)
    fig, ax = plt.subplots()
    ax.plot(list(data.keys()), list(data.values()), marker="o")
    ax.set_title("Среднее число голов за матч по сезонам")
    ax.set_xlabel("Сезон")
    ax.set_ylabel("Голов за матч")
    ax.tick_params(axis="x", rotation=90)
    save(fig, "goals_by_season.png")


def bar_top_teams(rows):
    ppm = points_per_match(points_by_team(rows), matches_by_team(rows))
    top = sorted(ppm.items(), key=lambda item: item[1], reverse=True)[:10]
    teams = [t for t, _ in top]
    values = [v for _, v in top]
    fig, ax = plt.subplots()
    ax.bar(teams, values)
    ax.set_ylim(bottom=0)
    ax.set_title("Топ-10 команд по очкам за матч")
    ax.set_xlabel("Команда")
    ax.set_ylabel("Очков за матч")
    ax.tick_params(axis="x", rotation=45)
    save(fig, "top_teams.png")

def hist_total_goals(rows):
    goals = total_goals_per_match(rows)
    fig, ax = plt.subplots()
    ax.hist(goals, bins=range(0, max(goals) + 2), align="left", edgecolor="black")
    ax.set_title("Распределение числа голов за матч")
    ax.set_xlabel("Голов за матч")
    ax.set_ylabel("Число матчей")
    save(fig, "goals_hist.png")


def scatter_home_away(rows):
    data = home_away_goals_by_season(rows)
    home = [v[0] for v in data.values()]
    away = [v[1] for v in data.values()]
    fig, ax = plt.subplots()
    ax.scatter(home, away)
    ax.set_title("Голы хозяев и гостей (каждая точка это сезон)")
    ax.set_xlabel("Голов хозяев за матч")
    ax.set_ylabel("Голов гостей за матч")
    save(fig, "home_vs_away.png")


if __name__ == "__main__":
    rows = clean_rows(load_rows())
    line_by_season(rows)
    bar_top_teams(rows)
    hist_total_goals(rows)
    scatter_home_away(rows)
    print("Графики сохранены в charts/")