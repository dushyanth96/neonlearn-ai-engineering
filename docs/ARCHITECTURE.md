# AI Engineering Repository Architecture

## Overview

This repository contains 10 independent AI engineering projects based on the NeonLearn AI Engineering course.

Each project focuses on a different AI engineering concept.

## High-Level Learning Architecture

LLM Fundamentals
       |
       v
Chatbot → Classifier → Embeddings
                          |
                          v
                    RAG Systems
                          |
                          v
                      AI Agents
                          |
                          v
                   Structured Output
                          |
                          v
                 Memory & Middleware
                          |
                          v
                      LangGraph
                          |
                          v
                   Multi-Agent Systems

## Repository Design Principles

1. Each project has its own dependencies.
2. Each project has its own README.
3. Shared code belongs in the shared directory.
4. API keys must never be committed.
5. Code should be tested before completion.
6. Important technical decisions should be documented.

## Project Independence

Projects should be independently executable wherever practical.

Each project can have:
- Its own source code
- Its own requirements.txt
- Its own virtual environment
- Its own tests
- Its own documentation

## Technology Stack

- Python
- LLM APIs
- Hugging Face
- LangChain
- LangGraph
- ChromaDB
- PostgreSQL
- Pydantic

## Future Architecture

After completing the 10 projects, selected components may be integrated into a larger AI application.