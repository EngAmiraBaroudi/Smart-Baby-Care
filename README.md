Smart Baby Care 

Intelligent Infant Monitoring & Care Platform

Smart Baby Care is an AI-powered infant monitoring platform built around a cross-platform Flutter application. It combines mobile/web development with Machine Learning, Audio Signal Processing, FastAPI, Node.js, MongoDB, and YOLO-8 Computer Vision to help parents monitor infant-related information and analyze infant cries and dangerous movements.

 Project Overview

The platform provides:

Baby profile creation and management.

Multiple-baby selection and switching.

Baby information including name, birth date, gender, height, weight, and image.

Sleep and feeding information.

Infant cry recording or audio-file upload for AI analysis.

Cry classification into five categories.

Dangerous-movement detection using YOLO-8.

User authentication and authorization using JWT.

Persistent baby-selection state using SharedPreferences.

Backend storage using Node.js, Express, MongoDB, and Mongoose.

Real-time audio-analysis API using FastAPI.

Note: Smart Baby Care is a monitoring and assistance system; AI predictions should not be considered medical diagnoses.

 Problem Statement

Infants cannot verbally communicate their needs, making it difficult for parents to determine why a baby is crying or recognize potentially dangerous movements.

Smart Baby Care addresses this challenge by combining a parent-facing application with AI-based audio analysis and computer vision.

 Key Features

 Baby Profile Management

Users can:

Add a new baby.

Enter name, birth date, gender, height, and weight.

Optionally upload a baby image.

Edit baby information.

Delete a baby.

Select the active baby.

Switch between multiple babies.

View the selected baby's information on the Dashboard.

Baby images are uploaded from Flutter using MultipartRequest and handled by the backend using Multer.

 Authentication & User Management

The application uses authenticated sessions to associate baby information and analysis history with the correct user.

Implemented functionality includes:

JWT-based authentication.

Authorization headers.

Persistent token and user-ID storage.

Automatic login after application restart.

User profile updates.

Password-change validation using bcrypt.

Authenticated baby-management requests.

Ownership validation before deleting baby records.

 Infant Cry Analysis

The system allows an infant cry to be recorded or selected as an audio file and analyzed using a Machine Learning pipeline.

The reported model accuracy is 85%, with five cry categories:

Hunger

Belly pain

Burping

Discomfort

Tiredness

 Dangerous Movement Detection

YOLO-8 Computer Vision is integrated for real-time dangerous infant movement detection and safety-related push notifications.

 Sleep & Feeding

The Dashboard retrieves information associated with the selected baby, including sleep duration and feeding events.

 Monitoring & Notifications

The application includes care-related scheduling and notifications, including safety notifications associated with dangerous-movement detection.

 AI & Machine Learning

The cry-classification system uses Audio Signal Processing and supervised Machine Learning.

Audio analysis pipeline

Infant Cry
    ↓
Recording / File Upload
    ↓
Audio Preprocessing
    ↓
Noise Reduction
    ↓
Feature Extraction
    ↓
MFCC + Spectral Features + Tonnetz
    ↓
Feature Scaling / Label Encoding
    ↓
Voting Classifier
    ↓
Cry Category
    ↓
FastAPI Response
    ↓
Flutter Application

Audio Signal Processing

The project uses Librosa to extract:

MFCCs (Mel-Frequency Cepstral Coefficients)

Spectral Features

Tonnetz

Noise-reduction techniques are also applied to improve input quality.

Machine Learning Model

The system uses a Voting Classifier implemented with Scikit-learn.

The documented workflow includes:

Feature extraction.

Label Encoding.

Feature Scaling.

Model training.

Model evaluation.

Model serialization using joblib.

Reported accuracy: 85%

 FastAPI Audio Analysis API

A dedicated FastAPI service handles audio analysis.

Technologies

Python

FastAPI

Uvicorn

Scikit-learn

Librosa

NumPy

joblib

CORS

High-level flow

Flutter
   │
   │ Audio
   ▼
