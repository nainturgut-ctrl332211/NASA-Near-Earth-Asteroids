# Near-Earth Asteroid Monitoring & Risk Indicator Analysis

**Project plan**
Type: Data Analysis and Visualization Project (with one small machine learning step at the end)

---

## 1. The Big Idea

Thousands of asteroids travel near Earth. Scientists cannot watch all of them with the same effort. They have limited time, telescopes and people.

So one question comes up: **Which asteroids should get more attention?**

In this project, we use data analysis and charts to answer this question. For each asteroid, we look at four things:

1. **Size** – How big is it?
2. **Closeness** – How near does its orbit come to Earth's orbit?
3. **Hazard label** – Is it marked as "potentially hazardous"?
4. **How well we know it** – How many times was it observed? Is its orbit measured well?

> **Important:** This project does **not** predict that an asteroid will hit Earth. It does **not** replace NASA's professional risk work. It is an exploring and learning project that builds a simple and open "monitoring-priority" list.

---

## 2. Main Problem (Problem 1)

**Title:** Identifying Asteroids That Deserve Greater Monitoring Attention

**The problem in simple words:**
Scientists track thousands of near-Earth asteroids. But not every asteroid needs the same level of attention. Some are small, far away and well measured. Others may be big, come close to Earth's path and have very few observations. We want to find which asteroids have the most "concerning signs" together.

**Supporting part (Problem 4): How much do we know?**
Some asteroids have been observed many times. Others have only a few observations. This part checks where our information is weak. It feeds into Problem 1 as the "how well we know it" sign.

---

## 3. Main Goal

> Build a simple, clear **monitoring-priority framework** that shows which near-Earth asteroids deserve greater attention, using their size, orbit closeness, hazard label and observation quality.

**Central research question:**
Which near-Earth asteroids have characteristics that deserve greater monitoring attention, based on their estimated size, orbital closeness, hazard label and observation uncertainty?

**Why this is useful:** It connects two things: (1) what the asteroid is like, and (2) how much we know about it.

---

## 4. Our Analytical Approach

We move in four simple steps:

| Step | What we do | Simple meaning |
|---|---|---|
| Describe | Study one column at a time | "What does the population look like?" |
| Compare | Compare groups (PHA vs non-PHA, big vs small) | "What is different?" |
| Combine | Merge the two files | "How do asteroid details connect to their close approaches?" |
| Rank | Build the priority framework | "Which ones need attention first?" |

The main work is **data analysis and visualization**. Machine learning is only a small step at the end.

---

## 5. Questions We Will Ask

### Five main questions

| No. | Question | Main columns |
|---|---|---|
| 1 | What does the asteroid population look like? | `diameter_km`, `size_category`, `neo_class` |
| 2 | How many asteroids are potentially hazardous (PHA)? | `is_pha`, `diameter_km`, `moid_au` |
| 3 | Which asteroids have the smallest orbit distance from Earth's orbit? | `moid_au`, `moid_lunar` |
| 4 | How does size relate to approach distance and speed? | `diameter_km`, `distance_au`, `velocity_km_s` |
| 5 | Which asteroids have limited observation information? | `n_observations`, `data_arc_days`, `orbit_condition_code` |

### Extra questions (using both files together)

- Do larger asteroids have different close-approach patterns?
- Which asteroids appear again and again in close-approach records?
- Do PHAs have different encounter patterns than other asteroids?

### Questions that help the main problem

- Are there **large** asteroids with **close** orbits?
- Are PHAs better observed than non-PHAs?
- Is more observation linked to better orbit quality?
- Which asteroids have **several** concerning signs at the same time?

---

## 6. The Data (two files)

| File | Rows | What it is |
|---|---|---|
| `near_earth_asteroids_2025.csv` | 35,000+ | The asteroid's **identity card**: size, orbit, hazard label, observations |
| `asteroid_close_approaches_2015_2035.csv` | 50,000+ | The **event history**: date, distance and speed of each close approach |

**How they connect:** One asteroid can have many close approaches. We join the files using `designation` (and `full_name`). One row in File 1 can match many rows in File 2.

*The full column-by-column Data Card is in the PDF file.*

---

## 7. The Priority Framework (our idea)

We give each asteroid simple **flags** (1 = yes, 0 = no):

| Flag | Starting rule (we will adjust after looking at the data) |
|---|---|
| Large | `diameter_km` is 0.14 or more (140 meters or bigger) |
| Close | `moid_au` is 0.05 or less (about 19.5 Moon distances) |
| PHA | `is_pha` is True |
| Poorly known | Few observations, short observation time, or a bad orbit code |

**Score = Large + Close + PHA + Poorly known** (from 0 to 4)

| Score | Priority level |
|---|---|
| 0 | Low |
| 1 | Watch |
| 2 | Medium |
| 3 | High |
| 4 | Very High |

### Worked example (made-up numbers)

| | Asteroid X | Asteroid Y | Asteroid Z |
|---|---|---|---|
| Diameter | 0.30 km | 0.02 km | 0.50 km |
| MOID | 0.02 AU | 0.30 AU | 0.20 AU |
| PHA? | Yes | No | No |
| Observations | 25 | 600 | 12 |
| Large (0.14 or more)? | 1 | 0 | 1 |
| Close (0.05 or less)? | 1 | 0 | 0 |
| PHA? | 1 | 0 | 0 |
| Poorly known (under 50)? | 1 | 0 | 1 |
| **Score** | **4 – Very High** | **0 – Low** | **2 – Medium** |

**Step by step for Asteroid Z:** Large = 1, Close = 0, PHA = 0, Poorly known = 1. Then 1 + 0 + 0 + 1 = **2**. So Z is "Medium". It is big and poorly known, but its orbit is not close.

**Careful point:** The PHA label is already based on size and MOID. So these flags overlap. We will check this in the data. If needed, we remove the PHA flag from the score so we do not count the same thing twice.

---

## 8. Project Workflow

1. **Understand** – Read the problem and the data card.
2. **Load and look** – Open both files. Check rows, columns and data types.
3. **Clean** – Fix missing values, duplicates, wrong types and dates.
4. **Merge** – Join File 1 and File 2 carefully. Check the row count after joining.
5. **Explore and visualize** – Answer the five main questions with charts.
6. **Build the framework** – Make flags, score and priority levels.
7. **Find the top list** – Show the top 20 asteroids and the count of each level.
8. **One small ML model** – For example, a Decision Tree that tries to guess `is_pha` using only orbit-shape columns. This checks if orbit shape alone can show the hazard label.
9. **Conclusion** – Write findings, limits and ideas for future work.

---

## 9. What the Project Will Produce

- Clean, merged dataset
- Charts that answer each question
- A transparent priority score and levels
- A top-20 "deserves attention" list
- A "limited information" list (poorly observed asteroids)
- A short final report with findings and limits

---

## 10. Careful Points (Limits)

- This is **not** a collision prediction tool.
- **MOID is not the real approach distance.** It only measures the gap between two orbit paths.
- Asteroid **size is an estimate**. It comes from brightness (`absolute_magnitude`) and reflectivity (`albedo`).
- **Future close approaches are predictions**, not facts that already happened.
- Our thresholds are our own choices for learning. We will explain each one.

---

## 11. Short Summary

- **Problem:** Scientists cannot watch every asteroid equally.
- **Goal:** Find which asteroids deserve more attention.
- **Method:** Study size, orbit closeness, hazard label and observation quality using charts.
- **Result:** A simple, open priority score and a top list.
- **Limit:** It is an exploring tool, not a hit predictor.
