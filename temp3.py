from collections import defaultdict
def solution(matches):
    matches = ["Liverpool 3:2 PSG", 
               "RedStar 0:0 Napoli",
                "PSG 6:1 RedStar",
                "Napoli 1:0 Liverpool"]

    teams = defaultdict(int)
    
    for match in matches: 
        team1andscore1, team2andscore2  = match.split(':')
        team1, score1 = team1andscore1.split(" ")
        team2, score2 = team2andscore2.split(" ")
        
        print( team1, score1, team2, score2)
        