FastAPI
   │
   ├── Preprocessing
   ├── Feature Extraction
   ├── ML Model
   └── Prediction
   │
   ▼
Cry Classification Result
   │
   ▼
Flutter UI

CORS is configured to allow the Flutter application to communicate with the API.

👁️ Computer Vision – YOLO-8

The project integrates YOLO-8 for dangerous infant movement detection.

Camera
  ↓
Video Frames
  ↓
YOLO-8 Detection
  ↓
Dangerous Movement
  ↓
Safety Notification

Detailed YOLO-8 dataset, training parameters, classes, and evaluation metrics were not available in the supplied documentation, so they are intentionally not specified here.

 Flutter Application

The frontend is built using Flutter and Dart and targets:

Android

iOS

Web

Main application capabilities

Authentication.

Baby management.

Dashboard.

Baby selection.

Cry recording.

Audio file selection.

AI-analysis result display.

Sleep information.

Feeding information.

Scheduling.

Status monitoring.

Notifications.

Provider is used for shared application state management.

The audio interface uses Flutter Sound, while file selection and image selection use the corresponding Flutter packages.

 Baby Management Flow

ChildInfoScreen
      ↓
Enter Baby Information
      ↓
Select Optional Image
      ↓
MultipartRequest
      ↓
POST /api/users/baby
      ↓
Node.js / Express
      ↓
Multer
      ↓
MongoDB / Mongoose
      ↓
Baby Document
      ↓
AuthService
      ↓
Dashboard

The selected baby ID is persisted with SharedPreferences, allowing the application to restore the active baby after restart.

📊 Dashboard

The Dashboard displays information related to the selected baby:

Baby image.

Baby name.

Age in weeks.

Sleep.

Feeding.

Height.

Weight.

It also provides shortcuts to:

Sleep

Feeding

Schedule

Status

Sleep API

GET /api/babies/status/sleep/:babyId

Sleep duration is converted from minutes into hours for display.

Feeding API

GET /api/babies/status/feedings/:babyId

The application displays the number of feeding events.

🔗 Backend

The application communicates with a Node.js / Express backend connected to MongoDB / Mongoose.

Backend technologies

Node.js

Express

MongoDB

Mongoose

Multer

bcrypt

JWT

The backend manages users, baby records, authentication-related data, and stored application information.

🔌 API Examples

Create Baby

POST /api/users/baby

Get User Babies

GET /api/babies/user/:userId

Update Baby

PUT /api/babies/info/:babyId

Delete Baby

DELETE /api/babies/:id

Sleep Statistics

GET /api/babies/status/sleep/:babyId

Feeding Statistics

GET /api/babies/status/feedings/:babyId

Authenticated requests use:

Authorization: Bearer <token>

 Security

The documented implementation includes:

JWT authentication.

Bearer-token authorization.

Password verification using bcrypt.

Authenticated API requests.

User-specific baby records.

Ownership validation before deletion.

Before deleting a baby, the backend verifies that the baby belongs to the authenticated user.

 Overall System Architecture

                         ┌──────────────────────┐
                         │    Flutter Client    │
                         │ Android / iOS / Web  │
                         └──────────┬───────────┘
                                    │
                    ┌───────────────┼───────────────┐
                    │               │               │
                    ▼               ▼               ▼
              Baby Management  Cry Analysis    Monitoring
                    │               │               │
                    ▼               ▼               ▼
              Node.js API       FastAPI         YOLO-8
                    │               │               │
                    ▼               ▼               │
                MongoDB       ML Prediction        │
                    │               │               │
                    └───────────────┴───────────────┘
                                    │
                                    ▼
                             Flutter Results

 Machine Learning Workflow

Audio Data
    ↓
Preprocessing
    ↓
Noise Reduction
    ↓
Feature Extraction
    ↓
MFCC / Spectral / Tonnetz
    ↓
Feature Scaling
    ↓
Label Encoding
    ↓
Voting Classifier
    ↓
Evaluation
    ↓
Saved Model
    ↓
