class Solution:
    def averageWaitingTime(self, customers: List[List[int]]) -> float:
        

        # get a running sum of the current time after finishing some task
        # when moving to the next one, check if new one arrival time is greater than running time
            # if so, set the running sum = arrival time + time taken
            # else, set running sum = running time + time taken

        # so running sum of time = max(arrival time, running sum time) + time taken
        # also get the waiting time every step = running sum time - arrival time


        # runSumTime = 0
        # runSumTime = 21
        # waitTime = 13
        # avg wait time = wait time / len(customers)

        runningSumTime = 0
        waitTime = 0
        for i in range(len(customers)):
            arrivalTime, timeTaken = customers[i][0], customers[i][1]
            runningSumTime = max(arrivalTime, runningSumTime) + timeTaken
            
            waitTime += runningSumTime - arrivalTime
        
        return waitTime / len(customers)