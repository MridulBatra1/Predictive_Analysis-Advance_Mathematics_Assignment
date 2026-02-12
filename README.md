# Title: Probability Density Function using Non-Linear Model

---

## 1. Methodology

Data loading → Selecting NO₂ feature → Applying nonlinear transformation →  
Defining likelihood function → Parameter optimization → Displaying results

---

## 2. Description

- Dataset used: `data.csv`
- Working column: `no2`
- Transformed variable:  
  z = x + a sin(bx)
- Parameters estimated using optimization for the model:  
  p(z) = c e^( -λ (z - μ)² )

---

## 3. Objectives

- Perform nonlinear transformation of raw data  
- Estimate unknown model parameters  
- Apply numerical optimization technique  
- Print optimal values of λ, μ, and c  

---

## 4. Results

![alt text](image.png)

---
