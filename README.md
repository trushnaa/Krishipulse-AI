# 🌱 KrishiPulse — Hyperlocal AI-Powered Farm Intelligence System

**Turning field data into smarter farming decisions.**

KrishiPulse is an AI-powered, hyperlocal farm intelligence system designed to help farmers make informed decisions about irrigation, crop health, and weather-related risks. It combines IoT-based field measurements, weather information, satellite-derived insights, and agricultural models to generate actionable farming recommendations.

Through a multilingual, voice-first interface, farmers can interact with the system in their preferred language and receive practical, understandable advice about their fields.

---

## 📌 Table of Contents

- [The Problem](#-the-problem)
- [Our Solution](#-our-solution)
- [Key Features](#-key-features)
- [How KrishiPulse Works](#-how-krishipulse-works)
- [System Architecture](#-system-architecture)
- [Hardware Architecture](#-hardware-architecture)
- [Software Technology Stack](#-software-technology-stack)
- [Agricultural Intelligence Engine](#-agricultural-intelligence-engine)
- [Voice-First Interaction](#-voice-first-interaction)
- [Data Sources and Integrations](#-data-sources-and-integrations)
- [API Architecture](#-api-architecture)
- [Offline-First Approach](#-offline-first-approach)
- [Project Structure](#-project-structure)
- [Installation and Setup](#-installation-and-setup)
- [Future Scope](#-future-scope)
- [Limitations](#-limitations)
- [Contributing](#-contributing)
- [Team](#-team)

---

## 🌾 The Problem

Agriculture is highly dependent on environmental conditions, yet farmers often have limited access to timely, field-specific information.

Every day, farmers face important decisions:

- Should I irrigate my field today?
- Is the soil moisture sufficient for my crop?
- Is upcoming rainfall likely to affect my irrigation schedule?
- Are current environmental conditions favorable for spraying?
- Could upcoming weather conditions increase crop disease risk?
- Is it safe to proceed with harvesting?

These decisions directly affect crop productivity, water consumption, and farming expenses.

However, conventional weather applications generally provide broad regional forecasts rather than field-specific recommendations. Similarly, soil sensors provide measurements but do not necessarily translate those measurements into practical agricultural decisions.

**The problem isn't the lack of data. It's the gap between data and decision.**

Farmers need more than numbers, charts, and forecasts. They need information that helps them decide what to do, when to do it, and why.

---

## 💡 Our Solution

KrishiPulse bridges the gap between agricultural data and real-world farming decisions.

It brings together multiple information sources:

1. **IoT Sensor Data:** Measures field-level environmental conditions such as soil moisture, temperature, and humidity.
2. **Weather Intelligence:** Uses weather information and forecasts to understand upcoming environmental conditions.
3. **Satellite Insights:** Incorporates remote-sensing indicators to provide broader information about vegetation and environmental patterns.
4. **Agricultural Models:** Uses established agricultural methods and rule-based logic to generate recommendations.
5. **AI-Powered Voice Interface:** Allows farmers to ask questions and receive understandable responses in their preferred language.

Instead of overwhelming farmers with raw measurements, KrishiPulse translates available information into practical recommendations.

### Our Core Approach

| Time Horizon | What KrishiPulse Provides |
|---|---|
| Today | Immediate field-level recommendations |
| Next 2–3 Days | Short-term preparation and planning |
| Next 7 Days | Longer-term planning insights with appropriate uncertainty |
| Risk Alerts | Notifications about potentially unfavorable environmental conditions |

Recommendations are updated as new sensor measurements and weather information become available.

---

## 🚀 Key Features

### 1. Smart Irrigation Advisory

Helps farmers determine whether irrigation is necessary by combining:

- Soil moisture measurements.
- Crop type and growth stage.
- Weather forecasts.
- Expected rainfall.
- Reference evapotranspiration.
- Crop water requirements.

The system aims to provide understandable recommendations instead of simply displaying soil moisture percentages.

**Example:**

> Your soil moisture is below the recommended range. Rainfall is unlikely today. Consider irrigating your field.

Actual recommendations depend on crop-specific parameters, sensor calibration, and available environmental data.

### 2. Weather-Based Agricultural Intelligence

Weather conditions can significantly influence agricultural operations.

KrishiPulse incorporates weather information to help farmers understand:

- Upcoming rainfall.
- Temperature variations.
- Humidity conditions.
- Potential extreme weather.
- Conditions that may affect irrigation and spraying decisions.

The system distinguishes between immediate recommendations and longer-term planning insights.

### 3. Crop Disease Risk Advisory

Environmental conditions can influence the development and spread of several crop diseases.

KrishiPulse aims to assess potential disease-conducive conditions using available environmental information, including:

- Temperature.
- Relative humidity.
- Leaf wetness information, where available.
- Crop type.
- Crop growth stage.
- Weather conditions.

The initial approach focuses on identifying environmental risk conditions rather than claiming automatic disease diagnosis.

### 4. Extreme Weather Alerts

Unexpected environmental conditions can damage crops and disrupt farming operations.

KrishiPulse aims to provide alerts for potentially unfavorable conditions such as:

- Heavy rainfall.
- Heat stress.
- Unusually high temperatures.
- Strong winds.
- Other relevant weather risks.

Alerts can help farmers prepare before conditions become unfavorable.

### 5. Multilingual Voice-First Assistant

Farmers should not need technical knowledge or complex navigation to use agricultural technology.

KrishiPulse incorporates a conversational interface powered by Grok/xAI integration.

Farmers can ask questions in their preferred supported language and receive understandable responses.

Example queries:

- "Should I water my onion crop today?"
- "Will it rain in the next two days?"
- "What is the current condition of my field?"

The voice interface connects farmer queries to the agricultural advisory system rather than independently generating unverified farming decisions.

### 6. Offline-First Experience

Rural connectivity can be unreliable.

KrishiPulse is designed as a Progressive Web Application (PWA) with an offline-first approach.

The intended experience includes:

- Installable application interface.
- Cached application resources.
- Access to previously synchronized information.
- Local storage of selected data.
- Graceful handling of network interruptions.

Fresh weather forecasts and cloud-generated recommendations still require connectivity or previously synchronized information.

---

## ⚙️ How KrishiPulse Works

The system follows a data-to-decision pipeline.

### Step 1: Field Data Collection

IoT sensors collect environmental measurements from the agricultural field.

Potential measurements include:

- Soil moisture.
- Temperature.
- Relative humidity.

These measurements are collected through an ESP32-based sensor unit.

### Step 2: Data Transmission

The ESP32 processes the sensor readings and transmits the collected information to the backend through the configured communication system.

The proposed hardware architecture can use LoRa communication for long-range data transmission.

### Step 3: Data Processing

The FastAPI backend receives the incoming data and processes it.

The system combines:

- Sensor measurements.
- Weather information.
- Crop information.
- Growth-stage information.
- Available satellite-derived indicators.

### Step 4: Agricultural Analysis

The agricultural intelligence engine evaluates the available information using agricultural equations, rules, and suitable predictive models.

For example, irrigation recommendations can consider soil moisture, crop water requirements, and expected rainfall.

### Step 5: Recommendation Generation

The system generates structured recommendations containing:

- Suggested action.
- Reason for the recommendation.
- Relevant environmental conditions.
- Confidence or reliability information.
- Data freshness.

### Step 6: Farmer Interaction

Recommendations are displayed through the PWA interface.

Farmers can also interact through the multilingual voice assistant.

---

## 🏗️ System Architecture

KrishiPulse follows a modular architecture that separates data collection, backend processing, agricultural intelligence, and user interaction.

### High-Level Architecture

```text
                  FARMER
                     |
                     |
          React + Vite PWA
                     |
          Voice / Touch Interface
                     |
                     |
              FastAPI Backend
                     |
        ---------------------------
        |            |            |
        |            |            |
   IoT Telemetry   Weather     Voice Query
        |            |            |
        |            |        Grok / xAI
        |            |            |
        ---------------------------
                     |
              Data Processing
                     |
          Agricultural Intelligence
                     |
        ---------------------------
        |            |            |
        |            |            |
   Irrigation     Disease      Weather
    Advisory       Risk         Risk
        |            |            |
        ---------------------------
                     |
              PostgreSQL
                 + PostGIS
                     |
                     |
          Structured Recommendations
                     |
                     |
               Farmer PWA
```

### Main Architectural Components

| Component | Responsibility |
|---|---|
| PWA Frontend | Farmer-facing application |
| FastAPI Backend | API handling and business logic |
| IoT Sensor Unit | Environmental data collection |
| LoRa Communication | Sensor-to-gateway communication, where deployed |
| PostgreSQL | Structured data storage |
| PostGIS | Location-based spatial data management |
| Weather Integration | External weather information |
| Satellite Integration | Remote-sensing information |
| Agricultural Engine | Farming recommendations |
| Grok/xAI Integration | Conversational voice interaction |

---

## 🔌 Hardware Architecture

The proposed hardware component focuses on collecting field-level environmental measurements.

### Core Hardware Components

| Component | Purpose |
|---|---|
| ESP32 DevKit | Microcontroller and sensor data processing |
| Capacitive Soil Moisture Sensor | Measures soil moisture |
| DHT22 / Suitable Temperature-Humidity Sensor | Measures ambient temperature and humidity |
| LoRa Module (SX1278) | Long-range wireless communication |
| Gateway | Receives and forwards sensor data |

### Hardware Data Flow

```text
       Soil Moisture Sensor
                |
                |
       Temperature & Humidity
                |
                |
              ESP32
                |
                |
          LoRa Module
                |
                |
             Gateway
                |
                |
          Internet / Cloud
                |
                |
          FastAPI Backend
```

The final hardware configuration depends on field conditions, communication range, sensor calibration, and deployment requirements.

---

## 💻 Software Technology Stack

### Frontend

| Technology | Purpose |
|---|---|
| React.js | User interface development |
| TypeScript | Type-safe frontend development |
| Vite | Development server and build tooling |
| Tailwind CSS | Responsive UI styling |
| PWA | Installable web application |
| Service Workers | Offline resource caching |

### Backend

| Technology | Purpose |
|---|---|
| Python | Backend development |
| FastAPI | REST API development |
| PostgreSQL | Relational database |
| PostGIS | Geospatial data management |

### AI and Agricultural Intelligence

| Technology / Method | Purpose |
|---|---|
| Grok / xAI API | Conversational AI integration |
| Rule-Based Engine | Agricultural decision logic |
| FAO-56 Penman-Monteith | Reference evapotranspiration estimation |
| Crop Coefficients (Kc) | Crop-specific water requirement estimation |
| Growing Degree Days (GDD) | Crop growth-stage analysis |
| Random Forest | Potential environmental prediction models |
| Quantile Mapping | Potential rainfall bias correction |

### Hardware and Communication

| Technology | Purpose |
|---|---|
| ESP32 | Sensor data acquisition |
| Capacitive Soil Moisture Sensor | Soil moisture monitoring |
| DHT22 | Temperature and humidity monitoring |
| LoRa / SX1278 | Long-range wireless communication |

---

## 🧠 Agricultural Intelligence Engine

The agricultural intelligence engine is the core decision-making component of KrishiPulse.

Its purpose is to convert environmental measurements into meaningful agricultural recommendations.

### 1. Irrigation Intelligence

Irrigation recommendations can be based on the relationship between crop water requirements, soil moisture, and expected rainfall.

A key component is reference evapotranspiration (ET₀).

KrishiPulse proposes using the FAO-56 Penman-Monteith methodology to estimate reference evapotranspiration.

Crop evapotranspiration can then be estimated using:

**ETc = Kc × ET₀**

Where:

- ETc = Crop evapotranspiration.
- Kc = Crop coefficient.
- ET₀ = Reference evapotranspiration.

Crop-specific coefficients and growth stages help estimate crop water requirements.

The irrigation engine can combine this information with soil moisture measurements and rainfall forecasts to generate recommendations.

### 2. Crop Growth Analysis

Growing Degree Days (GDD) can help estimate crop development based on accumulated temperature.

A simplified calculation is:

**GDD = (Tmax + Tmin) / 2 − Tbase**

Where:

- Tmax = Maximum daily temperature.
- Tmin = Minimum daily temperature.
- Tbase = Base temperature for the crop.

GDD can support crop growth-stage estimation when suitable crop-specific parameters are available.

### 3. Disease Risk Assessment

Disease risk is influenced by environmental conditions and crop-specific susceptibility.

The proposed system evaluates relevant factors such as:

- Temperature.
- Humidity.
- Leaf wetness duration, where available.
- Crop growth stage.
- Weather history.

Rule-based conditions can initially identify potentially favorable environments for disease development.

Predictive models can be introduced after sufficient field data becomes available.

### 4. Predictive Modelling

KrishiPulse can incorporate machine learning models for selected prediction tasks.

Potential applications include:

| Model | Potential Application |
|---|---|
| Random Forest | Soil moisture estimation |
| Random Forest | Leaf wetness duration estimation |
| Quantile Mapping | Rainfall forecast bias correction |

Machine learning models require reliable training data, suitable validation, and field-level testing before being used for real agricultural recommendations.

---

## 🎙️ Voice-First Interaction

KrishiPulse aims to make agricultural intelligence accessible through natural language interaction.

The voice system follows a structured processing pipeline.

```text
       Farmer Speaks
              |
              |
        Audio Input
              |
              |
       Speech-to-Text
              |
              |
       Intent Recognition
              |
              |
      Extract Crop / Context
              |
              |
       Agricultural Engine
              |
              |
       Generate Advisory
              |
              |
        Response Text
              |
              |
         Text-to-Speech
              |
              |
       Farmer Hears Answer
```

### Voice Processing Components

**1. Speech-to-Text (STT)**

Converts the farmer's spoken question into text.

**2. Natural Language Understanding (NLU)**

Identifies the farmer's intent and extracts relevant information.

Example:

Input: "Should I irrigate my onion crop today?"

Extracted information:

```json
{
  "intent": "IRRIGATION_QUERY",
  "crop": "ONION",
  "time": "TODAY"
}
```

**3. Agricultural Decision Engine**

Processes the request using available field measurements, crop information, and weather data.

**4. Text-to-Speech (TTS)**

Converts the generated response into spoken output.

Grok/xAI is intended to support the conversational AI layer. Agricultural recommendations remain grounded in the separate advisory engine.

---

## 🌍 Data Sources and Integrations

KrishiPulse is designed to combine multiple sources of agricultural and environmental information.

| Data Source | Intended Application |
|---|---|
| NASA POWER | Meteorological and solar data |
| Google Earth Engine | Satellite imagery processing |
| Sentinel-2 | Vegetation monitoring and NDVI |
| MODIS | Land surface temperature and vegetation indicators |
| GPM IMERG | Precipitation information |
| MOSDAC | Meteorological and satellite information |
| ISRO Bhoonidhi / VEDAS | Earth observation data access and analysis |
| Grok / xAI | Conversational AI integration |

**Note:** Data availability, API access, licensing, resolution, and integration requirements must be verified before deployment. Satellite-derived indicators are not equivalent to direct field measurements.

---

## 🔗 API Architecture

The proposed backend exposes REST API endpoints for sensor communication and agricultural advisory services.

| Method | Endpoint | Description |
|---|---|---|
| POST | `/telemetry` | Receives IoT sensor measurements |
| GET | `/advisory/irrigation` | Retrieves irrigation recommendations |
| GET | `/advisory/disease` | Retrieves disease-risk information |
| GET | `/advisory/extreme-weather` | Retrieves extreme-weather alerts |
| POST | `/report/symptom` | Submits crop symptom reports |
| POST | `/voice/query` | Processes voice-related queries |
| GET | `/node/health` | Checks sensor-node health |

### Example Sensor Telemetry

```json
{
  "node_id": "NODE_001",
  "location": {
    "latitude": 19.0760,
    "longitude": 72.8777
  },
  "soil_moisture": 32.5,
  "temperature": 29.4,
  "humidity": 68.2,
  "timestamp": "2026-12-08T10:30:00Z"
}
```

*Example payload for illustrating the proposed telemetry format.*

### Example Advisory Response

```json
{
  "advisory_type": "IRRIGATION",
  "crop": "ONION",
  "recommendation": "IRRIGATION_REQUIRED",
  "reason": [
    "Soil moisture is below the configured threshold",
    "No significant rainfall is expected"
  ],
  "confidence": "MEDIUM",
  "data_freshness": "RECENT"
}
```

*Example response illustrating the proposed advisory structure.*

---

## 📡 Offline-First Approach

Connectivity is a major challenge in rural environments.

KrishiPulse is designed to provide a usable experience even when internet connectivity is inconsistent.

The PWA architecture supports:

- Application installation through a browser.
- Cached frontend resources.
- Local storage of selected information.
- Access to previously synchronized data.
- Synchronization when connectivity returns.

The system should clearly identify when information was last updated.

It should not present outdated forecasts or recommendations as current information.

---

## 📁 Project Structure

The following is a proposed modular project structure for the PWA-based architecture.

```text
KrishiPulse/
│
├── frontend/
│   ├── public/
│   │   ├── icons/
│   │   └── manifest.json
│   │
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── services/
│   │   ├── hooks/
│   │   ├── store/
│   │   ├── utils/
│   │   └── types/
│   │
│   ├── index.html
│   ├── package.json
│   └── vite.config.ts
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── services/
│   │   ├── agricultural_engine/
│   │   ├── voice/
│   │   └── database/
│   │
│   ├── main.py
│   └── requirements.txt
│
├── hardware/
│   ├── esp32/
│   ├── sensors/
│   └── communication/
│
├── ml_models/
│   ├── soil_moisture/
│   ├── leaf_wetness/
│   └── rainfall/
│
├── docs/
│   ├── architecture.md
│   └── api_documentation.md
│
└── README.md
```

---

## 🛠️ Installation and Setup

The following instructions describe the intended development setup.

### Prerequisites

Install:

- Node.js and npm.
- Python 3.10 or later.
- PostgreSQL.
- Git.

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/KrishiPulse.git

cd KrishiPulse
```

### 2. Frontend Setup

```bash
cd frontend

npm install

npm run dev
```

The Vite development server will display the local URL where the application is running.

### 3. Backend Setup

Open another terminal:

```bash
cd backend
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it.

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the FastAPI server:

```bash
uvicorn app.main:app --reload
```

The API documentation can be accessed through:

```text
http://127.0.0.1:8000/docs
```

*Adjust the backend startup command if the application entry point differs.*

### 4. Environment Variables

Create a `.env` file in the backend directory.

Example:

```env
DATABASE_URL=postgresql://username:password@localhost/krishipulse

XAI_API_KEY=your_xai_api_key

WEATHER_API_KEY=your_weather_api_key
```

Configure additional variables according to the integrations being used.

**Security:** Never expose permanent API keys in frontend code, public repositories, or browser-side environment variables. Keep secret credentials on the backend.

---

## 🔮 Future Scope

KrishiPulse is designed to evolve into a broader farm intelligence platform.

Potential future enhancements include:

- Crop-specific irrigation optimization.
- Improved hyperlocal weather forecasting.
- Additional crop disease-risk models.
- Satellite-based vegetation monitoring.
- Integration of additional field sensors.
- More regional language support.
- SMS and IVR-based advisory delivery.
- Improved offline synchronization.
- Historical field analytics.
- Farmer feedback and recommendation evaluation.
- Integration with agricultural experts for symptom-report verification.

The long-term goal is to make reliable, understandable agricultural intelligence more accessible to farmers.

---

## ⚠️ Limitations

KrishiPulse is an agricultural decision-support system, not a replacement for agricultural experts or on-field judgment.

Some important considerations:

- Sensor readings require calibration and appropriate installation.
- Weather forecasts contain uncertainty.
- Satellite observations may not provide field-level resolution for every parameter.
- Disease-risk estimates do not confirm the presence of a disease.
- Recommendations depend on the quality and freshness of available data.
- Predictive models require representative field data and proper validation.
- Agricultural recommendations must account for crop variety, soil conditions, growth stage, and local practices.

The system should communicate uncertainty rather than present estimates as guaranteed outcomes.

---

## 🤝 Contributing

Contributions, suggestions, and improvements are welcome.

If you would like to contribute:

1. Fork the repository.
2. Create a new feature branch.
3. Make your changes.
4. Test your implementation.
5. Submit a pull request.

Please ensure that new agricultural recommendations are supported by appropriate agricultural reasoning and validation.

---

## 🌱 Our Vision

We believe technology should adapt to farmers, not the other way around.

Farmers already possess valuable knowledge of their land. KrishiPulse aims to complement that knowledge with timely environmental information and practical recommendations.

**A farmer doesn't get to press undo.**

Every decision matters. Every drop of water matters. Every growing season matters.

Our goal is to help farmers make those decisions with better information, greater confidence, and technology they can actually use.

---

**KrishiPulse — From Field Data to Farming Decisions.**