FastAPI Inference

 Functional Modules

Smart Baby Care
│
├── Authentication
│
├── Baby Management
│   ├── Add Baby
│   ├── Edit Baby
│   ├── Delete Baby
│   ├── Baby Selection
│   └── Baby Profile
│
├── Dashboard
│   ├── Sleep
│   ├── Feeding
│   ├── Schedule
│   └── Status
│
├── Cry Analysis
│   ├── Audio Recording
│   ├── File Upload
│   ├── Audio Processing
│   ├── Feature Extraction
│   └── ML Classification
│
├── Computer Vision
│   └── YOLO-8 Dangerous Movement Detection
│
├── Notifications
│
└── Backend
    ├── Node.js / Express
    ├── FastAPI
    └── MongoDB

 Technology Stack

Category

Technologies

Mobile / Web

Flutter, Dart

State Management

Provider

Backend

Node.js, Express

Database

MongoDB, Mongoose

Authentication

JWT, bcrypt

Machine Learning

Scikit-learn, Voting Classifier

Audio Processing

Librosa, MFCC, Spectral Features, Tonnetz

Model Serialization

joblib

AI API

FastAPI, Uvicorn

Computer Vision

YOLO-8

API Communication

HTTP, REST APIs

Local Storage

SharedPreferences

File Upload

MultipartRequest, Multer

Audio

Flutter Sound

Image Selection

Image Picker

Development

Git, VS Code

📸 Screenshots

Add the actual application screenshots to the repository and reference them here.

Recommended screenshots:

Login / Registration

Dashboard

Baby Profile

Add Baby

Cry Analysis

Cry Analysis Result

Sleep

Feeding

Schedule

Notifications

Example:

![Dashboard](screenshots/dashboard.png)
![Cry Analysis](screenshots/cry_analysis.png)
![Baby Profile](screenshots/baby_profile.png)

 Installation

The supplied documentation does not contain the complete deployment configuration, environment variables, or production URLs. Therefore, the following describes the required development components without claiming an unverified production setup.

Prerequisites

Flutter SDK

Dart SDK

Node.js

MongoDB

Python

FastAPI

Uvicorn

Flutter

flutter pub get
flutter run

Node.js Backend

npm install

Start the backend using the project's configured start script.

FastAPI

Install the Python dependencies required by the audio-analysis service and start the API using Uvicorn according to the project's FastAPI entry point.

Add the exact .env variables, model-file paths, backend URL, and API entry point from the actual repository before publishing the final README.

Future Improvements

Potential improvements include:

Expanding the infant-cry dataset.

Improving model accuracy and generalization.

Adding additional cry categories.

Improving real-time inference performance.

Expanding dangerous-movement scenarios.

Adding more monitoring analytics.

Improving cloud deployment and production infrastructure.

Adding automated testing across Flutter, backend, and AI services.

  Team & Contributions

Smart Baby Care was developed as a collaborative project.

Amira Ahmad Baroudi

Main documented contributions include:

Flutter application development.

User and baby management.

Provider-based application state management.

Audio recording and file-upload integration.

Integration of the AI analysis service.

Audio signal processing and Machine Learning development.

FastAPI audio-analysis integration.

Hala Almassri

The Backend and Computer Vision components were developed collaboratively as part of the project team.

Project Highlights

Cross-Platform Development

Flutter · Dart · Provider · REST APIs

Artificial Intelligence

Machine Learning · Scikit-learn · Voting Classifier · 85% Accuracy

Audio Intelligence

Librosa · MFCC · Spectral Features · Tonnetz

Backend

FastAPI · Node.js · Express · MongoDB

Computer Vision

YOLO-8

Security

JWT · bcrypt · Authorization

 License

This project was developed as an academic/project application. Add an appropriate open-source license here if the repository is intended for public distribution.

⭐ About

Smart Baby Care demonstrates the integration of Flutter application development, backend engineering, Machine Learning, Audio Signal Processing, and Computer Vision into a single practical infant-monitoring platform.
