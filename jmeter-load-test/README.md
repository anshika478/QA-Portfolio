# JMeter Load Test – ReqRes API

Load test of the ReqRes demo API (https://reqres.in) with Apache JMeter.

## Test design
| Setting | Value |
|---|---|
| Virtual users | 20 |
| Ramp-up | 10 seconds |
| Loops per user | 5 |
| Think time | 1 second between requests |
| Total requests | 300 (3 requests × 20 users × 5 loops) |

**Requests:** GET users list, GET single user, POST login

**Assertions:** every response must return status 200 and arrive within 2000 ms.

**Listeners:** Summary Report, Aggregate Report, and View Results Tree (disabled by default because it slows JMeter down under load).

## How to run
Needs Apache JMeter 5.6+ and Java 8+.

Run in command-line mode and create the HTML dashboard:
```bash
jmeter -n -t ReqRes_Load_Test.jmx -l results.jtl -e -o report
```
Then open `report/index.html`.

Change the load without editing the file:
```bash
jmeter -n -t ReqRes_Load_Test.jmx -JUSERS=50 -JRAMP_UP=20 -JLOOPS=10 -l results.jtl -e -o report
```

## Results
*Add screenshots of the dashboard here after you run it (Statistics table, Response Times Over Time graph), and a short summary such as:*

> 300 requests, 0% errors, average response time X ms, 90th percentile Y ms, throughput Z requests/sec.

Please keep the load small. ReqRes is a free public service, so don't run large load tests against it.
