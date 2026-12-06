# IT Support Ticket Analysis Report

## 1. Overview

This report analyses 4,000 synthetic IT support tickets to identify recurring incidents, investigate resolution patterns and determine potential opportunities for self-healing automation.

The analysis uses Python, Pandas and PostgreSQL.

## 2. Incident Frequency Analysis

The dataset contains 12 different incident types.

| Incident type                     | Ticket count |
| --------------------------------- | -----------: |
| Account locked                    |          682 |
| Disk space threshold exceeded     |          600 |
| Application service stopped       |          527 |
| Network connectivity issue        |          402 |
| Password reset                    |          352 |
| High CPU utilisation              |          334 |
| Database connection failure       |          254 |
| Email delivery issue              |          239 |
| VPN access failure                |          196 |
| Multi-factor authentication issue |          165 |
| Software installation request     |          145 |
| API response latency              |          104 |

### Key findings

The three most frequent incident types are:

1. Account locked — 682 tickets
2. Disk space threshold exceeded — 600 tickets
3. Application service stopped — 527 tickets

These three incident types represent a significant proportion of the support workload and warrant further investigation.

However, high incident frequency alone does not mean an issue is suitable for automation. Resolution consistency, operational risk and the ability to verify recovery must also be considered.

## 3. Resolution Time Analysis

| Incident Type                     | Total Resolution Time (Minutes) | Total Resolution Time (Hours) |
| --------------------------------- | ------------------------------: | ----------------------------: |
| Network connectivity issue        |                          27,293 |                        454.88 |
| Disk space threshold exceeded     |                          24,508 |                        408.47 |
| Database connection failure       |                          18,911 |                        315.18 |
| High CPU utilisation              |                          18,374 |                        306.23 |
| Application service stopped       |                          17,985 |                        299.75 |
| Account locked                    |                          12,363 |                        206.05 |
| API response latency              |                           7,664 |                        127.73 |
| Software installation request     |                           6,861 |                        114.35 |
| Email delivery issue              |                           6,694 |                        111.57 |
| VPN access failure                |                           5,971 |                         99.52 |
| Multi-factor authentication issue |                           4,152 |                         69.20 |
| Password reset                    |                           3,884 |                         64.73 |

## Resolution Time Analysis

The resolution time analysis groups support tickets by incident type and calculates the number of resolved tickets, average resolution time, median resolution time, and total recorded resolution time.

The results show that network connectivity issues consumed the most total resolution time, at approximately 27,293 minutes (454.9 hours). Disk space threshold incidents followed with 24,508 minutes (408.5 hours).

These findings highlight incident types that consume significant IT support resources. However, high resolution time alone does not establish automation suitability. Further investigation into resolution consistency, operational safety, and recovery verification is required before selecting self-healing automation candidates.
