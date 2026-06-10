# Intelligent Resume Screening System (FAISS + watsonx.ai)

## Overview

This project is an AI-powered Resume Screening System that automatically analyzes, ranks, and evaluates job candidates against a job description.

The solution combines semantic search using FAISS vector databases with IBM watsonx.ai large language models to create a modern AI-assisted recruitment workflow.

Instead of relying solely on keyword matching, the system uses embeddings and vector similarity search to identify the most relevant candidates and provide AI-generated evaluations.

---

## Business Problem

Recruiters often receive hundreds of resumes for a single role.

Manual screening is:

* Time-consuming
* Inconsistent
* Difficult to scale

This system automates the first stage of candidate evaluation by identifying the best-matching candidates and highlighting relevant skills.

---

## Solution Architecture

Resume PDFs
↓
PDF Text Extraction
↓
Sentence Transformers Embeddings
↓
FAISS Vector Database
↓
Semantic Similarity Search
↓
Top Candidate Retrieval
↓
Skill Matching Analysis
↓
IBM watsonx.ai Evaluation
↓
Candidate Ranking & Recommendations

---

## Features

### Resume Processing

* Upload multiple PDF resumes
* Extract candidate information automatically
* Convert resumes into semantic embeddings

### Vector Search

* FAISS-powered similarity search
* Fast candidate retrieval
* Scalable ranking system

### Skill Matching

* Detect matched skills
* Identify missing requirements
* Calculate candidate-job alignment

### AI Evaluation

* Generate candidate summaries
* Highlight strengths and weaknesses
* Create interview recommendations
* Provide hiring insights

---

## Technology Stack

### AI & Machine Learning

* IBM watsonx.ai
* Sentence Transformers
* FAISS Vector Database
* Natural Language Processing (NLP)

### Backend

* Python
* Streamlit

### Data Processing

* PyPDF2
* NumPy
* Pandas

### Cloud

* IBM Cloud
* IBM Cloud Object Storage
* IBM Code Engine

---

## Project Workflow

### Step 1: Upload Resumes

Users upload one or more PDF resumes.

### Step 2: Extract Text

Resume content is extracted and cleaned.

### Step 3: Generate Embeddings

Each resume is converted into vector embeddings using Sentence Transformers.

### Step 4: Build FAISS Index

Candidate vectors are stored in a FAISS vector database.

### Step 5: Submit Job Description

Recruiters provide a target job description.

### Step 6: Candidate Ranking

FAISS retrieves the most relevant resumes.

### Step 7: AI Evaluation

IBM watsonx.ai generates candidate assessments and hiring recommendations.

---

## Example Use Cases

* Recruitment agencies
* HR departments
* Talent acquisition teams
* Internal hiring workflows
* Enterprise candidate screening

---

## Future Improvements

* Multi-user authentication
* Candidate dashboard
* Recruiter analytics
* Interview question generation
* ATS integration
* Candidate report exports
* Agent-based recruiting workflows
* RAG-powered candidate search

---

## Author

Fezekile Gxalaba

AI Engineer | Machine Learning | Generative AI | IBM watsonx | Multi-Cloud (AWS, GCP, IBM Cloud)

LinkedIn: linkedin.com/in/fezekile-gxalaba

---

## Key Learning Outcomes

* Built a production-style AI application
* Implemented semantic search with FAISS
* Integrated IBM watsonx.ai foundation models
* Developed an AI-powered candidate ranking workflow
* Applied embeddings and vector databases to real-world recruitment challenges
