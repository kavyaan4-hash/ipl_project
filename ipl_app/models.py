from django.db import models

class Match(models.Model):
    id = models.IntegerField(primary_key=True)
    season = models.IntegerField()
    city = models.CharField(max_length=50, null=True)
    date = models.DateField()
    team1 = models.CharField(max_length=50)
    team2 = models.CharField(max_length=50)
    toss_winner = models.CharField(max_length=50)
    toss_decision = models.CharField(max_length=10)
    result = models.CharField(max_length=20)
    winner = models.CharField(max_length=50, null=True)

class Delivery(models.Model):
    match = models.ForeignKey(Match, on_delete=models.CASCADE)
    inning = models.IntegerField()
    batting_team = models.CharField(max_length=50)
    bowling_team = models.CharField(max_length=50)
    bowler = models.CharField(max_length=50)
    total_runs = models.IntegerField()
    extra_runs = models.IntegerField()
    player_dismissed = models.CharField(max_length=50, null=True)
