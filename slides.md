---
marp: true
theme: default
paginate: true
backgroundColor: #fff
style: |
  section {
    font-size: 28px;
  }
  h1 {
    font-size: 48px;
    margin-bottom: 30px;
  }
  h2 {
    font-size: 36px;
  }
  table {
    font-size: 24px;
    margin-left: auto;
    margin-right: auto;
  }
  .columns {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 40px;
    align-items: center;
  }
  .columns img {
    width: 100%;
    height: auto;
    max-height: 500px;
    object-fit: contain;
  }
  section > div[style*="grid"] img {
    width: 100%;
    height: auto;
    object-fit: contain;
  }
  section > div[style*="grid"] > div:first-child img {
    max-height: 600px;
  }
  section > div[style*="grid"] > div:last-child img {
    max-height: 600px;
  }
---

# Scaling Up

<div class="columns">
<div>

- **Stage 1:** Fixed capacity — 40k/day limit
  - Currently using ~24k/day
- **Stage 2:** Manual scale-out — Step up as needed
  - 40k → 80k → 120k with 24hr notice
- **Stage 3:** Auto-scaling — Elastic
  - Scales automatically to meet demand

</div>
<div>

![](images/throughput-evolution.png)

</div>
</div>

---

# Stage 1: Synchronous API

<div class="columns">
<div>

**The Problem:** Synchronous API holds connections
- Hard limit: 40,000 score results/day
- Currently at ~24k/day usage
- Can't handle traffic spikes
- Every request blocks a connection

</div>
<div>

![](diagrams/stage1-architecture.svg)

</div>
</div>

---

# Stage 2: Async Queue-Based Architecture

<div class="columns">
<div>

**The Solution:** Decouple API from processing
- API accepts unlimited requests
- Background workers process at scale
- Scale up capacity with 24-hour notice (40k → 80k → 120k...)
- No more blocked connections

</div>
<div>

![](diagrams/stage2-architecture.svg)

</div>
</div>

---

# Stage 2: Manual Scale-Out

<div class="columns">
<div>

![](diagrams/stage2-scaling-out.svg)

</div>
<div>

![](images/stage2-throughput.png)

</div>
</div>

---

# Stage 3: Auto-Scaling

<div class="columns">
<div>

**The Evolution:** From manual to automatic
- Stage 2 requires 24-hour advance notice
- Stage 3 automatically adds capacity
- Handles unexpected load spikes
- No planning needed

</div>
<div>

![](diagrams/stage3-architecture.svg)

</div>
</div>

---

# From Kubernetes to Lambda

<div class="columns">
<div>

Both auto-scale, but differ in approach:

- **Kubernetes:** Node-level scaling
  - Provisions entire nodes
  - Brief lag during scale-up
  - Brief latency spike during scale-up
- **Lambda:** Per-request scaling
  - Instant capacity addition
  - No provisioning delay
  - Instant response, flat latency

*Latency matters less than throughput, but Lambda gives us both*

</div>
<div>

![](images/autoscaling-comparison.png)

</div>
</div>

---

# SLA Targets

| Stage | Daily Throughput | Scaling | Response Time |
|-------|-----------------|---------|---------------|
| **1. Fixed** | 40k results/day | Manual | Possible delays |
| **2. Async** | Unlimited* | Manual (24hr notice) | Possible delays |
| **3a. Kubernetes** | Unlimited | Auto | Shorter delays |
| **3b. Lambda** | Unlimited | Auto | No delays |

<div style="text-align: right; font-size: 16px; margin-top: 20px;">
*With advance notice
</div>
