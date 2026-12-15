# JMeter Load Test – BlazeDemo Flight Booking

Load test of the flight booking flow on BlazeDemo (https://blazedemo.com), a demo site built by BlazeMeter for load testing practice.

## User journey (one loop)
1. Open the home page
2. Search flights from Paris to Buenos Aires
3. Choose a flight
4. Enter passenger and card details and purchase the ticket

## Test design
| Setting | Value |
|---|---|
| Virtual users | 20 |
| Ramp-up | 10 seconds |
| Loops per user | 5 |
| Think time | 1 second between requests |
| Total requests | 400 (4 requests × 20 users × 5 loops) |

**Assertions:**
- Every response returns status 200 within 3000 ms
- The home, search results and confirmation pages show the expected text, so a fast but wrong page still fails

**Other elements:** HTTP Cookie Manager (each loop starts as a new visitor), Summary Report, Aggregate Report, and View Results Tree (disabled by default because it slows JMeter down under load).

## How to run
Needs Apache JMeter 5.6+ and Java 8+.

```bash
jmeter -n -t BlazeDemo_Load_Test.jmx -l results.jtl -e -o report
```
Then open `report/index.html`.

Change the load without editing the file:
```bash
jmeter -n -t BlazeDemo_Load_Test.jmx -JUSERS=50 -JRAMP_UP=20 -JLOOPS=10 -l results.jtl -e -o report
```

## Finding from an earlier run: API rate limiting
I first ran a similar load test against the ReqRes demo API. With 20 users, **77% of 300 requests failed with HTTP 429 (Too Many Requests)** once its free-tier rate limit kicked in after about 70 requests. This is expected for a free public API, so I moved the load test to BlazeDemo. In a real project I would report the limit to the team and agree on a test environment or a higher quota before load testing.

## Results (15 Dec 2026)
**400 requests, 0 errors (0.00%), throughput 9.2 requests/sec, test duration 44 seconds.**

| Request | Samples | Avg (ms) | 90th pct (ms) | Max (ms) |
|---|---|---|---|---|
| 01 Open Home Page | 100 | 726 | 1118 | 1727 |
| 02 Find Flights | 100 | 654 | 937 | 2370 |
| 03 Choose Flight | 100 | 661 | 1144 | 1562 |
| 04 Purchase Ticket | 100 | 650 | 979 | 1450 |
| **All** | **400** | **673** | **1018** | **2370** |

All requests stayed under the 3000 ms limit. The slowest single response was 2370 ms (Find Flights).
