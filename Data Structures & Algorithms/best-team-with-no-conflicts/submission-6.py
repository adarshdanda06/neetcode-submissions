class Solution:
    def bestTeamScore(self, scores: List[int], ages: List[int]) -> int:

        # largest sum of scores
        # younger = [

        # group invalid only if a younger player has a higher score than older player
        # [(age, score)]

        # age   = [1, 2, 1, 2]
        # score = [10, 10, 9, 8]
        # maxScore = 29

        # [(1, 9), (1, 10), (2, 8), (2, 10)] 


        # init min score -> 0
        # pick or skip curr val
        # build up max score
        # also maintaining a minimum score 
        # that next ages need to be geq that min score

        ageScoreArr = []
        for i in range(len(scores)):
            ageScoreArr.append((ages[i], scores[i]))
        ageScoreArr.sort()
        dp = [0] * (len(ageScoreArr))

        for i in range(len(ageScoreArr) - 1, -1, -1):
            currScore = ageScoreArr[i][1]
            currAge = ageScoreArr[i][0]
            dp[i] = currScore

            for j in range(i + 1, len(ageScoreArr)):
                nextAge = ageScoreArr[j][0]
                nextScore = ageScoreArr[j][1]

                if currAge == nextAge or nextScore >= currScore:
                    dp[i] = max(currScore + dp[j], dp[i])

        return max(dp)

            