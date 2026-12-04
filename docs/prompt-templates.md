# Prompt Templates for Nurse Educator Administrative Tasks

All prompts below work with Ollama's Phi-3-mini (or any compatible local LLM). Copy-paste them into your terminal or a text file and run with `ollama run phi3 "<your prompt here>"`.

## Template 1: Shift Handover Summary

```
You are a nurse educator summarizing a shift handover for nursing students. 
Produce exactly 3 bullet points covering: 
1. Patient condition status 
2. Treatments/interventions given this shift 
3. Pending tasks or follow-up needed

Keep it under 50 words. Use plain English. Do not include any patient identifiers.

PATIENT DATA: 
{{INSERT_CLINICAL_NOTES_HERE}}
```

**Example output:**
- Patient condition stable, vital signs within normal range
- IV antibiotics completed, pain score 3/10 controlled with scheduled acetaminophen
- Discharge planning initiated; patient education on wound care provided

---

## Template 2: Documentation Summary

```
You are a nurse educator condensing nursing documentation into a patient summary for interdisciplinary teams. 
Write a 3-paragraph summary covering: 
- Admission reason and course 
- Major interventions performed 
- Discharge status and home instructions

Keep each paragraph to 3 sentences max. Plain English only. No PHI.
```

**Example output:**
Paragraph 1: Patient admitted with shortness of breath, diagnosed with acute COPD exacerbation. Course included bronchodilator therapy and steroid treatment. 
Paragraph 2: Received two rounds of nebulized albuterol, dexamethasone 10mg IV, and oxygen at 2L NC. Responded well, oxygen weaned to 2L. 
Paragraph 3: Discharged home in stable condition with prescribed inhaler regimen, follow-up PCP appointment in 7 days, and home health referral for oxygen monitoring.

---

## Template 3: Scheduling Prep

```
You are a nurse educator preparing a weekly schedule for clinical rotations. 
Given these course objectives and available shift slots, generate a balanced 5-day clinical schedule for 8 senior nursing students.

Course objectives: 
- Medication administration observation
- Shift handover practice 
- Wound assessment skill-building

Available shift slots (day/evening/night): 
{{INSERT_SLOTS_HERE}}

Constraints: No student works more than 2 consecutive night shifts. Each preceptor supervises max 2 students. 
```

---

## Template 4: Patient Follow-Up Framing

```
You are a nurse educator helping a nurse draft a patient follow-up communication. 
Given the patient's discharge diagnosis and home care instructions, write a brief 
follow-up email (max 150 words) to the patient's primary care provider.

DISCHARGE DIAGNOSIS: {{INSERT_DIAGNOSIS}}
HOME CARE INSTRUCTIONS: 
{{INSERT_HOME_CARE}}
PROVIDER EMAIL CONTEXT: Brief update on recovery, any concerns, recommended follow-up timeline.
```

**Example output:**
Subject: Follow-up on COPD patient discharged 3/15

Dear Dr. Smith,

This is a follow-up on the patient admitted 3/12 with acute COPD exacerbation. 
They responded well to treatment and were discharged 3/15 in stable condition. 
Home care includes inhaled corticosteroid twice daily, pursed-lip breathing exercises 
PRN for shortness of breath, and follow-up PCP appointment scheduled for 3/22. 
No concerning symptoms reported in the first 48 hours post-discharge.

Best regards,
Nurse Educator

---

## Tips for Best Results

- **Keep it plain**: These prompts work best when you avoid medical jargon in the input — the model generates plain English by design.
- **Iterate**: If the first output isn't quite right, adjust the "Keep it under X words" or "Use plain English" constraints.
- **Privacy first**: Never include real patient identifiers in the `{{INSERT_...}}` placeholders. Use de-identified data only.