import pandas as pd
from ipl_app.models import Match, Delivery

def run():
    # Load matches
    matches_df = pd.read_csv('data/matches.csv')
    for _, row in matches_df.iterrows():
        Match.objects.create(
            id=row['id'],
            season=row['season'],
            city=row.get('city', None),
            date=row['date'],
            team1=row['team1'],
            team2=row['team2'],
            toss_winner=row['toss_winner'],
            toss_decision=row['toss_decision'],
            result=row['result'],
            winner=row.get('winner', None)
        )
    print("Matches loaded")

    # Load deliveries
    deliveries_df = pd.read_csv('data/deliveries.csv')
    for _, row in deliveries_df.iterrows():
        Delivery.objects.create(
            match_id=row['match_id'],
            inning=row['inning'],
            batting_team=row['batting_team'],
            bowling_team=row['bowling_team'],
            bowler=row['bowler'],
            total_runs=row['total_runs'],
            extra_runs=row['extra_runs'],
            player_dismissed=row.get('player_dismissed', None)
        )
    print("Deliveries loaded")
