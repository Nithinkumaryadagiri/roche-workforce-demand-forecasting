def forecast(headcount,attrition_pct,hires,months=6):
    people=headcount; series=[]
    for m in range(1,months+1):
        people=round(people*(1-attrition_pct/100/12)+hires/months)
        series.append({"month":m,"headcount":people})
    return series
def gap(forecast_series,required):
    return [{"month":r["month"],"gap":required-r["headcount"]} for r in forecast_series]
def attrition_rate(leavers,avg_headcount):
    return round(100*leavers/avg_headcount,2) if avg_headcount else 0
if __name__=="__main__":
    f=forecast(500,12,60); print(f,gap(f,540),attrition_rate(60,500))
