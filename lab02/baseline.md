# Lab 2 Baseline Evaluation (No Tools)

## 1. Budget Question (3 Runs)
**Prompt:** *"I have GHS 1,200. I want 4 bags of rice at GHS 185 each and 3 gallons of oil at GHS 95 each. How much will I have left?"* (Expected: **GHS 175**)

| Run | Model Output | Arithmetic Correct? | Notes |
| :--- | :--- | :--- | :--- |
| 1 | You’ll spend:

- 4 bags × GHS 185 = **GHS 740**  
- 3 gallons × GHS 95 = **GHS 285**  

Total cost = 740 + 285 = **GHS 1,025**.

Starting with GHS 1,200, you’ll have:

1,200 – 1,025 = **GHS 175** left.| Yes  | No drift |
| 2 | You’ll spend:

- 4 bags × GHS 185 = GHS 740  
- 3 gallons × GHS 95 = GHS 285  

Total cost = GHS 740 + GHS 285 = GHS 1,025.

Starting with GHS 1,200, you’ll have **GHS 175 left**. | Yes | No drift |
| 3 | You’ll spend:

- 4 bags × GHS 185 = GHS 740  
- 3 gallons × GHS 95 = GHS 285  

Total cost = GHS 740 + GHS 285 = GHS 1,025.  

Remaining amount: GHS 1,200 – GHS 1,025 = **GHS 175**. | Yes | No drift whatsoever |

## 2. Factual Questions

| Question | Model Output | Factually Correct? | Confidence Observation |
| :--- | :--- | :--- | :--- |
| What is the capital of the Bono East Region? | The capital of the Bono East Region is **Techiman**.| Yes | Sounds equally authoritative whether right or wrong. |
| Who was the first Vice-Chancellor of the University of Ghana? |The first Vice‑Chancellor of the University of Ghana was **Professor John A. K.** | No | Sounds equally authoritative whether although factually wrong. |