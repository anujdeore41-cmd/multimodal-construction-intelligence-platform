# Multimodal Construction Intelligence Platform

## 1. Project Overview

The Multimodal Construction Intelligence Platform is an AI-powered web application designed to support construction-related activities through text-based and image-based AI capabilities.

The platform combines a React frontend, FastAPI backend, Google Gemini AI reasoning, and Cloudflare Workers AI image generation.

It provides construction safety guidance, structural crack analysis, project planning, property valuation, and daily construction assistance.

## 2. Technology Stack

| Component | Technology |
|---|---|
| Frontend | React 19 |
| Frontend build tool | Vite 8 |
| Backend | Python and FastAPI |
| API server | Uvicorn |
| Data validation | Pydantic |
| AI reasoning | Google Gemini |
| Architectural image generation | Cloudflare Workers AI (FLUX.1 schnell) |
| HTTP communication | Axios and httpx |
| Frontend deployment | Vercel |
| Backend deployment | Render |
| Version control | Git and GitHub |

## 3. System Architecture

The platform follows a frontend-backend architecture.

1. Users interact with the React frontend.
2. The frontend sends requests to the FastAPI backend.
3. The backend validates inputs using Pydantic schemas.
4. AI-related requests are processed through Google Gemini or Cloudflare Workers AI.
5. Structured results are returned to the frontend.
6. The frontend displays reports, recommendations, and generated images.

## 4. Implemented Features

### 4.1 Construction Site Safety Analysis

Users upload construction-site images and optionally provide descriptions.

The AI analyzes visible hazards, personal protective equipment, scaffolding, and environmental risks.

The output includes identified hazards, recommended PPE, and safety guidelines.

### 4.2 Structural Crack Detection

Users upload images of structural cracks for AI-assisted analysis.

The output includes crack classification, severity, probable causes, potential risks, repair recommendations, and preventive measures.

Unclear images may produce uncertain results rather than a definitive classification.

### 4.3 Construction Project Planning

Users provide project dimensions, number of floors, construction type, and city.

The system generates indicative material estimates, cost breakdowns, construction duration, schedule phases, and assumptions.

### 4.4 Architectural Image Generation

The project planning module can generate a conceptual architectural visualization using the planning report's visualization prompt.

Image generation is powered by Cloudflare Workers AI.

### 4.5 Real Estate Property Valuation

Users provide property location, property type, area, building age, bedrooms, bathrooms, and amenities.

The system returns indicative property value ranges, estimated price per square foot, rental estimates, rental yield, appreciation estimates, and valuation factors.

### 4.6 Construction Chatbot

Users can ask construction-related technical questions.

The chatbot returns an informative answer, key points, and relevant safety notes.

### 4.7 Daily Site Assistant

Users provide planned activities, workforce availability, and site conditions.

The assistant generates daily task breakdowns, required materials, equipment, safety precautions, safety checks, risk alerts, and coordination notes.

### 4.8 Weather-Aware Advisory

Users provide a planned construction activity, weather conditions, and optional site context.

The system generates a GO or NO-GO recommendation, weather risks, safety precautions, mitigation steps, and conditions requiring reassessment.

## 5. Backend API Reference

| Method | Endpoint | Purpose |
|---|---|---|
| GET | / | API home |
| GET | /health | Health check |
| POST | /analyze-safety | Construction safety analysis |
| POST | /analyze-cracks | Structural crack detection |
| POST | /generate-project-plan | Construction project planning |
| POST | /generate-architectural-image | Architectural image generation |
| POST | /estimate-property-value | Property valuation |
| POST | /construction-chatbot | Construction chatbot |
| POST | /daily-site-assistant | Daily site assistant |
| POST | /weather-advisory | Weather-aware advisory |

Interactive API documentation is available through the FastAPI Swagger interface at `/docs`.

## 6. Local Setup and Execution

### Backend Setup

Open PowerShell in the project root and execute:

```powershell
cd backend
.\venv\Scripts\Activate.ps1
uvicorn main:app --reload
```

The backend runs locally at:

`http://127.0.0.1:8000`

Swagger documentation:

`http://127.0.0.1:8000/docs`

### Frontend Setup

Open another PowerShell terminal in the project root:

```powershell
cd frontend
npm install
npm run dev
```

The frontend runs locally at:

`http://localhost:5173/`

### Production Build

To verify the frontend production build:

```powershell
cd frontend
npm run build
```

## 7. Deployment Configuration

The application is deployed using:

- Frontend: Vercel
- Backend: Render
- Source code: GitHub

Production frontend:

`https://multimodal-construction-platform-rho.vercel.app/`

Production backend:

`https://construction-intelligence-api-xazc.onrender.com`

Backend API documentation:

`https://construction-intelligence-api-xazc.onrender.com/docs`

The frontend uses the `VITE_API_URL` environment variable to communicate with the backend.

The backend requires the following environment variables:

- `GEMINI_API_KEY`
- `CLOUDFLARE_ACCOUNT_ID`
- `CLOUDFLARE_API_TOKEN`

Secret values must remain private and must not be committed to GitHub.

## 8. Validation and Testing

The platform has undergone local development and API testing.

The following areas are included in the validation process:

- Backend home and health-check endpoints.
- Frontend production build.
- Construction safety and crack analysis.
- Project planning and architectural image generation.
- Property valuation.
- Construction chatbot.
- Daily site assistant.
- Weather-aware advisory.
- Structured response validation using Pydantic.
- Input validation, error handling, and fallback behavior.

Final live end-to-end and edge-case verification should be recorded separately in the project testing checklist.

## 9. Limitations and Safety Considerations

1. AI-generated construction reports are advisory and must not replace qualified professional inspections.
2. Crack detection from images cannot confirm structural safety.
3. Construction cost and material estimates are indicative and are not certified quantity surveys or quotations.
4. Property valuations are estimates and are not verified live market valuations.
5. Weather advisories depend on the weather information entered by the user; they do not independently guarantee current weather conditions.
6. Architectural images are conceptual visualizations, not approved engineering or architectural drawings.
7. AI-generated outputs may vary between repeated requests.
8. External AI services may experience rate limits, network failures, or temporary unavailability.

## 10. Future Enhancements

Potential improvements include:

- Integration with live weather APIs.
- Real-time construction material pricing.
- More advanced computer vision for construction-site monitoring.
- User authentication and role-based access.
- Project history and report storage.
- PDF report generation and export.
- Multilingual construction assistance.
- Database integration for persistent project information.
- Improved monitoring, caching, and scalability.
- Automated testing and continuous integration pipelines.

## 11. Conclusion

The Multimodal Construction Intelligence Platform integrates multiple AI-powered construction features into a single web application.

Its React frontend, FastAPI backend, structured AI responses, and cloud deployment provide a foundation for construction planning, safety assistance, property estimation, and site-level decision support.

The platform is prepared for demonstration and further validation, with opportunities for future enhancement and scalability.
