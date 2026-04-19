#Assignment

## Task 1: Deterministic Decision Tree

This project implements a deterministic decision tree using Python to determine whether a user is ready to apply for a Data Analyst job.

### Logic
The program asks three questions:
1. Do you know SQL and Excel?
2. Do you have at least one project?
3. Is your resume ready?

Based on the answers, it provides a final decision.

### Outputs
- Learn SQL and Excel  
- Build a project  
- Prepare resume  
- Apply for Data Analyst jobs  

### Guardrails
- Only "yes/no" inputs are allowed  
- Input validation is implemented  
- No randomness in logic  
- Same input always gives the same output  

### Diagram
The visual representation of the decision tree is provided in:
decision_tree.png

---

## Task 2: AI Agent

This project includes a simple rule-based AI Agent called "Daily Reflection AI Agent".

### Features
- Takes user input (mood, productivity, energy)  
- Applies rule-based logic  
- Calculates a performance score  
- Provides feedback based on the score  

### How it Works
The agent assigns a score based on:
- Mood (good/bad)  
- Productivity (yes/no)  
- Energy level (high/low)  

Based on the total score, it generates a reflection.

### Guardrails
- Input validation (restricted options)  
- No randomness  
- Deterministic behavior  
- Controlled outputs  

---

## Tools Used
- Python  

---

## Project Structure

decision_tree_assignment/
├── decision_tree.py
├── ai_agent.py
├── README.md
├── decision_tree.png
