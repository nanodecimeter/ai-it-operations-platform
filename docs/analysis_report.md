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
