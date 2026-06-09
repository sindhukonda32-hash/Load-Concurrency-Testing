# Load & Concurrency Testing Report

## Objective

Evaluate backend performance under concurrent load and determine system breakpoint.

## Test Environment

- Backend: FastAPI
- Database: PostgreSQL 17
- Tool: Locust
- Host: localhost:8000

## Load Scenarios

| Users |
|---------|
| 10 |
| 50 |
| 100 |
| 150 |
| 200 |
| 300 |
| 400 |
| 500 |
| 600 |
| 700 |
| 800 |

## Results

### Stable Load

System handled requests successfully up to 700 concurrent users.

### Breakpoint

Failures started appearing at 800 concurrent users.

### Failure Rate

Approximate failure rate:

2.17%

### Response Time

Median Response Time:

17-18 seconds

95th Percentile:

64-65 seconds

99th Percentile:

70 seconds

## Database Concurrency Analysis

### Active Connections

Current active connections:

8

Maximum connections:

100

Connection utilization:

8%

### Deadlocks

Deadlocks detected:

0

### Lock Waits

Waiting locks:

0

## Observations

- Database handled concurrent requests successfully.
- No deadlocks observed.
- No lock contention observed.
- PostgreSQL connection pool remained healthy.
- System remained stable up to 700 users.

## Conclusion

The backend supports concurrent workloads effectively. PostgreSQL showed no deadlocks or lock contention under load. The practical system breakpoint was identified at approximately 800 concurrent users.