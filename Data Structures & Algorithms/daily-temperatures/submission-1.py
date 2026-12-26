class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        output = [0] * len(temperatures)
        stack = []  # stores the day numbers (indices)

        for today in range(len(temperatures)):
            today_temp = temperatures[today]
    
            # While there is a past day waiting AND today is warmer
            while len(stack) > 0 and today_temp > temperatures[stack[-1]]:
                past_day = stack.pop()
                days_waited = today - past_day
                output[past_day] = days_waited
    
            stack.append(today)
    
        return output