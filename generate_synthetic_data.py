# AI-assisted synthetic data generator for the portfolio dashboard.
import csv, random, math
from datetime import date, timedelta
from collections import defaultdict
from pathlib import Path

rng=random.Random(20261116)
out=Path(__file__).resolve().with_name('marketing_data.csv')
# A row represents a campaign's performance on one day. All performance data are synthetic; platform names are illustrative.
campaigns=[
 ('Programmatic','Amazon Ad Server','Programmatic Brand Awareness',34000,0.007,0.012,6.2,0.18),
 ('Programmatic','StackAdapt','Display Retargeting',26000,0.011,0.024,7.8,0.20),
 ('Programmatic','Google Display & Video 360','Programmatic Audience Expansion',31000,0.006,0.009,5.7,0.22),
 ('Paid Search','Google Search Ads 360','High-Intent Search',7200,0.053,0.069,1.16,0.0),
 ('Paid Search','Bing Ads','B2B Keywords',4700,0.043,0.063,1.07,0.0),
 ('Paid Search','Google Search Ads 360','Brand Search',6400,0.078,0.075,0.54,0.0),
 ('Paid Social','LinkedIn Ads','LinkedIn B2B Leads',14500,0.014,0.038,2.08,0.35),
 ('Paid Social','Facebook','Facebook Lead Generation',20000,0.021,0.043,0.91,0.47),
 ('Paid Social','Facebook','Social Video Awareness',24000,0.017,0.021,0.69,0.60),
 ('Organic','Google Analytics 4','Organic Content Discovery',6400,0.041,0.047,0.0,0.0),
 ('Organic','Google Search Console','Organic Brand Search',4600,0.061,0.081,0.0,0.0),
]
headers=['Date','Channel','Data_Source','Campaign','Impressions','Clicks','Spend_USD','Video_Views','Conversions','Revenue_USD']
rows=[]
start=date(2023,1,1)
for di in range(365):
    dt=start+timedelta(days=di)
    month=dt.month
    # Meaningful patterns: Paid Search improves in Q4; Paid Social engagement improves in summer.
    season=1+0.12*math.sin((month-2)/12*2*math.pi)
    weekday_factor=0.93 if dt.weekday() in (5,6) else 1.04
    for ix,(channel,source,campaign,base_imp,ctr,conv_rate,cost_basis,video_rate) in enumerate(campaigns):
        variant=rng.uniform(0.76,1.25)
        channel_factor=1
        if channel=='Paid Search' and month>=10: channel_factor=1.22
        if channel=='Paid Social' and month in (6,7,8): channel_factor=1.25
        if channel=='Programmatic' and month in (7,8): channel_factor=1.2
        if channel=='Organic': channel_factor=1+0.025*(month-1)
        impressions=max(1,round(base_imp*season*weekday_factor*channel_factor*variant))
        ctr_daily=ctr*rng.uniform(0.84,1.16)
        clicks=max(1,round(impressions*ctr_daily))
        rate=conv_rate*rng.uniform(0.82,1.20)
        if channel=='Paid Search' and month>=10: rate*=1.15
        conversions=min(clicks,max(0,round(clicks*rate)))
        if channel=='Programmatic':
            spend=impressions/1000*cost_basis*rng.uniform(0.92,1.08)
        elif channel=='Organic':
            spend=0
        else:
            spend=clicks*cost_basis*rng.uniform(0.92,1.08)
        if video_rate:
            views=min(impressions,max(0,round(impressions*video_rate*rng.uniform(0.75,1.15))))
        else:
            views=0
        average_value=110 if channel=='Paid Search' else 85 if channel=='Paid Social' else 70 if channel=='Programmatic' else 78
        revenue=conversions*average_value*rng.uniform(0.90,1.10)
        rows.append([dt.isoformat(),channel,source,campaign,impressions,clicks,round(spend,2),views,conversions,round(revenue,2)])
with out.open('w',newline='',encoding='utf-8-sig') as f:
    w=csv.writer(f)
    w.writerow(headers)
    w.writerows(rows)
print('file',out,'size',out.stat().st_size,'rows',len(rows))
coltot={n:sum(r[i] for r in rows) for i,n in enumerate(headers) if n in ('Impressions','Clicks','Spend_USD','Video_Views','Conversions','Revenue_USD')}
print(coltot)
print('CTR:',coltot['Clicks']/coltot['Impressions'],'CPC:',coltot['Spend_USD']/coltot['Clicks'],'CPM:',1000*coltot['Spend_USD']/coltot['Impressions'],'CVR:',coltot['Conversions']/coltot['Clicks'])
print('rows first 2:',rows[:2]); print('channels:',sorted(set(r[1] for r in rows)),'sources:',sorted(set(r[2] for r in rows)))
assert len(rows)==365*len(campaigns)
assert all(0 <= r[8] <= r[5] <= r[4] for r in rows)
assert all(0 <= r[7] <= r[4] for r in rows)
assert all(r[6]>=0 for r in rows)
