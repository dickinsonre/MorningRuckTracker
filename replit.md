# Rucking Calories Calculator

## Overview

This is a comprehensive Streamlit web application that calculates calories burned during rucking (walking with a loaded backpack) with advanced terrain mapping and route planning capabilities. The app uses metabolic equations combined with interactive maps to provide accurate calorie estimates based on terrain difficulty, weather conditions, and personal fitness factors.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

The application follows a simple single-file architecture using Streamlit as the web framework. It's designed as a lightweight, standalone calculator with no external dependencies beyond the core calculation logic.

### Frontend Architecture
- **Framework**: Streamlit - chosen for its simplicity and rapid prototyping capabilities
- **UI Pattern**: Single-page application with real-time calculations
- **User Input**: Form-based input with validation
- **Output**: Immediate calculation results displayed on the same page

### Backend Architecture
- **Structure**: Single Python file (`app.py`) containing all logic
- **Calculation Engine**: Custom metabolic equations based on MET (Metabolic Equivalent of Task) values
- **Data Processing**: Pure Python functions with no external data storage

## Key Components

### Core Calculation Function
- `calculate_calories_burned()`: Main calculation engine using MET-based formulas
- Accounts for base metabolic rate, additional weight factor, and time estimation
- Uses research-based weight adjustment factor (12% increase per 10% body weight carried)

### Utility Functions
- `kg_to_lbs()`: Unit conversion for weight
- `km_to_miles()`: Unit conversion for distance
- `validate_inputs()`: Input validation for reasonable ranges (partially implemented)

### Calculation Logic
- Base MET value: 4.0 (moderate walking pace ~5km/h)
- Weight factor adjustment: 1.0 + (carried_weight / body_weight) × 0.12
- Time estimation: Based on 5 km/h walking speed
- Formula: Calories = Adjusted MET × Body Weight × Time

## Data Flow

1. User inputs body weight, distance, and carried weight through Streamlit interface
2. Input validation ensures reasonable ranges
3. Core calculation function processes inputs using metabolic equations
4. Results displayed immediately with unit conversions available
5. No data persistence - all calculations are session-based

## External Dependencies

### Core Dependencies
- **Streamlit**: Web framework for the user interface
- **NumPy**: Mathematical operations and calculations
- **Folium**: Interactive mapping library for terrain visualization
- **Streamlit-Folium**: Integration between Streamlit and Folium maps
- **Requests**: HTTP requests for weather API integration
- **Geopy**: Geocoding and location services

### Deployment Dependencies
- Python 3.x runtime environment
- No database or external API dependencies
- No authentication or user management systems

## Deployment Strategy

### Current Setup
- Single-file application suitable for various deployment platforms
- Streamlit Cloud, Replit, or local development server compatible
- No configuration files or environment variables required

### Scalability Considerations
- Stateless design allows for easy horizontal scaling
- No database means no data persistence concerns
- Could be enhanced with session state for user preferences

### Recent Changes (v8.0) - Ocean Blue Theme Update
- **Ocean Blue Water Theme**: Complete visual redesign with calming blue color scheme
- **Hydration Calculator**: Calculates water needs based on temperature, humidity, duration, and load
- **Electrolyte Recommendations**: Sodium and potassium guidance for longer rucks
- **Goal Setting System**: Weekly calorie targets and monthly distance goals with progress tracking
- **Load Progression Recommendations**: Personalized advice for gradually increasing pack weight
- **Export/Share Functionality**: Download workout summaries as text or CSV, share to social media
- **Pre-Dawn Mode**: Extra-dark theme toggle for early morning ruck planning (sidebar)
- **Mobile Optimization**: Touch-friendly controls and responsive layout improvements

### Previous Changes (v7.0)
- **Interactive Terrain Mapping**: Full Folium-based mapping system with multiple terrain layers (OpenStreetMap, Satellite, Topographic)
- **Route Planning Tools**: Draw routes, add markers, measure distances with visual feedback
- **Terrain Difficulty Analysis**: 7 terrain types with specific calorie multipliers (flat, rolling hills, hilly, mountainous, urban, trails, beach/sand)
- **Visual Distance Indicators**: Concentric circles showing 1km, 2.5km, 5km, and 10km radius from starting point
- **Enhanced Calculation Engine**: Integrated terrain multipliers into core calorie calculations

### Future Enhancements
- Real-time elevation profile analysis from drawn routes
- GPS track import and analysis
- Integration with fitness tracking APIs
- Historical route tracking and comparison

## Technical Decisions

### Framework Choice: Streamlit
- **Problem**: Need for rapid development of a simple calculator interface
- **Solution**: Streamlit for its minimal code requirements and built-in UI components
- **Alternatives**: Flask/Django (more complex), pure HTML/JS (more development time)
- **Pros**: Fast development, automatic UI generation, easy deployment
- **Cons**: Limited customization options, Streamlit-specific hosting requirements

### Calculation Method: MET-based Formula
- **Problem**: Need accurate calorie estimation for rucking activities
- **Solution**: Research-based MET calculations with weight adjustment factors
- **Rationale**: Balances accuracy with simplicity, uses established metabolic research
- **Limitations**: Doesn't account for individual metabolic variations, terrain, or environmental factors

### Architecture: Single-file Application
- **Problem**: Simple calculator doesn't warrant complex architecture
- **Solution**: All logic in single Python file
- **Pros**: Easy to understand, deploy, and maintain
- **Cons**: Limited scalability, harder to test individual components