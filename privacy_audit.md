Direct identifier--> Names the person outright	
Name: Jordan Hadded, Patient_ID: P9001

Quasi-identifie --> Not a name, but a combination that can single someone out	
Age: 31, Zip_Code: 40605, Visit_Date: 2026-10-16, Condition: Migraine

Sensitive --> Reveals something private about them 
Condition: Migraine, Insurance_Plan: PPO-A

Non-identifying--> Safe in aggregate 
Visit count: 8

1. Patient_ID has 80 distinct values in 80 rows — it identifies every single patient by itself, even though it is "just a code." A code is still an identifier.
2. Name has only 20 distinct values, because 80 visits came from 20 patients who returned. A name plus a date usually does pin one visit exactly. That is the same re-identification idea as Part 3, arriving early.
3. Zip_Code has only 6 distinct values and Condition only 9. Neither identifies anyone by itself. 