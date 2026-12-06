# Lab 2: Architectures: A ReAct Agent From Scratch: Concept Check

Answer in your own words before the Wednesday session (independent work). Your answers feed Section 2 of your lab report (Concept and classical root).

## Q1. Classify a thermostat, a chess engine and a ReAct agent as reactive, deliberative or hybrid, with one reason each.

_Your answer:_
Thermostat: Reactive; breaks current or heat provision when the material or heat threshold has been reached. Simple conditional responses

Chess Engine: Deliberative; has an overview of the world, and plans each step based on an algorithm designed to enable it reach its goal

ReAct Agent: Combines planning (deliberative) and immediate tool usages (reactive)


## Q2. In the trace above, which lines are percepts, and which are actions?

_Your answer:_
The percepts are the ingriendient names, quantities and prices and the actions are the calculations.


## Q3. Why do we pass `stop=["Observation:"]` when calling the model?

_Your answer:_
We pass that to prevent the model from hallucinating the tool call result before it comes in.


## Q4. Map the trace above to the BDI terms belief, desire and intention.

_Your answer:_
Belief: The information about the ingredients, the prices and quantities
Desire: How much money remains after purchasing
Intention: Calculate how much will be spent and obtain remainder/answer