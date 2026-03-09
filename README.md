# Real-Time Voice AI Agent for Doctor Appointment Booking

## Overview
This project is a voice AI assistant that helps patients book,
cancel and reschedule doctor appointments using voice commands.

## Technologies Used
- Python
- FastAPI
- Whisper (Speech to Text)
- Langdetect
- Redis
- PostgreSQL
- gTTS
- WebSockets

## Architecture

User Voice → Speech-to-Text → Language Detection → AI Agent →  
Appointment Scheduler → Text-to-Speech → Audio Response

## Setup Instructions

Install dependencies:

pip install -r requirements.txt

Run server:

uvicorn backend.main:app --reload