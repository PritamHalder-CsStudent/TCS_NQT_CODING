
def solve(start_day,total_days):
    res=0
    day_map={"mon":1,"tue":2,"wed":3,"thus":4,"fri":5,"sat":6,"sun":7}
    first_sunday=7-day_map[start_day]+1
    
    if total_days<first_sunday:
        print(0)
    else:
        res+=1+(total_days-first_sunday)//7
        print(res)


start_day=input()
total_days=int(input())
solve(start_day,total_days)            
    