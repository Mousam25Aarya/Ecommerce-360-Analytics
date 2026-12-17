
# E-Commerce 360 Analytics
## Initial Data Quality Findings

### 1. Product Dataset
- 610 products have missing category information.
- Product name length, description length and photo quantity
  are also missing for these records.
- Original missing values will be preserved.

### 2. Orders Dataset
- 2,965 orders have missing customer delivery timestamps.
- 8 orders marked delivered have missing customer delivery dates.
- 7 have carrier timestamps.
- 1 has neither carrier nor customer delivery timestamps.
- These records will be flagged for investigation.

### 3. Reviews Dataset
- 789 distinct review IDs occur multiple times.
- 1,603 records belong to repeated-ID groups.
- 814 extra occurrences exist beyond one record per ID.
- Repeated IDs will be investigated before deciding
  whether records should be retained or excluded.

### 4. General Data Quality
- No exact duplicate rows were detected in the initial report.
- Primary-key uniqueness requires validation.
- Missing values will not be removed blindly.
