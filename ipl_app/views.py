from django.shortcuts import render
from django.http import JsonResponse
from .models import Match, Delivery
from django.db.models import Count, Sum, Avg

# Landing page
def home(request):
    return render(request, 'ipl_app/index.html')

# 1. Matches per year
def matches_per_year(request):
    data = Match.objects.values('season').annotate(matches=Count('id')).order_by('season')
    return JsonResponse(list(data), safe=False)

# 2. Matches won by team
def matches_won(request):
    data = Match.objects.values('season', 'winner').annotate(wins=Count('winner')).order_by('season')
    return JsonResponse(list(data), safe=False)

# 3. Extra runs conceded per team for year
def extra_runs(request, year):
    matches = Match.objects.filter(season=year)
    data = Delivery.objects.filter(match__in=matches).values('bowling_team').annotate(extra_runs=Sum('extra_runs'))
    return JsonResponse(list(data), safe=False)

# 4. Top economical bowlers for year
def top_economical_bowlers(request, year):
    matches = Match.objects.filter(season=year)
    deliveries = Delivery.objects.filter(match__in=matches)
    bowlers = deliveries.values('bowler').annotate(
        runs=Sum('total_runs'),
        balls=Count('id')
    )
    result = []
    for b in bowlers:
        economy = b['runs'] / (b['balls']/6)
        result.append({'bowler': b['bowler'], 'economy': round(economy, 2)})
    result = sorted(result, key=lambda x: x['economy'])[:10]
    return JsonResponse(result, safe=False)

#kavya an
