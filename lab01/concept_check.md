# Lab 1: Agents Then and Now: PEAS and Your First LLM Call: Concept Check

Answer in your own words before the Wednesday session (independent work). Your answers feed Section 2 of your lab report (Concept and classical root).

## Q1. Give the PEAS description of a self-checkout machine at a supermarket.

_Your answer:_
Performance: Allows customers checkout their carts;requires payment for what they're due and accept payment. Ensures payment is collected before issuing a receipt acknowledging payment 

Environment: Store front; customer facing.

Actuators: Show content of cart as text and the and the associated costs and issue change for customer balance; 

Sensors: Cart details; receive cash, receiving mobile money or digital transaction related to payment.


## Q2. Is the Campus Info Bot's environment episodic or sequential? Justify your answer using what the bot needs to remember.

_Your answer:_
The Campus Info bot's environment would be classified as sequential rather than episodic since it may need to keep information about previous conversation turns; this gives the bot context to answer subsequent questions


## Q3. Which part of an LLM agent plays the role of the percept sequence?

_Your answer:_
The user's messages bundled or organized as a list in conversation turns.


## Q4. An agent gives a wrong office location because its facts block was out of date. Was it irrational? Explain.

_Your answer:_
No, it is rational. Rationality refers to the agent's ability to provide expected responses that maximizes its performance measure (how much it delivers on what it should do) with knowledge it already has. And the agent attempts this by finding and returning information most closely fitting the required task even if information isn't explicitly available.