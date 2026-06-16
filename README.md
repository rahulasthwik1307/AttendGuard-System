# 🎓 AttendGuard-System

<p align="center">
  <h3 align="center">AI-Powered Biometric Attendance Management Platform</h3>
</p>

<p align="center">
  Secure attendance verification using Face Recognition, Liveness Detection,
  GPS Geofencing, and Dynamic QR Authentication.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Flutter-Mobile%20App-02569B?logo=flutter" />
  <img src="https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi" />
  <img src="https://img.shields.io/badge/Next.js-Web%20Portal-000000?logo=next.js" />
  <img src="https://img.shields.io/badge/InsightFace-Face%20Recognition-orange" />
  <img src="https://img.shields.io/badge/Supabase-Database-3ECF8E?logo=supabase" />
</p>

<p align="center">
  <a href="https://attend-secure.vercel.app">🌐 Live Portal</a> •
  <a href="https://huggingface.co/spaces/asthwik/attendance-face-api">🤖 Face API</a>
</p>

---
## 📖 Overview

AttendGuard is an AI-powered biometric attendance management platform designed to eliminate proxy attendance through secure identity verification and multi-factor authentication.

The system combines face recognition, liveness detection, GPS geofencing, and QR-based authentication to provide a secure, scalable, and modern attendance solution for educational institutions and organizations.

The platform consists of a Flutter-based student application, a Next.js web portal for teachers and administrators, and a FastAPI-powered face verification service utilizing modern computer vision techniques.

---

## ✨ Key Features

### 👤 Face Recognition Attendance

- ArcFace-based facial verification
- 512-dimensional face embeddings
- Real-time identity verification
- Cosine similarity matching

### 🛡️ Liveness Detection

- Adaptive blink detection
- Eye Aspect Ratio (EAR) validation
- Head pose verification
- Face quality assessment
- Multi-frame verification

### 📍 GPS Geofencing

- Location-restricted attendance
- Classroom boundary validation
- Real-time location verification

### 🔳 QR Authentication

- Dynamic QR attendance sessions
- Session-based attendance control
- Additional attendance verification layer

### 📊 Attendance Management

- Real-time attendance tracking
- Attendance reports and history
- Attendance analytics support
- Teacher attendance monitoring

### 🔐 Role-Based Access Control

- Student Access
- Teacher Access
- Administrator Access

---

## 🏗️ System Architecture

```text
                    Student-App
                     (Flutter)
                         │
                         ▼
                      Supabase
                         │
         ┌───────────────┴───────────────┐
         │                               │
         ▼                               ▼

 Face-Recognition-API         Admin-Teacher-Portal
 (FastAPI + InsightFace)            (Next.js)
```

---

## 📂 Repository Structure

```text
AttendGuard-System
│
├── Student-App
│   └── Flutter Mobile Application
│
├── Admin-Teacher-Portal
│   └── Next.js Web Dashboard
│
├── Face-Recognition-API
│   └── FastAPI Face Verification Service
│
└── README.md
```

---

## 🧠 AI & Computer Vision Pipeline

### Face Enrollment

1. User Registration
2. Face Capture
3. Blink Verification
4. Multi-Frame Capture
5. ArcFace Embedding Generation
6. Embedding Storage

### Face Verification

1. Face Detection
2. Liveness Detection
3. Face Quality Validation
4. ArcFace Embedding Extraction
5. Cosine Similarity Matching
6. Attendance Confirmation

---

## 🚀 Deployments

### 🌐 Admin & Teacher Portal

🔗 **Live Application:**  
[AttendGuard Portal](https://attend-secure.vercel.app)

### 🤖 Face Verification API

🔗 **Hugging Face Deployment:**  
[Attendance Face API](https://huggingface.co/spaces/asthwik/attendance-face-api)

---

## 🛠️ Technology Stack

### Artificial Intelligence & Computer Vision

- InsightFace (ArcFace)
- Face Recognition
- Liveness Detection
- Computer Vision
- Cosine Similarity Verification

### Backend

- Python
- FastAPI
- REST APIs
- Supabase

### Frontend & Mobile

- Flutter
- Next.js
- React

### Database

- PostgreSQL
- Supabase

### Cloud & Deployment

- Hugging Face Spaces
- Vercel
- Firebase Cloud Messaging

---

## 📦 Project Components

### Student-App

Flutter mobile application used by students to:

- Register facial identity
- Mark attendance
- View attendance history
- Receive notifications

### Admin-Teacher-Portal

Next.js dashboard used by teachers and administrators to:

- Manage students
- Manage classes
- Create attendance sessions
- Generate attendance reports
- Monitor attendance activities

### Face-Recognition-API

FastAPI service responsible for:

- Face Embedding Generation
- Face Verification
- Liveness Detection
- Face Quality Assessment
- Identity Authentication

---

## 🌟 Project Highlights

- AI-Powered Attendance Management System
- Biometric Identity Verification
- Multi-Factor Attendance Authentication
- Face Recognition with Liveness Detection
- GPS Geofencing and QR Verification
- Real-Time Attendance Tracking
- Full-Stack Mobile, Web, and AI Architecture
- Cloud Deployment using Hugging Face and Vercel

---

## 🔮 Future Enhancements

- Attendance Analytics Dashboard
- Offline Attendance Synchronization
- Multi-Institution Support
- Advanced Anti-Spoofing Models
- AI-Powered Attendance Insights

---

⭐ If you find this project useful, consider giving it a star.
