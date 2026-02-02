import streamlit as st
import numpy as np
import requests
import json
from datetime import datetime, timedelta
from geopy.geocoders import Nominatim
import os
import folium
from streamlit_folium import st_folium

# Load custom CSS
def load_css():
    css = """
    <style>
    /* Global App Styling - Ocean Blue Water Theme */
    .stApp {
        background: linear-gradient(135deg, #0a1628 0%, #0d2137 50%, #0a192f 100%);
        font-family: 'Arial', sans-serif;
    }
    
    .main .block-container {
        background: rgba(10, 22, 40, 0.95);
        padding: 2rem;
        border-radius: 15px;
        border: 1px solid #1e90ff20;
        backdrop-filter: blur(10px);
        box-shadow: 0 8px 32px rgba(30, 144, 255, 0.15);
        margin-top: 1rem;
        max-width: 1400px !important;
        width: 95% !important;
        margin-left: auto !important;
        margin-right: auto !important;
    }
    
    /* Desktop-specific wider layout */
    @media (min-width: 1200px) {
        .main .block-container {
            max-width: 1600px !important;
            width: 90% !important;
            padding: 3rem !important;
        }
    }
    
    /* Ultra-wide desktop layout */
    @media (min-width: 1600px) {
        .main .block-container {
            max-width: 1800px !important;
            width: 85% !important;
        }
    }
    
    /* Typography */
    h1, h2, h3 { 
        color: #4FC3F7 !important; 
        font-family: 'Arial', sans-serif !important;
        font-weight: 600 !important;
        text-shadow: 0 2px 4px rgba(79, 195, 247, 0.3);
    }
    
    p, div, span, .stMarkdown {
        color: #E0F7FA !important;
    }
    
    h1 {
        font-size: 1.8rem !important;
        margin-bottom: 1rem !important;
    }
    
    h2 {
        font-size: 1.4rem !important;
        margin-bottom: 0.8rem !important;
    }
    
    h3 {
        font-size: 1.2rem !important;
        margin-bottom: 0.6rem !important;
    }
    
    /* Modern Input Fields */
    .stNumberInput > div > div > input {
        background: rgba(13, 33, 55, 0.8) !important;
        color: #E0F7FA !important;
        border: 2px solid rgba(30, 144, 255, 0.4) !important;
        border-radius: 10px !important;
        font-size: 16px !important;
        padding: 12px !important;
        transition: all 0.3s ease !important;
        -webkit-appearance: none !important;
        -webkit-text-fill-color: #E0F7FA !important;
        opacity: 1 !important;
    }
    
    .stNumberInput > div > div > input:focus {
        border-color: #4FC3F7 !important;
        box-shadow: 0 0 15px rgba(79, 195, 247, 0.4) !important;
        background: rgba(13, 33, 55, 1) !important;
    }
    
    .stTextInput > div > div > input {
        background: rgba(13, 33, 55, 0.8) !important;
        color: #E0F7FA !important;
        border: 2px solid rgba(30, 144, 255, 0.4) !important;
        border-radius: 10px !important;
        font-size: 16px !important;
        padding: 12px !important;
        transition: all 0.3s ease !important;
        -webkit-appearance: none !important;
        -webkit-text-fill-color: #E0F7FA !important;
        opacity: 1 !important;
    }
    
    .stTextInput > div > div > input:focus {
        border-color: #4FC3F7 !important;
        box-shadow: 0 0 15px rgba(79, 195, 247, 0.4) !important;
        background: rgba(13, 33, 55, 1) !important;
    }
    
    .stSelectbox > div > div > div {
        background: rgba(13, 33, 55, 0.8) !important;
        color: #E0F7FA !important;
        border: 2px solid rgba(30, 144, 255, 0.4) !important;
        border-radius: 10px !important;
        font-size: 16px !important;
        transition: all 0.3s ease !important;
    }
    
    /* Modern Buttons */
    .stButton > button {
        background: linear-gradient(135deg, #1e90ff, #0077be) !important;
        color: white !important;
        border: none !important;
        border-radius: 10px !important;
        padding: 12px 24px !important;
        font-weight: 600 !important;
        transition: all 0.3s ease !important;
        box-shadow: 0 4px 15px rgba(30, 144, 255, 0.4) !important;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 6px 20px rgba(30, 144, 255, 0.5) !important;
        background: linear-gradient(135deg, #0077be, #005a9e) !important;
    }
    
    /* iOS Safari specific overrides */
    input[type="number"], input[type="text"], select {
        -webkit-appearance: none !important;
        -webkit-text-fill-color: #E0F7FA !important;
        background-color: #0d2137 !important;
        color: #E0F7FA !important;
        opacity: 1 !important;
        border: 2px solid #1e90ff !important;
    }
    
    /* Enhanced Metrics */
    .stMetric {
        background: linear-gradient(135deg, rgba(13, 33, 55, 0.9), rgba(10, 25, 47, 0.9)) !important;
        border: 1px solid rgba(30, 144, 255, 0.3) !important;
        border-radius: 12px !important;
        padding: 1rem !important;
        color: #E0F7FA !important;
        margin-bottom: 1rem !important;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3) !important;
        transition: transform 0.2s ease !important;
    }
    
    .stMetric:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 6px 20px rgba(30, 144, 255, 0.2) !important;
    }
    
    .stMetric > div > div {
        color: #E0F7FA !important;
    }
    
    /* Info/Success/Warning boxes */
    .stAlert {
        background: rgba(13, 33, 55, 0.8) !important;
        border-radius: 10px !important;
        border-left: 4px solid #4FC3F7 !important;
        backdrop-filter: blur(10px) !important;
    }
    
    .stMetric [data-testid="metric-container"] > div {
        font-size: 0.9rem !important;
    }
    
    .stMetric [data-testid="metric-container"] > div > div {
        font-size: 1.2rem !important;
    }
    
    /* ========================================
       DESKTOP MODE STYLES (min-width: 769px)
       ======================================== */
    @media (min-width: 769px) {
        /* Desktop: Multi-column layouts */
        .desktop-grid {
            display: grid;
            grid-template-columns: repeat(2, 1fr);
            gap: 1.5rem;
        }
        
        .desktop-grid-3 {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 1.5rem;
        }
        
        /* Desktop: Horizontal card layout */
        .stMetric {
            min-height: 100px !important;
        }
        
        /* Desktop: Wider expanders */
        .streamlit-expanderHeader {
            font-size: 1.1rem !important;
            padding: 1rem !important;
        }
        
        /* Desktop: Side-by-side sections */
        .stColumns {
            gap: 2rem !important;
        }
        
        /* Desktop: Larger touch targets */
        .stButton > button {
            min-height: 48px !important;
            font-size: 1rem !important;
        }
        
        /* Desktop: Map sizing */
        iframe[title="streamlit_folium.st_folium"] {
            min-height: 500px !important;
        }
        
        /* Desktop mode indicator */
        .mode-indicator-desktop {
            display: block !important;
        }
        .mode-indicator-mobile {
            display: none !important;
        }
    }
    
    /* ========================================
       TABLET MODE STYLES (481px - 768px)
       ======================================== */
    @media (min-width: 481px) and (max-width: 768px) {
        .main .block-container {
            padding: 1rem !important;
            margin: 0;
        }
        
        h1 {
            font-size: 1.6rem !important;
            text-align: center;
            margin-bottom: 0.75rem !important;
        }
        
        h2 {
            font-size: 1.3rem !important;
            margin-bottom: 0.6rem !important;
        }
        
        /* Tablet: 2-column grid where possible */
        .stColumns > div[data-testid="column"] {
            min-width: 45% !important;
        }
        
        /* Tablet: Map sizing */
        iframe[title="streamlit_folium.st_folium"] {
            min-height: 400px !important;
        }
        
        .stMetric {
            padding: 0.75rem !important;
        }
    }
    
    /* ========================================
       MOBILE MODE STYLES (max-width: 768px)
       ======================================== */
    @media (max-width: 768px) {
        .main .block-container {
            padding: 0.5rem !important;
            margin: 0 !important;
        }
        
        h1 {
            font-size: 1.5rem !important;
            text-align: center;
            margin-bottom: 0.5rem !important;
        }
        
        h2 {
            font-size: 1.2rem !important;
            margin-bottom: 0.5rem !important;
        }
        
        h3 {
            font-size: 1.1rem !important;
            margin-bottom: 0.4rem !important;
        }
        
        .stNumberInput label {
            font-size: 0.9rem !important;
        }
        
        .stNumberInput > div > div > input {
            font-size: 16px !important;
            padding: 0.75rem !important;
            width: 100% !important;
            background-color: #0d2137 !important;
            color: #E0F7FA !important;
            border: 2px solid #1e90ff !important;
            -webkit-appearance: none !important;
            -webkit-text-fill-color: #E0F7FA !important;
            min-height: 48px !important;
        }
        
        .stTextInput > div > div > input {
            font-size: 16px !important;
            padding: 0.75rem !important;
            width: 100% !important;
            background-color: #0d2137 !important;
            color: #E0F7FA !important;
            border: 2px solid #1e90ff !important;
            -webkit-appearance: none !important;
            -webkit-text-fill-color: #E0F7FA !important;
            min-height: 48px !important;
        }
        
        .stSelectbox > div > div > div {
            background-color: #0d2137 !important;
            color: #E0F7FA !important;
            border: 2px solid #1e90ff !important;
            font-size: 16px !important;
            min-height: 48px !important;
        }
        
        /* iOS specific fixes */
        input[type="number"], input[type="text"] {
            -webkit-appearance: none !important;
            -webkit-text-fill-color: #E0F7FA !important;
            opacity: 1 !important;
        }
        
        .stMetric [data-testid="metric-container"] > div {
            font-size: 0.85rem !important;
        }
        
        .stMetric [data-testid="metric-container"] > div > div {
            font-size: 1.1rem !important;
        }
        
        /* Mobile: Stack all columns vertically */
        .stColumns > div[data-testid="column"] {
            width: 100% !important;
            flex: none !important;
            margin-bottom: 0.75rem !important;
        }
        
        /* Mobile: Reduce spacing */
        .element-container {
            margin-bottom: 0.5rem !important;
        }
        
        /* Mobile: Compact metrics */
        .stMetric {
            margin-bottom: 0.5rem !important;
            padding: 0.75rem !important;
        }
        
        /* Mobile: Touch-friendly buttons */
        .stButton > button {
            width: 100% !important;
            min-height: 52px !important;
            font-size: 1rem !important;
            padding: 0.75rem 1rem !important;
            margin-bottom: 0.5rem !important;
        }
        
        /* Mobile: Compact expanders */
        .streamlit-expanderHeader {
            font-size: 0.95rem !important;
            padding: 0.75rem !important;
        }
        
        /* Mobile: Full-width download buttons */
        .stDownloadButton > button {
            width: 100% !important;
            min-height: 48px !important;
        }
        
        /* Mobile: Map height */
        iframe[title="streamlit_folium.st_folium"] {
            min-height: 300px !important;
            max-height: 350px !important;
        }
        
        /* Mobile: Hide sidebar by default hint */
        [data-testid="stSidebar"] {
            min-width: 260px !important;
        }
        
        /* Mobile mode indicator */
        .mode-indicator-desktop {
            display: none !important;
        }
        .mode-indicator-mobile {
            display: block !important;
        }
        
        /* Mobile: Scrollable tables */
        .stDataFrame {
            overflow-x: auto !important;
        }
        
        /* Mobile: Progress bars */
        .stProgress > div > div {
            height: 20px !important;
        }
    }
    
    /* ========================================
       SMALL PHONE STYLES (max-width: 480px)
       ======================================== */
    @media (max-width: 480px) {
        .main .block-container {
            padding: 0.25rem !important;
            border: 1px solid #1e90ff30;
        }
        
        h1 {
            font-size: 1.25rem !important;
            line-height: 1.3 !important;
        }
        
        h2 {
            font-size: 1.1rem !important;
        }
        
        h3 {
            font-size: 1rem !important;
        }
        
        .stNumberInput > div > div > input {
            padding: 0.6rem !important;
        }
        
        .stMetric [data-testid="metric-container"] > div > div {
            font-size: 1rem !important;
        }
        
        .stMetric {
            padding: 0.5rem !important;
        }
        
        /* Small phone: Even larger touch targets */
        .stButton > button {
            min-height: 56px !important;
            font-size: 1.1rem !important;
        }
        
        /* Small phone: Map sizing */
        iframe[title="streamlit_folium.st_folium"] {
            min-height: 250px !important;
            max-height: 300px !important;
        }
        
        /* Small phone: Compact spacing */
        .stColumns > div[data-testid="column"] {
            margin-bottom: 0.5rem !important;
        }
    }
    
    /* ========================================
       LANDSCAPE MOBILE STYLES
       ======================================== */
    @media (max-height: 500px) and (orientation: landscape) {
        .main .block-container {
            padding: 0.5rem !important;
        }
        
        h1 {
            font-size: 1.3rem !important;
            margin-bottom: 0.25rem !important;
        }
        
        /* Landscape: Side-by-side columns */
        .stColumns > div[data-testid="column"] {
            width: auto !important;
            flex: 1 !important;
        }
        
        /* Landscape: Reduce vertical spacing */
        .stMetric {
            padding: 0.4rem !important;
            margin-bottom: 0.25rem !important;
        }
        
        /* Landscape: Shorter map */
        iframe[title="streamlit_folium.st_folium"] {
            max-height: 250px !important;
        }
    }
    </style>
    """
    st.markdown(css, unsafe_allow_html=True)

def calculate_bmr(body_weight, height, age, gender):
    """
    Calculate Basal Metabolic Rate using Mifflin-St Jeor Equation.
    
    Args:
        body_weight (float): Weight in kg
        height (float): Height in cm
        age (int): Age in years
        gender (str): 'male' or 'female'
    
    Returns:
        float: BMR in calories per day
    """
    if gender.lower() == 'male':
        bmr = (10 * body_weight) + (6.25 * height) - (5 * age) + 5
    else:  # female
        bmr = (10 * body_weight) + (6.25 * height) - (5 * age) - 161
    
    return bmr

def get_fitness_multiplier(fitness_level):
    """
    Get fitness level multiplier for calorie calculations.
    
    Args:
        fitness_level (str): Fitness level category
    
    Returns:
        tuple: (multiplier, description)
    """
    fitness_multipliers = {
        "beginner": (1.15, "Higher energy cost due to lower efficiency"),
        "recreational": (1.10, "Slightly higher energy cost"),
        "intermediate": (1.0, "Standard energy efficiency"),
        "advanced": (0.95, "Improved efficiency reduces energy cost"),
        "elite": (0.90, "Maximum efficiency, lowest energy cost")
    }
    
    return fitness_multipliers.get(fitness_level, (1.0, "Standard energy efficiency"))

def calculate_calories_burned(body_weight_kg, distance_km, carried_weight_kg, rucking_speed_kmh, time_hours,
                            height=None, age=None, gender=None, fitness_level="intermediate", terrain_type="flat",
                            elevation_gain=None, trail_conditions=None):
    """
    Calculate calories burned during rucking using advanced metabolic equations with BMR and fitness considerations.
    
    Args:
        body_weight_kg (float): Body weight in kilograms
        distance_km (float): Distance covered in kilometers
        carried_weight_kg (float): Additional weight carried in kilograms
        rucking_speed_kmh (float): Rucking speed in km/hr
        time_hours (float): Time spent rucking in hours
        height (float, optional): Height in cm for BMR calculation
        age (int, optional): Age in years for BMR calculation
        gender (str, optional): 'male' or 'female' for BMR calculation
        fitness_level (str): Fitness level for efficiency adjustment
    
    Returns:
        dict: Detailed calorie breakdown including BMR data
    """
    # Use the provided rucking speed to determine intensity
    pace_kmh = rucking_speed_kmh
    
    # Determine base MET value based on pace
    if pace_kmh <= 3.0:
        base_met = 3.0    # Slow walk
    elif pace_kmh <= 4.0:
        base_met = 3.5    # Moderate walk
    elif pace_kmh <= 5.0:
        base_met = 4.0    # Brisk walk
    elif pace_kmh <= 6.0:
        base_met = 4.5    # Very brisk walk
    elif pace_kmh <= 7.0:
        base_met = 5.0    # Fast walk/light jog
    else:
        base_met = 6.0    # Jogging
    
    # Weight factor adjustment - additional weight increases energy expenditure
    # Research shows approximately 1.1-1.3x increase per 10% body weight carried
    weight_factor = 1.0 + (carried_weight_kg / body_weight_kg) * 0.12
    
    # Terrain/incline factor - rucking typically involves varied terrain
    # Add 10% for typical rucking conditions
    terrain_factor = 1.1
    
    # Fitness level adjustment
    fitness_multiplier, fitness_desc = get_fitness_multiplier(fitness_level)
    
    # Terrain difficulty adjustment with enhanced hills and trails support
    terrain_result = get_terrain_difficulty(terrain_type, elevation_gain, trail_conditions)
    # get_terrain_difficulty always returns 4 values: (multiplier, description, color, difficulty_factors)
    terrain_multiplier, terrain_desc, _, difficulty_factors = terrain_result
    
    # Adjusted MET value accounting for weight, terrain conditions, terrain difficulty, and fitness level
    adjusted_met = base_met * weight_factor * terrain_factor * terrain_multiplier * fitness_multiplier
    
    # Calculate base calories: MET × weight in kg × time in hours
    total_calories = adjusted_met * body_weight_kg * time_hours
    
    # BMR-based breakdown if data available
    if height and age and gender:
        bmr_daily = calculate_bmr(body_weight_kg, height, age, gender)
        bmr_hourly = bmr_daily / 24
        resting_calories = bmr_hourly * time_hours
        active_calories = total_calories - resting_calories
        
        # Determine BMR method based on gender
        bmr_method = "Mifflin-St Jeor" if gender in ["male", "female"] else "Harris-Benedict"
        
        return {
            "total_calories": total_calories,
            "active_calories": max(0, active_calories),  # Ensure non-negative
            "resting_calories": resting_calories,
            "bmr_daily": bmr_daily,
            "bmr_hourly": bmr_hourly,
            "bmr_method": bmr_method,
            "fitness_multiplier": fitness_multiplier,
            "fitness_description": fitness_desc,
            "terrain_multiplier": terrain_multiplier,
            "terrain_description": terrain_desc,
            "difficulty_factors": difficulty_factors,
            "adjusted_met": adjusted_met,
            "weight_factor": weight_factor,
            "has_bmr": True
        }
    else:
        return {
            "total_calories": total_calories,
            "active_calories": total_calories,
            "resting_calories": 0,
            "bmr_daily": None,
            "bmr_hourly": None,
            "bmr_method": None,
            "fitness_multiplier": fitness_multiplier,
            "fitness_description": fitness_desc,
            "terrain_multiplier": terrain_multiplier,
            "terrain_description": terrain_desc,
            "difficulty_factors": difficulty_factors,
            "adjusted_met": adjusted_met,
            "weight_factor": weight_factor,
            "has_bmr": False
        }

def kg_to_lbs(kg):
    """Convert kilograms to pounds"""
    return kg * 2.20462

def km_to_miles(km):
    """Convert kilometers to miles"""
    return km * 0.621371

def calculate_heart_rate_zones(age):
    """
    Calculate heart rate zones based on age.
    
    Args:
        age (int): Age in years
    
    Returns:
        dict: Heart rate zones with descriptions
    """
    max_hr = 220 - age
    
    zones = {
        "Zone 1 (50-60%)": {
            "range": f"{int(max_hr * 0.5)}-{int(max_hr * 0.6)} bpm",
            "description": "Recovery/Active Recovery",
            "intensity": "Very Light"
        },
        "Zone 2 (60-70%)": {
            "range": f"{int(max_hr * 0.6)}-{int(max_hr * 0.7)} bpm",
            "description": "Aerobic Base/Fat Burning",
            "intensity": "Light"
        },
        "Zone 3 (70-80%)": {
            "range": f"{int(max_hr * 0.7)}-{int(max_hr * 0.8)} bpm",
            "description": "Aerobic/Endurance",
            "intensity": "Moderate"
        },
        "Zone 4 (80-90%)": {
            "range": f"{int(max_hr * 0.8)}-{int(max_hr * 0.9)} bpm",
            "description": "Lactate Threshold",
            "intensity": "Hard"
        },
        "Zone 5 (90-100%)": {
            "range": f"{int(max_hr * 0.9)}-{max_hr} bpm",
            "description": "Neuromuscular Power",
            "intensity": "Maximum"
        }
    }
    
    return zones, max_hr

def apply_weather_adjustment(base_calories, temperature_c, humidity_percent):
    """
    Apply weather adjustments to calorie burn.
    
    Args:
        base_calories (float): Base calorie calculation
        temperature_c (float): Temperature in Celsius
        humidity_percent (float): Humidity percentage
    
    Returns:
        tuple: (adjusted_calories, adjustment_factor, description)
    """
    adjustment_factor = 1.0
    conditions = []
    
    # Temperature adjustments
    if temperature_c < 0:
        adjustment_factor += 0.15  # Cold weather increases energy expenditure
        conditions.append("cold weather")
    elif temperature_c > 25:
        adjustment_factor += 0.10  # Hot weather increases energy expenditure
        conditions.append("hot weather")
    elif temperature_c > 30:
        adjustment_factor += 0.20  # Very hot weather
        conditions.append("very hot weather")
    
    # Humidity adjustments
    if humidity_percent > 70:
        adjustment_factor += 0.05  # High humidity increases effort
        conditions.append("high humidity")
    elif humidity_percent > 85:
        adjustment_factor += 0.10  # Very high humidity
        conditions.append("very high humidity")
    
    # Combined extreme conditions
    if temperature_c > 30 and humidity_percent > 80:
        adjustment_factor += 0.05  # Additional for extreme heat + humidity
        conditions.append("extreme conditions")
    
    adjusted_calories = base_calories * adjustment_factor
    
    if conditions:
        description = f"Increased due to {', '.join(conditions)}"
    else:
        description = "Standard conditions"
    
    return adjusted_calories, adjustment_factor, description

def calculate_sleep_impact(rucking_time, intensity_level, time_of_day="morning"):
    """
    Calculate how rucking affects sleep quality.
    
    Args:
        rucking_time (float): Duration in hours
        intensity_level (str): Intensity level from pace
        time_of_day (str): When the ruck happens
    
    Returns:
        dict: Sleep impact analysis
    """
    sleep_score = 7.0  # Base sleep quality score out of 10
    
    # Duration impact
    if rucking_time <= 0.5:
        duration_impact = 0.5
    elif rucking_time <= 1.0:
        duration_impact = 1.0
    elif rucking_time <= 1.5:
        duration_impact = 1.2
    else:
        duration_impact = 1.0  # Diminishing returns
    
    # Intensity impact
    intensity_multiplier = {
        "Easy Pace": 0.8,
        "Moderate Pace": 1.0,
        "Brisk Pace": 1.2,
        "Fast Pace": 1.4,
        "Very Fast Pace": 1.3,  # Too intense can hurt sleep
        "Jogging Pace": 1.2
    }.get(intensity_level.split(" ")[1] + " " + intensity_level.split(" ")[2], 1.0)
    
    # Time of day impact
    time_multiplier = {
        "morning": 1.2,    # Morning exercise improves sleep
        "afternoon": 1.0,   # Neutral
        "evening": 0.7      # Evening exercise can disrupt sleep
    }.get(time_of_day, 1.0)
    
    # Calculate final sleep score
    sleep_score += (duration_impact * intensity_multiplier * time_multiplier - 1.0)
    sleep_score = max(1.0, min(10.0, sleep_score))  # Clamp between 1-10
    
    # Generate recommendations
    recommendations = []
    
    if sleep_score >= 8.0:
        sleep_quality = "Excellent sleep enhancement expected"
        recommendations = [
            "Perfect timing and intensity for sleep quality",
            "Continue this routine for optimal rest",
            "You should feel well-rested tomorrow"
        ]
    elif sleep_score >= 7.0:
        sleep_quality = "Good sleep quality expected"
        recommendations = [
            "Should improve sleep onset and depth",
            "Great for establishing healthy sleep patterns",
            "May help with stress reduction"
        ]
    elif sleep_score >= 6.0:
        sleep_quality = "Moderate sleep improvement"
        recommendations = [
            "Some sleep benefits expected",
            "Consider adjusting intensity or timing",
            "Stay hydrated for better recovery"
        ]
    else:
        sleep_quality = "Potential sleep disruption"
        recommendations = [
            "High intensity may affect sleep onset",
            "Consider morning sessions instead",
            "Allow 3+ hours before bedtime if evening"
        ]
    
    return {
        "score": sleep_score,
        "quality": sleep_quality,
        "recommendations": recommendations,
        "factors": {
            "duration": f"{duration_impact:.1f}x",
            "intensity": f"{intensity_multiplier:.1f}x",
            "timing": f"{time_multiplier:.1f}x"
        }
    }

def get_location_from_ip():
    """
    Get approximate location using multiple IP geolocation services with fallback.
    
    Returns:
        str: Location string (city, state/country) or None if failed
    """
    # List of free IP geolocation APIs to try
    services = [
        {
            "url": "http://ip-api.com/json/",
            "parser": lambda data: f"{data.get('city', '')}, {data.get('regionName', '')}, {data.get('country', '')}" 
                     if data.get("status") == "success" and data.get('city') else None
        },
        {
            "url": "https://ipapi.co/json/",
            "parser": lambda data: f"{data.get('city', '')}, {data.get('region', '')}, {data.get('country_name', '')}" 
                     if data.get('city') and 'error' not in data else None
        },
        {
            "url": "https://ipinfo.io/json",
            "parser": lambda data: f"{data.get('city', '')}, {data.get('region', '')}, {data.get('country', '')}" 
                     if data.get('city') and 'error' not in data else None
        }
    ]
    
    for service in services:
        try:
            response = requests.get(service["url"], timeout=5)
            if response.status_code == 200:
                data = response.json()
                location = service["parser"](data)
                if location and location.count(',') >= 1:  # Ensure we have city and region/country
                    # Clean up the location string
                    parts = [part.strip() for part in location.split(',') if part.strip()]
                    if len(parts) >= 2:
                        return ', '.join(parts[:3])  # Take up to 3 parts (city, state, country)
        except Exception as e:
            print(f"Service {service['url']} error: {e}")
            continue
    
    return None

def get_coordinates_from_location(location_name):
    """
    Get latitude and longitude from location name using geocoding.
    
    Args:
        location_name (str): City name or address
    
    Returns:
        tuple: (latitude, longitude) or (None, None) if not found
    """
    try:
        geolocator = Nominatim(user_agent="rucking_calorie_calculator")
        location = geolocator.geocode(location_name)
        if location:
            # Safely extract coordinates with proper error handling
            try:
                lat = getattr(location, 'latitude', None)
                lon = getattr(location, 'longitude', None)
                if lat is not None and lon is not None:
                    return lat, lon
                else:
                    return None, None
            except Exception:
                # If accessing attributes fails, return None
                return None, None
        else:
            return None, None
    except Exception as e:
        st.error(f"Error getting location coordinates: {e}")
        return None, None

def get_weather_data_openweather(lat, lon, api_key):
    """
    Get current weather and forecast from OpenWeatherMap API.
    
    Args:
        lat (float): Latitude
        lon (float): Longitude  
        api_key (str): OpenWeatherMap API key
    
    Returns:
        dict: Weather data or None if failed
    """
    try:
        # Current weather
        current_url = f"http://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={api_key}&units=metric"
        current_response = requests.get(current_url, timeout=10)
        
        # 5-day forecast  
        forecast_url = f"http://api.openweathermap.org/data/2.5/forecast?lat={lat}&lon={lon}&appid={api_key}&units=metric"
        forecast_response = requests.get(forecast_url, timeout=10)
        
        if current_response.status_code == 200 and forecast_response.status_code == 200:
            current_data = current_response.json()
            forecast_data = forecast_response.json()
            
            # Get tomorrow's forecast (first forecast entry for next day)
            tomorrow_forecast = forecast_data['list'][8]  # Roughly 24 hours ahead
            
            return {
                "current": {
                    "temperature": current_data['main']['temp'],
                    "humidity": current_data['main']['humidity'],
                    "conditions": current_data['weather'][0]['description'].title(),
                    "wind_speed": current_data['wind']['speed'] * 3.6,  # Convert m/s to km/h
                    "location": current_data['name']
                },
                "tomorrow": {
                    "temperature": tomorrow_forecast['main']['temp'],
                    "humidity": tomorrow_forecast['main']['humidity'],
                    "conditions": tomorrow_forecast['weather'][0]['description'].title(),
                    "wind_speed": tomorrow_forecast['wind']['speed'] * 3.6,
                    "precipitation_chance": tomorrow_forecast.get('pop', 0) * 100
                }
            }
        else:
            return None
    except Exception as e:
        st.error(f"Error fetching weather data: {e}")
        return None

def get_weather_recommendation(temp, humidity, conditions):
    """
    Generate rucking recommendation based on weather conditions.
    
    Args:
        temp (float): Temperature in Celsius
        humidity (float): Humidity percentage  
        conditions (str): Weather conditions
    
    Returns:
        str: Recommendation text
    """
    recommendations = []
    
    if temp < 0:
        recommendations.append("Cold weather - dress in layers and warm up gradually")
    elif temp > 30:
        recommendations.append("Very hot - start early, bring extra water")
    elif temp > 25:
        recommendations.append("Hot weather - stay hydrated and take breaks")
    else:
        recommendations.append("Good temperature for rucking")
    
    if humidity > 85:
        recommendations.append("Very humid - expect increased fatigue")
    elif humidity > 70:
        recommendations.append("High humidity - pace yourself")
    
    if "rain" in conditions.lower():
        recommendations.append("Rain expected - waterproof gear recommended")
    elif "snow" in conditions.lower():
        recommendations.append("Snow conditions - use proper footwear")
    
    return " • ".join(recommendations)

def get_terrain_difficulty(terrain_type, elevation_gain=None, trail_conditions=None):
    """
    Get enhanced terrain difficulty multiplier with hills and trails adjustments.
    
    Args:
        terrain_type (str): Base terrain type
        elevation_gain (float, optional): Elevation gain in meters per km
        trail_conditions (str, optional): Trail condition details
    
    Returns:
        tuple: (multiplier, description, color, detailed_breakdown)
    """
    # Base terrain multipliers
    base_terrain_data = {
        "flat": (1.0, "Flat terrain", "#90EE90"),
        "rolling_hills": (1.15, "Rolling hills", "#FFA500"),
        "hilly": (1.3, "Hilly terrain", "#FF6347"),
        "mountainous": (1.5, "Mountainous", "#8B0000"),
        "urban": (1.05, "Urban environment", "#87CEEB"),
        "trails": (1.2, "Trail paths", "#8FBC8F"),
        "beach_sand": (1.4, "Beach/Sand", "#F4A460")
    }
    
    base_multiplier, base_desc, color = base_terrain_data.get(terrain_type, (1.0, "Unknown terrain", "#808080"))
    
    # Enhanced difficulty calculations
    total_multiplier = base_multiplier
    difficulty_factors = []
    
    # Elevation-based adjustments
    if elevation_gain is not None and elevation_gain > 0:
        # Progressive elevation difficulty: +2% per 10m elevation gain per km
        elevation_factor = 1.0 + (elevation_gain / 10) * 0.02
        total_multiplier *= elevation_factor
        difficulty_factors.append(f"Elevation: +{((elevation_factor-1)*100):.0f}% ({elevation_gain}m/km)")
    
    # Trail condition adjustments
    if trail_conditions and terrain_type == "trails":
        trail_adjustments = {
            "technical": 1.3,    # Rocky, root-covered, requires constant attention
            "muddy": 1.2,        # Wet, slippery conditions
            "overgrown": 1.15,   # Dense vegetation, limited visibility
            "well_maintained": 1.0,  # Clear, well-marked trails
            "switchbacks": 1.25,     # Steep switchback trails
            "creek_crossings": 1.2   # Multiple water crossings
        }
        
        if trail_conditions in trail_adjustments:
            trail_factor = trail_adjustments[trail_conditions]
            total_multiplier *= trail_factor
            difficulty_factors.append(f"Trail: +{((trail_factor-1)*100):.0f}% ({trail_conditions.replace('_', ' ')})")
    
    # Hills-specific adjustments for rolling_hills and hilly terrain
    if terrain_type in ["rolling_hills", "hilly"]:
        # Add gradient-specific multipliers
        if elevation_gain is not None:
            if terrain_type == "rolling_hills" and elevation_gain > 30:
                # Steeper than typical rolling hills
                steep_factor = 1.1
                total_multiplier *= steep_factor
                difficulty_factors.append(f"Steep hills: +{((steep_factor-1)*100):.0f}%")
            elif terrain_type == "hilly" and elevation_gain > 80:
                # Very steep hilly terrain
                very_steep_factor = 1.15
                total_multiplier *= very_steep_factor
                difficulty_factors.append(f"Very steep: +{((very_steep_factor-1)*100):.0f}%")
    
    # Generate detailed description
    if difficulty_factors:
        detailed_desc = f"{base_desc}: {', '.join(difficulty_factors)}"
    else:
        detailed_desc = f"{base_desc}: Standard difficulty"
    
    # Calculate total percentage increase
    total_increase = (total_multiplier - 1.0) * 100
    if total_increase > 0:
        final_desc = f"{detailed_desc} (Total: +{total_increase:.0f}%)"
    else:
        final_desc = f"{detailed_desc} (Standard calorie burn)"
    
    return total_multiplier, final_desc, color, difficulty_factors

def create_interactive_map(location_name, lat=None, lon=None):
    """
    Create an interactive map with terrain overlay for route planning.
    
    Args:
        location_name (str): Name of the location
        lat (float): Latitude 
        lon (float): Longitude
    
    Returns:
        folium.Map: Interactive map object
    """
    # Default to Tampa if no coordinates provided
    if lat is None or lon is None:
        lat, lon = 27.9478, -82.4584  # Tampa coordinates
    
    # Create base map
    m = folium.Map(
        location=[lat, lon],
        zoom_start=12,
        tiles='OpenStreetMap'
    )
    
    # Add terrain layer
    terrain = folium.TileLayer(
        tiles='https://server.arcgisonline.com/ArcGIS/rest/services/World_Terrain_Base/MapServer/tile/{z}/{y}/{x}',
        attr='Esri',
        name='Terrain',
        overlay=False,
        control=True
    )
    terrain.add_to(m)
    
    # Add satellite layer
    satellite = folium.TileLayer(
        tiles='https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}',
        attr='Esri',
        name='Satellite',
        overlay=False,
        control=True
    )
    satellite.add_to(m)
    
    # Add topographic layer
    topo = folium.TileLayer(
        tiles='https://server.arcgisonline.com/ArcGIS/rest/services/World_Topo_Map/MapServer/tile/{z}/{y}/{x}',
        attr='Esri',
        name='Topographic',
        overlay=False,
        control=True
    )
    topo.add_to(m)
    
    # Add location marker
    folium.Marker(
        [lat, lon],
        popup=f"<b>{location_name}</b><br>Rucking Location",
        tooltip=f"Click to view {location_name}",
        icon=folium.Icon(color='red', icon='info-sign')
    ).add_to(m)
    
    # Add common rucking distances as circles
    distances = [1, 2.5, 5, 10]  # km
    colors = ['green', 'yellow', 'orange', 'red']
    
    for dist, color in zip(distances, colors):
        folium.Circle(
            location=[lat, lon],
            radius=dist * 1000,  # Convert km to meters
            popup=f"{dist} km radius",
            color=color,
            weight=2,
            fill=False
        ).add_to(m)
    
    # Add terrain difficulty zones (example areas around Tampa)
    if "Tampa" in location_name:
        # Downtown Tampa - Urban
        folium.CircleMarker(
            location=[27.9506, -82.4572],
            radius=8,
            popup="<b>Downtown Tampa</b><br>Urban terrain<br>+5% difficulty",
            color="blue",
            fillColor="#87CEEB",
            fillOpacity=0.3
        ).add_to(m)
        
        # Bayshore Boulevard - Flat
        folium.CircleMarker(
            location=[27.9361, -82.4668],
            radius=8,
            popup="<b>Bayshore Boulevard</b><br>Flat terrain<br>Standard difficulty",
            color="green",
            fillColor="#90EE90",
            fillOpacity=0.3
        ).add_to(m)
        
        # Hyde Park - Rolling hills
        folium.CircleMarker(
            location=[27.9369, -82.4542],
            radius=8,
            popup="<b>Hyde Park</b><br>Rolling hills<br>+15% difficulty",
            color="orange",
            fillColor="#FFA500",
            fillOpacity=0.3
        ).add_to(m)
    
    # Add layer control
    folium.LayerControl().add_to(m)
    
    # Add draw plugin for route planning
    from folium.plugins import Draw
    draw = Draw(
        draw_options={
            'polyline': True,
            'polygon': False,
            'circle': False,
            'rectangle': False,
            'marker': True,
            'circlemarker': False,
        },
        edit_options={'edit': True}
    )
    draw.add_to(m)
    
    return m

def analyze_route_elevation(start_lat, start_lon, end_lat, end_lon):
    """
    Analyze elevation changes along a route (simplified implementation).
    
    Args:
        start_lat, start_lon: Starting coordinates
        end_lat, end_lon: Ending coordinates
    
    Returns:
        dict: Route analysis data
    """
    # Calculate distance
    from math import radians, cos, sin, asin, sqrt
    
    def haversine(lon1, lat1, lon2, lat2):
        # Convert decimal degrees to radians
        lon1, lat1, lon2, lat2 = map(radians, [lon1, lat1, lon2, lat2])
        
        # Haversine formula
        dlon = lon2 - lon1
        dlat = lat2 - lat1
        a = sin(dlat/2)**2 + cos(lat1) * cos(lat2) * sin(dlon/2)**2
        c = 2 * asin(sqrt(a))
        r = 6371  # Radius of earth in kilometers
        return c * r
    
    distance = haversine(start_lon, start_lat, end_lon, end_lat)
    
    # Simplified elevation estimate (would normally use elevation API)
    # For Tampa area, assume relatively flat with some rolling areas
    elevation_gain = distance * 10  # Rough estimate: 10m elevation gain per km
    
    # Determine terrain difficulty
    if elevation_gain < 20:
        terrain = "flat"
    elif elevation_gain < 50:
        terrain = "rolling_hills"
    elif elevation_gain < 100:
        terrain = "hilly"
    else:
        terrain = "mountainous"
    
    difficulty_multiplier, description, _, _ = get_terrain_difficulty(terrain)
    
    return {
        "distance_km": round(distance, 2),
        "elevation_gain_m": round(elevation_gain, 0),
        "terrain_type": terrain,
        "difficulty_multiplier": difficulty_multiplier,
        "description": description
    }

def get_weather_forecast(location=None, api_key=None):
    """
    Get weather forecast for location.
    
    Args:
        location (str): Location name
        api_key (str): Weather API key
    
    Returns:
        dict: Weather forecast data
    """
    # Check if we have API key and location
    if not api_key or not location:
        # Return demonstration data
        return {
            "source": "demo",
            "temperature": 22,
            "humidity": 65,
            "conditions": "Partly Cloudy",
            "wind_speed": 8,
            "precipitation_chance": 20,
            "recommendation": "Demo data - provide API key and location for real weather"
        }
    
    # Get coordinates from location
    lat, lon = get_coordinates_from_location(location)
    if not lat or not lon:
        st.error(f"Could not find location: {location}")
        return None
    
    # Get weather data
    weather_data = get_weather_data_openweather(lat, lon, api_key)
    if not weather_data:
        return None
    
    # Format for return
    current = weather_data["current"]
    tomorrow = weather_data["tomorrow"]
    
    recommendation = get_weather_recommendation(
        tomorrow["temperature"], 
        tomorrow["humidity"], 
        tomorrow["conditions"]
    )
    
    return {
        "source": "openweathermap",
        "location_name": current["location"],
        "current": current,
        "temperature": tomorrow["temperature"],
        "humidity": tomorrow["humidity"], 
        "conditions": tomorrow["conditions"],
        "wind_speed": tomorrow["wind_speed"],
        "precipitation_chance": tomorrow["precipitation_chance"],
        "recommendation": recommendation
    }

def calculate_hydration_needs(duration_hours, temperature_c, humidity_percent, body_weight_kg, carried_weight_kg):
    """
    Calculate hydration needs based on activity parameters.
    
    Returns:
        dict: Hydration recommendations
    """
    base_water_ml = 500  # Base water per hour for moderate activity
    
    # Adjust for duration
    water_per_hour = base_water_ml
    
    # Temperature adjustments
    if temperature_c > 30:
        water_per_hour *= 1.5
        temp_note = "Very hot - increase water intake significantly"
    elif temperature_c > 25:
        water_per_hour *= 1.3
        temp_note = "Hot conditions - drink more frequently"
    elif temperature_c > 20:
        water_per_hour *= 1.1
        temp_note = "Warm conditions - stay hydrated"
    elif temperature_c < 5:
        water_per_hour *= 0.9
        temp_note = "Cold weather - still need hydration despite less sweating"
    else:
        temp_note = "Moderate temperature - standard hydration"
    
    # Humidity adjustments
    if humidity_percent > 80:
        water_per_hour *= 1.2
        humidity_note = "High humidity - increased sweating"
    elif humidity_percent > 60:
        water_per_hour *= 1.1
        humidity_note = "Moderate humidity"
    else:
        humidity_note = "Low humidity - watch for dehydration"
    
    # Weight load adjustment
    load_ratio = carried_weight_kg / body_weight_kg
    if load_ratio > 0.2:
        water_per_hour *= 1.15
    
    total_water_ml = water_per_hour * duration_hours
    
    # Electrolyte recommendations
    electrolytes = []
    if duration_hours > 1:
        electrolytes.append("Consider electrolyte drink or tablets")
    if duration_hours > 2:
        electrolytes.append("Sodium replacement recommended (300-600mg/hour)")
        electrolytes.append("Potassium-rich snack helpful (banana, dates)")
    if temperature_c > 25 and duration_hours > 1.5:
        electrolytes.append("Increase sodium intake - higher sweat rate")
    
    # Timing recommendations
    timing = []
    timing.append(f"Pre-ruck: 400-500ml water 2 hours before")
    timing.append(f"During: ~{int(water_per_hour)}ml per hour")
    timing.append(f"Post-ruck: 500-750ml within 30 minutes")
    
    return {
        "total_water_ml": int(total_water_ml),
        "water_per_hour_ml": int(water_per_hour),
        "temperature_note": temp_note,
        "humidity_note": humidity_note,
        "electrolyte_recommendations": electrolytes,
        "timing_recommendations": timing
    }

def calculate_goal_progress(current_calories, current_distance, current_load, weekly_calorie_target, monthly_distance_target):
    """
    Calculate progress toward fitness goals.
    
    Returns:
        dict: Goal progress data
    """
    calorie_progress = (current_calories / weekly_calorie_target * 100) if weekly_calorie_target > 0 else 0
    distance_progress = (current_distance / monthly_distance_target * 100) if monthly_distance_target > 0 else 0
    
    # Load progression recommendations
    load_recommendations = []
    if current_load < 5:
        load_recommendations.append("Start with 5-8kg to build base fitness")
        next_load = 5
    elif current_load < 10:
        load_recommendations.append("Good starting weight - focus on form and endurance")
        next_load = current_load + 2
    elif current_load < 15:
        load_recommendations.append("Intermediate load - consider adding 1-2kg every 2 weeks")
        next_load = current_load + 2
    elif current_load < 20:
        load_recommendations.append("Advanced load - increase gradually (1kg every 2-3 weeks)")
        next_load = current_load + 1
    else:
        load_recommendations.append("Heavy load - maintain for endurance or reduce for speed work")
        next_load = current_load
    
    # Safety check
    if next_load > 25:
        load_recommendations.append("Consider staying at current load for joint health")
    
    return {
        "calorie_progress_percent": min(100, calorie_progress),
        "distance_progress_percent": min(100, distance_progress),
        "load_recommendations": load_recommendations,
        "suggested_next_load": next_load,
        "calories_remaining": max(0, weekly_calorie_target - current_calories),
        "distance_remaining": max(0, monthly_distance_target - current_distance)
    }

def generate_workout_summary(data):
    """
    Generate a text summary of the workout for export.
    
    Returns:
        str: Formatted workout summary
    """
    summary = f"""
=== NS Morning Ruck Workout Summary ===
Date: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M')}

--- Activity Details ---
Distance: {data.get('distance', 0):.1f} km ({data.get('distance', 0) * 0.621371:.1f} miles)
Duration: {data.get('duration', 0):.1f} hours ({data.get('duration', 0) * 60:.0f} minutes)
Speed: {data.get('speed', 0):.1f} km/h
Body Weight: {data.get('body_weight', 0):.1f} kg
Pack Weight: {data.get('carried_weight', 0):.1f} kg

--- Calorie Results ---
Total Calories: {data.get('total_calories', 0):.0f} kcal
Active Calories: {data.get('active_calories', 0):.0f} kcal
Calories per Hour: {data.get('calories_per_hour', 0):.0f} kcal/hr

--- Conditions ---
Terrain: {data.get('terrain', 'flat')}
Temperature: {data.get('temperature', 22)}°C
Humidity: {data.get('humidity', 65)}%

--- Hydration ---
Recommended Water: {data.get('water_ml', 0):.0f} ml
Electrolytes Needed: {'Yes' if data.get('duration', 0) > 1 else 'No'}

=== End of Summary ===
"""
    return summary

def generate_csv_data(data):
    """
    Generate CSV format data for export.
    
    Returns:
        str: CSV formatted data
    """
    csv_header = "date,distance_km,duration_hours,speed_kmh,body_weight_kg,pack_weight_kg,total_calories,active_calories,terrain,temperature_c,humidity_percent\n"
    csv_row = f"{datetime.datetime.now().strftime('%Y-%m-%d')},{data.get('distance', 0):.2f},{data.get('duration', 0):.2f},{data.get('speed', 0):.1f},{data.get('body_weight', 0):.1f},{data.get('carried_weight', 0):.1f},{data.get('total_calories', 0):.0f},{data.get('active_calories', 0):.0f},{data.get('terrain', 'flat')},{data.get('temperature', 22)},{data.get('humidity', 65)}\n"
    return csv_header + csv_row

def validate_inputs(body_weight, distance, carried_weight, time_hours):
    """
    Validate user inputs for reasonable ranges.
    
    Returns:
        tuple: (is_valid, error_message)
    """
    if body_weight <= 0 or body_weight > 300:
        return False, "Body weight must be between 1-300 kg"
    
    if distance <= 0 or distance > 100:
        return False, "Distance must be between 0.1-100 km"
    
    if carried_weight < 0 or carried_weight > 100:
        return False, "Carried weight must be between 0-100 kg"
    
    if time_hours <= 0 or time_hours > 10:
        return False, "Time must be between 0.1-10 hours"
    
    # Check if carried weight is more than 50% of body weight (safety concern)
    if carried_weight > (body_weight * 0.5):
        return False, "Carried weight should not exceed 50% of body weight for safety"
    
    return True, ""

def main():
    # Load custom CSS for background
    load_css()
    
    # Display settings sidebar
    with st.sidebar:
        st.markdown("### ⚙️ Display Settings")
        
        # View mode indicator (auto-detected based on screen size via CSS)
        st.markdown("""
        <div class="mode-indicator-desktop" style="background: linear-gradient(135deg, #1e90ff, #0077be); 
                    padding: 0.75rem 1rem; border-radius: 8px; text-align: center; margin-bottom: 1rem;">
            <span style="color: white; font-weight: 600;">🖥️ Desktop Mode</span>
            <p style="color: #E0F7FA; font-size: 0.8rem; margin: 0.25rem 0 0 0;">Full layout with side-by-side sections</p>
        </div>
        <div class="mode-indicator-mobile" style="background: linear-gradient(135deg, #00BCD4, #0097A7); 
                    padding: 0.75rem 1rem; border-radius: 8px; text-align: center; margin-bottom: 1rem;">
            <span style="color: white; font-weight: 600;">📱 Mobile Mode</span>
            <p style="color: #E0F7FA; font-size: 0.8rem; margin: 0.25rem 0 0 0;">Touch-friendly stacked layout</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        # Compact mode toggle for mobile
        compact_mode = st.toggle(
            "📐 Compact Mode",
            value=False,
            help="Reduce spacing and show more content at once - great for mobile"
        )
        
        if compact_mode:
            st.markdown("""
            <style>
            .main .block-container {
                padding: 0.25rem !important;
            }
            h1 { font-size: 1.2rem !important; margin-bottom: 0.25rem !important; }
            h2 { font-size: 1rem !important; margin-bottom: 0.25rem !important; }
            h3 { font-size: 0.9rem !important; margin-bottom: 0.2rem !important; }
            .stMetric { padding: 0.4rem !important; margin-bottom: 0.25rem !important; }
            .element-container { margin-bottom: 0.25rem !important; }
            .stColumns > div[data-testid="column"] { margin-bottom: 0.25rem !important; }
            .streamlit-expanderHeader { padding: 0.5rem !important; font-size: 0.9rem !important; }
            </style>
            """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        # Pre-dawn mode toggle
        dark_mode = st.toggle(
            "🌙 Pre-Dawn Mode",
            value=False,
            help="Extra dark theme for early morning ruck planning - easier on the eyes"
        )
        
        if dark_mode:
            st.markdown("""
            <style>
            .stApp {
                background: linear-gradient(135deg, #050810 0%, #0a0f1a 50%, #050810 100%) !important;
            }
            .main .block-container {
                background: rgba(5, 8, 16, 0.98) !important;
                border: 1px solid #1e90ff10 !important;
            }
            h1, h2, h3 { 
                color: #87CEEB !important;
                text-shadow: none !important;
            }
            p, div, span, .stMarkdown {
                color: #B0C4DE !important;
            }
            .stMetric {
                background: rgba(5, 10, 20, 0.95) !important;
            }
            </style>
            """, unsafe_allow_html=True)
            st.success("Pre-dawn mode active - reduced brightness")
        
        st.markdown("---")
        st.caption("💡 The app automatically adjusts layout for your screen size")
    
    # Enhanced title with modern styling - Ocean Blue Water Theme
    st.markdown("""
    <div style='text-align: center; margin-bottom: 2rem;'>
        <h1 style='font-size: 3rem; background: linear-gradient(135deg, #1e90ff, #4FC3F7); -webkit-background-clip: text; -webkit-text-fill-color: transparent; margin-bottom: 0.5rem;'>
            🌊 NS Morning Ruck Calorie Counter
        </h1>
        <p style='font-size: 1.2rem; color: #87CEEB; margin-bottom: 1rem; font-style: italic;'>
            Best way to begin the day! Approx 5 km, approx 1 hr on foot. No one fails, everyone wins.
        </p>
        <div style='background: rgba(13, 33, 55, 0.8); padding: 1.5rem; border-radius: 12px; border: 1px solid rgba(30, 144, 255, 0.3); margin: 1rem auto; max-width: 600px;'>
            <p style='color: #4FC3F7; font-weight: 600; margin-bottom: 0.5rem;'>Meet @ gym</p>
            <p style='color: #E0F7FA; margin-bottom: 1rem;'>Bring: backpack, towel, outdoor shoes</p>
            <div style='display: flex; justify-content: center; gap: 2rem; flex-wrap: wrap;'>
                <span style='color: #00BCD4;'>✓ Optimal zone two cardio</span>
                <span style='color: #00BCD4;'>✓ Vital morning sunlight</span>
            </div>
        </div>
        <div style='width: 100px; height: 3px; background: linear-gradient(135deg, #1e90ff, #4FC3F7); margin: 1rem auto; border-radius: 2px;'></div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("---")
    st.markdown("Estimate calories burned during rucking based on your body weight, distance covered, and weight carried.")
    
    # Responsive layout - single column on mobile, two columns on desktop
    # Two-column wide layout for desktop
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown("""
        <div style='background: linear-gradient(135deg, rgba(30, 144, 255, 0.1), rgba(79, 195, 247, 0.05)); 
                    padding: 1rem; border-radius: 12px; border-left: 4px solid #1e90ff; margin: 1.5rem 0;'>
            <h2 style='margin: 0; color: #4FC3F7; font-size: 1.5rem;'>📊 Input Parameters</h2>
            <p style='margin: 0.5rem 0 0 0; color: #87CEEB; font-size: 0.9rem;'>Enter your personal details and activity parameters</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Input fields
        body_weight = st.number_input(
            "Your Body Weight (kg)",
            min_value=0.1,
            max_value=300.0,
            value=70.0,
            step=0.1,
            help="Enter your body weight in kilograms"
        )
        
        distance = st.number_input(
            "Distance Covered (km)",
            min_value=0.1,
            max_value=100.0,
            value=5.0,
            step=0.1,
            help="Enter the distance you plan to walk/have walked"
        )
        
        carried_weight = st.number_input(
            "Additional Weight Carried (kg)",
            min_value=0.0,
            max_value=100.0,
            value=10.0,
            step=0.1,
            help="Enter the weight of your pack and gear"
        )
        
        rucking_speed = st.number_input(
            "Rucking Speed (km/hr)",
            min_value=1.0,
            max_value=15.0,
            value=5.0,
            step=0.1,
            help="Enter your walking/rucking speed in kilometers per hour"
        )
        
        rucking_time = st.number_input(
            "Rucking Time (hours)",
            min_value=0.1,
            max_value=10.0,
            value=1.0,
            step=0.1,
            help="Enter the time spent rucking in hours"
        )
        
        # New advanced inputs
        st.markdown("""
        <div style='background: linear-gradient(135deg, rgba(30, 144, 255, 0.1), rgba(79, 195, 247, 0.05)); 
                    padding: 1rem; border-radius: 12px; border-left: 4px solid #1e90ff; margin: 1.5rem 0;'>
            <h2 style='margin: 0; color: #4FC3F7; font-size: 1.5rem;'>⚙️ Advanced Settings</h2>
            <p style='margin: 0.5rem 0 0 0; color: #87CEEB; font-size: 0.9rem;'>Fine-tune your calculations with additional parameters</p>
        </div>
        """, unsafe_allow_html=True)
        
        col_adv1, col_adv2 = st.columns(2)
        
        with col_adv1:
            age = st.number_input(
                "Your Age (years)",
                min_value=15,
                max_value=80,
                value=30,
                step=1,
                help="Used to calculate heart rate zones"
            )
            
            # Use weather data if available, otherwise default values
            temp_default = 22
            if 'weather_temperature' in st.session_state:
                temp_default = st.session_state.weather_temperature
                
            temperature = st.number_input(
                "Temperature (°C)",
                min_value=-20,
                max_value=50,
                value=temp_default,
                step=1,
                help="Auto-populated from weather data when available"
            )
        
        with col_adv2:
            # Use weather data if available, otherwise default values
            humidity_default = 65
            if 'weather_humidity' in st.session_state:
                humidity_default = st.session_state.weather_humidity
                
            humidity = st.number_input(
                "Humidity (%)",
                min_value=0,
                max_value=100,
                value=humidity_default,
                step=5,
                help="Auto-populated from weather data when available"
            )
            
            # Auto-detect time of day based on current time
            time_default_index = 0  # morning
            if 'weather_time_of_day' in st.session_state:
                time_options = ["morning", "afternoon", "evening"]
                if st.session_state.weather_time_of_day in time_options:
                    time_default_index = time_options.index(st.session_state.weather_time_of_day)
            
            time_of_day = st.selectbox(
                "Time of Day",
                options=["morning", "afternoon", "evening"],
                index=time_default_index,
                help="Auto-detected based on current time when possible"
            )
        
        # Terrain Selection Section
        st.markdown("""
        <div style='background: linear-gradient(135deg, rgba(30, 144, 255, 0.1), rgba(79, 195, 247, 0.05)); 
                    padding: 1rem; border-radius: 12px; border-left: 4px solid #1e90ff; margin: 1.5rem 0;'>
            <h2 style='margin: 0; color: #4FC3F7; font-size: 1.5rem;'>🗺️ Terrain & Route Planning</h2>
            <p style='margin: 0.5rem 0 0 0; color: #B0B0B0; font-size: 0.9rem;'>Choose terrain difficulty and plan your route</p>
        </div>
        """, unsafe_allow_html=True)
        
        col_terrain1, col_terrain2 = st.columns(2)
        
        with col_terrain1:
            terrain_type = st.selectbox(
                "Terrain Type",
                options=["flat", "rolling_hills", "hilly", "mountainous", "urban", "trails", "beach_sand"],
                index=0,
                help="Select the type of terrain for your rucking route"
            )
            
            # Enhanced terrain difficulty inputs
            elevation_gain = None
            trail_conditions = None
            
            # Elevation gain input for hilly terrain
            if terrain_type in ["rolling_hills", "hilly", "mountainous"]:
                elevation_gain = st.number_input(
                    "Elevation Gain (m/km)",
                    min_value=0.0,
                    max_value=200.0,
                    value=20.0 if terrain_type == "rolling_hills" else 50.0 if terrain_type == "hilly" else 100.0,
                    step=5.0,
                    help="Average elevation gain per kilometer - affects calorie burn significantly"
                )
            
            # Trail conditions for trail terrain
            if terrain_type == "trails":
                trail_conditions = st.selectbox(
                    "Trail Conditions",
                    options=["well_maintained", "technical", "muddy", "overgrown", "switchbacks", "creek_crossings"],
                    index=0,
                    help="Specific trail conditions that affect difficulty"
                )
            
            # Show enhanced terrain impact
            terrain_result = get_terrain_difficulty(terrain_type, elevation_gain, trail_conditions)
            # get_terrain_difficulty always returns 4 values: (multiplier, description, color, difficulty_factors)
            terrain_multiplier, terrain_desc, terrain_color, difficulty_factors = terrain_result
                
            terrain_impact = (terrain_multiplier - 1.0) * 100
            if terrain_impact > 0:
                st.success(f"⛰️ **{terrain_type.replace('_', ' ').title()}:** +{terrain_impact:.0f}% more calories")
            else:
                st.info(f"🏞️ **{terrain_type.replace('_', ' ').title()}:** Standard calorie burn")
            
            # Show difficulty breakdown if available
            if difficulty_factors:
                st.markdown("**Difficulty Breakdown:**")
                for factor in difficulty_factors:
                    st.caption(f"• {factor}")
            else:
                st.caption(terrain_desc)
        
        with col_terrain2:
            show_map = st.checkbox(
                "Show Interactive Map",
                value=True,
                help="Display interactive map with terrain overlay and route planning tools"
            )
            
            if show_map:
                st.info("🗺️ Map will appear below with terrain layers and distance circles")
            
            st.markdown("**Enhanced Terrain Features:**")
            if terrain_type in ["rolling_hills", "hilly", "mountainous"]:
                st.info("📈 **Elevation tracking enabled** - Specify elevation gain for precise calorie calculations")
            elif terrain_type == "trails":
                st.info("🌲 **Trail conditions enabled** - Choose specific trail difficulty factors")
            else:
                st.info("🗺️ **Standard terrain** - Base difficulty multiplier applied")
            
            with st.expander("📋 Terrain Guide"):
                st.markdown("""
                **Base Terrain Types:**
                • **Flat:** Roads, tracks, paved paths
                • **Rolling Hills:** Gentle slopes, moderate inclines  
                • **Hilly:** Steep inclines, significant elevation changes
                • **Mountainous:** Very steep climbs, mountain trails
                • **Urban:** City streets, stops/starts, traffic
                • **Trails:** Forest paths, uneven surfaces
                • **Beach/Sand:** Soft, unstable surfaces
                
                **Enhanced Features:**
                • **Elevation Gain:** +2% per 10m elevation/km
                • **Trail Conditions:** Technical, muddy, overgrown, etc.
                • **Hills Analysis:** Extra difficulty for steep gradients
                """)
    
    # Start of second column layout
    with col2:
        # BMR and Fitness Level Section
        st.markdown("""
        <div style='background: linear-gradient(135deg, rgba(30, 144, 255, 0.1), rgba(79, 195, 247, 0.05)); 
                    padding: 1rem; border-radius: 12px; border-left: 4px solid #1e90ff; margin: 1.5rem 0;'>
            <h2 style='margin: 0; color: #4FC3F7; font-size: 1.5rem;'>🏃 Personal Fitness Profile</h2>
            <p style='margin: 0.5rem 0 0 0; color: #B0B0B0; font-size: 0.9rem;'>Optional: Enhanced BMR calculations and heart rate zones</p>
        </div>
        """, unsafe_allow_html=True)
        
        col_profile1, col_profile2 = st.columns(2)
        
        with col_profile1:
            height = st.number_input(
                "Height (cm)",
                min_value=120,
                max_value=220,
                value=175,
                step=1,
                help="Used for BMR calculation and more accurate calorie estimates"
            )
            
            gender = st.selectbox(
                "Gender",
                options=["male", "female"],
                index=0,
                help="Used for BMR calculation"
            )
        
        with col_profile2:
            fitness_level = st.selectbox(
                "Fitness Level",
                options=["beginner", "recreational", "intermediate", "advanced", "elite"],
                index=2,
                help="Your current fitness level affects exercise efficiency"
            )
            
            # Show fitness level description
            fitness_multiplier, fitness_desc = get_fitness_multiplier(fitness_level)
            st.caption(f"**{fitness_level.title()}:** {fitness_desc} ({fitness_multiplier:.2f}x multiplier)")
            
            st.markdown("**Fitness Level Guide:**")
            col_fit1, col_fit2 = st.columns(2)
            with col_fit1:
                st.caption("🟢 **Beginner:** New to exercise (0.9x)")
                st.caption("🟡 **Recreational:** Light activity (0.95x)")
                st.caption("🟠 **Intermediate:** Regular workouts (1.0x)")
            with col_fit2:
                st.caption("🔴 **Advanced:** Serious training (1.05x)")
                st.caption("💪 **Elite:** Competition level (1.1x)")
            st.info("💡 Higher fitness = more efficient calorie burn")
        
        # Weather Data Section
        st.markdown("""
        <div style='background: linear-gradient(135deg, rgba(30, 144, 255, 0.1), rgba(79, 195, 247, 0.05)); 
                    padding: 1rem; border-radius: 12px; border-left: 4px solid #1e90ff; margin: 1.5rem 0;'>
            <h2 style='margin: 0; color: #4FC3F7; font-size: 1.5rem;'>🌍 Live Weather Data</h2>
            <p style='margin: 0.5rem 0 0 0; color: #B0B0B0; font-size: 0.9rem;'>Automatic weather-based calorie adjustments</p>
        </div>
        """, unsafe_allow_html=True)
        
        col_weather_setup1, col_weather_setup2 = st.columns(2)
        
        with col_weather_setup1:
            col_loc1, col_loc2 = st.columns([3, 1])
            
            with col_loc1:
                # Initialize session state for location - No default location
                if 'user_location' not in st.session_state:
                    st.session_state.user_location = ""  # No default location
                
                # Auto-detect location on first load if not already set, but override incorrect detection
                if 'location_detected' not in st.session_state:
                    st.session_state.location_detected = False
                    with st.spinner("Auto-detecting your location..."):
                        detected_location = get_location_from_ip()
                        # Use detected location if available, otherwise leave empty
                        if detected_location:
                            st.session_state.user_location = detected_location
                        else:
                            st.session_state.user_location = ""
                        st.session_state.location_detected = True
                
                # Ensure text input updates when session state changes
                location_input = st.text_input(
                    "Your Location",
                    value=st.session_state.user_location if st.session_state.user_location else "",
                    placeholder="e.g., New York, NY, USA",
                    help="Enter your city, state/region, and country for accurate weather data",
                    key="location_text_input"
                )
                
                # Update session state if user types in the field
                if location_input != st.session_state.user_location:
                    st.session_state.user_location = location_input
            
            with col_loc2:
                if st.button("📍 Auto-Detect", help="Try to detect your approximate location"):
                    with st.spinner("Detecting location..."):
                        detected_location = get_location_from_ip()
                        if detected_location:
                            # Show detected location but warn if it seems incorrect
                            st.session_state.user_location = detected_location
                            # Clear the text input key to force refresh
                            if "location_text_input" in st.session_state:
                                del st.session_state["location_text_input"]
                            
                            st.success(f"Detected: {detected_location}")
                            st.warning("⚠️ IP geolocation often shows your internet provider's server location, not your actual location.")
                            st.info("Please verify this location is correct. If not, manually enter your actual city and state.")
                            
                            # Suggest manual entry
                            st.caption("💡 **Common issue**: If you're seeing an unexpected location (like Iowa when you're in Florida), please type your actual location in the field above.")
                            st.rerun()
                        else:
                            st.error("Could not detect location. Please enter your location manually.")
        

        # Show current location status
        if st.session_state.user_location:
            st.info(f"📍 **Current Location:** {st.session_state.user_location}")
        
        with col_weather_setup2:
            # Use the API key directly without showing it in the UI
            api_key_input = "5b32a1edd43907a6329b7e4da9794fb2"  # Hidden from display
            st.info("🔑 **API Key:** Already configured for live weather data")
            st.caption("Weather data automatically fills Temperature, Humidity, and Time of Day fields")
            
            # Manual refresh button for weather data
            if st.button("🔄 Refresh Weather", help="Refresh weather data and auto-populate fields"):
                if location_input:
                    # Clear existing weather session state to force refresh
                    for key in ['weather_temperature', 'weather_humidity', 'weather_time_of_day']:
                        if key in st.session_state:
                            del st.session_state[key]
                    st.success("Weather data refreshed!")
                    st.rerun()
                else:
                    st.warning("Please set a location first")
        
        if st.session_state.location_detected and location_input:
            st.success(f"📍 **Location auto-detected:** {location_input}")
            st.warning("⚠️ **Please verify**: IP location may show your internet provider's servers, not your actual location. If incorrect, please enter your actual city manually.")
        elif location_input:
            st.success("🌍 **Location set** - fetching real-time weather data now...")
        elif not location_input:
            st.info("💡 Enter your location above for weather data and calorie calculations.")
        
        # Auto-populate weather data if available
        live_weather_data = None
        if location_input and api_key_input:
            st.info(f"🌐 Fetching live weather for: {location_input}")
            try:
                with st.spinner("Fetching live weather data..."):
                    live_weather_data = get_weather_forecast(location_input, api_key_input)
                    
                if live_weather_data and live_weather_data.get("source") == "openweathermap":
                    # Auto-update temperature and humidity with current weather
                    current_weather = live_weather_data.get("current", {})
                    if current_weather:
                        # Store weather data in session state for auto-population
                        st.session_state.weather_temperature = int(current_weather.get("temperature", 22))
                        st.session_state.weather_humidity = int(current_weather.get("humidity", 65))
                        
                        # Auto-detect time of day based on current time
                        import datetime
                        current_hour = datetime.datetime.now().hour
                        if 6 <= current_hour < 12:
                            st.session_state.weather_time_of_day = "morning"
                        elif 12 <= current_hour < 18:
                            st.session_state.weather_time_of_day = "afternoon"
                        else:
                            st.session_state.weather_time_of_day = "evening"
                        
                        # Show detailed live weather confirmation - PROMINENT DISPLAY
                        st.success("🌟 **LIVE WEATHER DATA LOADED SUCCESSFULLY!** 🌟")
                        current = live_weather_data.get("current", {})
                        
                        col_weather_live1, col_weather_live2 = st.columns(2)
                        with col_weather_live1:
                            st.metric("🌡️ Current Temperature", f"{current.get('temperature', 'N/A')}°C")
                            st.metric("💧 Humidity", f"{current.get('humidity', 'N/A')}%")
                        with col_weather_live2:
                            st.metric("🌤️ Conditions", current.get('conditions', 'Unknown'))
                            st.metric("💨 Wind Speed", f"{current.get('wind_speed', 'N/A'):.1f} km/h")
                        
                        st.info(f"📍 Location: {live_weather_data.get('location_name', location_input)} | Data auto-applied to calculations")
                        
                        # Show auto-population notification
                        st.success("✅ **Weather data auto-populated**: Temperature, Humidity, and Time of Day have been automatically updated from live weather data!")
                        
                else:
                    st.warning(f"⚠️ Could not fetch live weather for '{location_input}'. Using manual values.")
                    
            except Exception as e:
                st.error(f"❌ Weather API error: {str(e)}")
        elif location_input:
            st.info("💡 Location set but weather API not configured. Using manual temperature/humidity values.")
        
        # Real-time calculation
        is_valid, error_message = validate_inputs(body_weight, distance, carried_weight, rucking_time)
        
        if is_valid:
            calorie_data = calculate_calories_burned(
                body_weight, distance, carried_weight, rucking_speed, rucking_time,
                height=height, age=age, gender=gender, fitness_level=fitness_level, terrain_type=terrain_type,
                elevation_gain=elevation_gain, trail_conditions=trail_conditions
            )
            
            base_calories = calorie_data["total_calories"]
            
            # Apply weather adjustments
            adjusted_calories, weather_factor, weather_desc = apply_weather_adjustment(base_calories, temperature, humidity)
            
            # Display results in a two-column layout
            st.subheader("📊 Results")
            
            # Create main columns for entire results section
            col_results, col_analysis = st.columns([1, 1])
            
            # Column 1: Results and Metrics
            with col_results:
                # Use the user-provided rucking speed for intensity level
                pace_kmh = rucking_speed
                
                # Determine intensity level
                if pace_kmh <= 3.0:
                    intensity_level = "🟢 Easy Pace"
                    intensity_desc = "Slow walk"
                elif pace_kmh <= 4.0:
                    intensity_level = "🟡 Moderate Pace"
                    intensity_desc = "Moderate walk"
                elif pace_kmh <= 5.0:
                    intensity_level = "🟠 Brisk Pace"
                    intensity_desc = "Brisk walk"
                elif pace_kmh <= 6.0:
                    intensity_level = "🔴 Fast Pace"
                    intensity_desc = "Very brisk walk"
                elif pace_kmh <= 7.0:
                    intensity_level = "🔴 Very Fast Pace"
                    intensity_desc = "Fast walk/light jog"
                else:
                    intensity_level = "🔴 Jogging Pace"
                    intensity_desc = "Jogging"
                
                # Show intensity level
                st.info(f"**Intensity Level:** {intensity_level} ({intensity_desc})")
                
                # Weather adjustment info
                if weather_factor > 1.0:
                    st.info(f"🌡️ **Weather Adjustment:** +{((weather_factor-1)*100):.0f}% calories ({weather_desc})")
                
                # Main result
                st.metric(
                    label="Weather-Adjusted Calories Burned",
                    value=f"{adjusted_calories:.0f} cal",
                    delta=f"+{adjusted_calories-base_calories:.0f} cal" if weather_factor > 1.0 else None,
                    help="Calories adjusted for weather conditions"
                )
            
                # Additional metrics
                col_met1, col_met2, col_met3 = st.columns(3)
                
                with col_met1:
                    total_weight = body_weight + carried_weight
                    st.metric(
                        label="Total Weight Carried",
                        value=f"{total_weight:.1f} kg",
                        help="Your body weight plus carried weight"
                    )
                
                with col_met2:
                    weight_ratio = (carried_weight / body_weight) * 100
                    
                    # Determine load level indicator
                    if weight_ratio <= 15:
                        load_indicator = "🟢 Beginner"
                    elif weight_ratio <= 25:
                        load_indicator = "🟡 Intermediate"
                    elif weight_ratio <= 35:
                        load_indicator = "🟠 Advanced"
                    elif weight_ratio <= 50:
                        load_indicator = "🔴 Military"
                    else:
                        load_indicator = "⚠️ Extreme"
                    
                    st.metric(
                        label=f"Load Percentage {load_indicator}",
                        value=f"{weight_ratio:.1f}%",
                        help="Carried weight as percentage of body weight with difficulty level"
                    )
                
                with col_met3:
                    pace_kmh = distance / rucking_time
                    st.metric(
                        label="Average Pace",
                        value=f"{pace_kmh:.1f} km/h",
                        help="Average speed during the ruck"
                    )
                
                # Additional row of metrics
                col_met4, col_met5, col_met6 = st.columns(3)
                
                with col_met4:
                    calories_per_km = adjusted_calories / distance
                    st.metric(
                        label="Calories per km",
                        value=f"{calories_per_km:.0f} cal/km",
                        help="Weather-adjusted calories burned per kilometer"
                    )
                
                with col_met5:
                    calories_per_hour = adjusted_calories / rucking_time
                    st.metric(
                        label="Calories per hour",
                        value=f"{calories_per_hour:.0f} cal/h",
                        help="Weather-adjusted calories burned per hour"
                    )
                
                with col_met6:
                    pace_min_km = 60 / pace_kmh
                    st.metric(
                        label="Pace (min/km)",
                        value=f"{pace_min_km:.1f} min/km",
                        help="Minutes per kilometer"
                    )
            
            # Column 2: Create two-column layout for Heart Rate/Metabolic and Terrain Analysis
            with col_analysis:
                st.markdown("**💗 Heart Rate Zones & Metabolic Analysis | 🗺️ Terrain Analysis**")
                
                # Create two sub-columns within the analysis column
                col_hr_metabolic, col_terrain = st.columns(2)
                
                # Heart Rate Zones & Metabolic Analysis in left sub-column
                with col_hr_metabolic:
                    st.markdown("**Heart Rate Zones**")
                    heart_rate_zones, max_hr = calculate_heart_rate_zones(age)
                    st.write(f"**Maximum HR:** {max_hr} bpm (age {age})")
                    
                    # Display zones in a compact format
                    for zone_name, zone_data in heart_rate_zones.items():
                        if "Zone 2" in zone_name:
                            st.success(f"**{zone_name}** 🎯")  # Highlight Zone 2 for rucking
                        else:
                            st.info(f"**{zone_name}**")
                        st.caption(f"❤️ {zone_data['range']} | {zone_data['description']}")
                    
                    st.info("🎯 **Zone 2 is ideal for rucking** - builds aerobic base and burns fat efficiently!")
                    
                    # Metabolic Analysis sub-section
                    st.markdown("**Metabolic Analysis**")
                    
                    if calorie_data["has_bmr"]:
                        # Display BMR metrics compactly
                        st.metric(
                            label="Daily BMR",
                            value=f"{calorie_data['bmr_daily']:.0f} cal",
                            help="Your daily basal metabolic rate"
                        )
                        st.metric(
                            label="Active Calories",
                            value=f"{calorie_data['active_calories']:.0f} cal",
                            help="Calories from exercise above resting rate"
                        )
                        
                        # BMR breakdown info
                        st.caption(f"**BMR Method**: {calorie_data['bmr_method']} formula")
                        st.caption(f"**Based on**: {height}cm, {body_weight}kg, age {age}, {gender}")
                        
                    else:
                        st.info("💡 **Enable BMR Analysis**: Enter height and gender in the Personal Fitness Profile section for detailed metabolic analysis")
                        
                        # Show simplified metrics
                        st.metric(
                            label="Exercise Calories",
                            value=f"{calorie_data['total_calories']:.0f} cal",
                            help="Calories from rucking activity"
                        )
                        
                        # Fitness Level Impact
                        st.write("**Fitness Level Impact:**")
                        fitness_effect = (calorie_data['fitness_multiplier'] - 1.0) * 100
                        if fitness_effect > 0:
                            st.caption(f"🔥 +{fitness_effect:.0f}% calories (Lower efficiency)")
                        elif fitness_effect < 0:
                            st.caption(f"⚡ {fitness_effect:.0f}% calories (Higher efficiency)")
                        else:
                            st.caption("📊 Standard efficiency")
                        
                        st.caption(f"**{fitness_level.title()}:** {calorie_data['fitness_description']}")
                
                # Terrain Analysis in right sub-column
                with col_terrain:
                    st.markdown("**🗺️ Terrain Analysis**")
                    
                    # Terrain Impact
                    terrain_effect = (calorie_data['terrain_multiplier'] - 1.0) * 100
                    if terrain_effect > 0:
                        st.metric(
                            label="Terrain Impact",
                            value=f"+{terrain_effect:.0f}%",
                            help="Additional calories due to terrain difficulty"
                        )
                    else:
                        st.metric(
                            label="Terrain Impact", 
                            value="Standard",
                            help="No additional difficulty from terrain"
                        )
                    
                    st.write(f"**Terrain Type:** {terrain_type.replace('_', ' ').title()}")
                    st.caption(calorie_data['terrain_description'])
                    
                    # Show difficulty breakdown if available
                    if 'difficulty_factors' in calorie_data and calorie_data['difficulty_factors']:
                        st.markdown("**Enhanced Difficulty Factors:**")
                        for factor in calorie_data['difficulty_factors']:
                            st.caption(f"• {factor}")
                    
                    # Combined factors display
                    total_multiplier = calorie_data['weight_factor'] * calorie_data['terrain_multiplier'] * calorie_data['fitness_multiplier']
                    total_effect = (total_multiplier - 1.0) * 100
                    
                    st.metric(
                        label="Total Difficulty",
                        value=f"{total_multiplier:.2f}x",
                        delta=f"{total_effect:+.0f}%",
                        help="Combined effect of weight, terrain, and fitness level"
                    )
                    
                    st.write("**Factor Breakdown:**")
                    st.write(f"• Weight: {calorie_data['weight_factor']:.2f}x")
                    st.write(f"• Terrain: {calorie_data['terrain_multiplier']:.2f}x") 
                    st.write(f"• Fitness: {calorie_data['fitness_multiplier']:.2f}x")
                
                # Unit Conversions section (spans full width of analysis column)
                st.markdown("---")
                st.markdown("**🔄 Unit Conversions**")
                
                # Create two sub-columns for unit conversions
                col_conv1, col_conv2 = st.columns(2)
                
                with col_conv1:
                    if body_weight > 0:
                        st.write(f"**Body Weight:**")
                        st.write(f"{body_weight:.1f} kg = {kg_to_lbs(body_weight):.1f} lbs")
                    
                    if distance > 0:
                        st.write(f"**Distance:**")
                        st.write(f"{distance:.1f} km = {km_to_miles(distance):.1f} miles")
                    
                    if carried_weight > 0:
                        st.write(f"**Carried Weight:**")
                        st.write(f"{carried_weight:.1f} kg = {kg_to_lbs(carried_weight):.1f} lbs")
                
                with col_conv2:
                    # Additional conversion metrics
                    if rucking_speed > 0:
                        st.write(f"**Speed:**")
                        st.write(f"{rucking_speed:.1f} km/h = {km_to_miles(rucking_speed):.1f} mph")
                    
                    if rucking_time > 0 and distance > 0:
                        pace_min_km = 60 / rucking_speed if rucking_speed > 0 else 0
                        pace_min_mile = pace_min_km / 0.621371 if pace_min_km > 0 else 0
                        st.write(f"**Pace:**")
                        st.write(f"{pace_min_km:.1f} min/km = {pace_min_mile:.1f} min/mile")
                    
                    # Energy metrics conversions
                    if adjusted_calories > 0:
                        calories_per_kg = adjusted_calories / body_weight
                        st.write(f"**Energy Efficiency:**")
                        st.write(f"{calories_per_kg:.1f} cal/kg")
            
            # Interactive Map Display (outside of columns, full width)
            if show_map and location_input:
                st.markdown("---")
                st.subheader("🗺️ Interactive Route Map")
                
                # Get coordinates for the map
                lat, lon = get_coordinates_from_location(location_input)
                if lat and lon:
                    # Create the interactive map
                    map_obj = create_interactive_map(location_input, lat, lon)
                    
                    # Display the map
                    map_data = st_folium(map_obj, width=700, height=500)
                    
                    # Display map features
                    col_map_info1, col_map_info2, col_map_info3 = st.columns(3)
                    
                    with col_map_info1:
                        st.info("**Map Layers:**\n• OpenStreetMap\n• Terrain\n• Satellite\n• Topographic")
                    
                    with col_map_info2:
                        st.info("**Distance Circles:**\n• Green: 1km\n• Yellow: 2.5km\n• Orange: 5km\n• Red: 10km")
                    
                    with col_map_info3:
                        st.info("**Tools:**\n• Draw routes\n• Add markers\n• Measure distances\n• Layer control")
                    
                    # Route analysis if user draws a route
                    if map_data.get('last_object_clicked_polyline'):
                        st.success("Route detected! Analyzing terrain...")
                        # This would analyze the drawn route in a real implementation
                        st.info("Route analysis feature coming soon - currently showing selected terrain type calculations")
                    
                else:
                    st.error("Could not get coordinates for map display")
            elif show_map:
                st.info("Enter a location above to display the interactive map")
            
            # Sleep Impact Analysis & Weather Forecast (outside of columns, full width)
            st.markdown("---")
            st.subheader("😴 Sleep Impact Analysis & Weather Forecast")
            
            # Sleep Impact Analysis
            sleep_analysis = calculate_sleep_impact(rucking_time, intensity_level, time_of_day)
            
            col_sleep, col_weather = st.columns(2)
            
            with col_sleep:
                st.markdown("**Sleep Impact Analysis**")
                # Sleep quality score with color coding
                score = sleep_analysis["score"]
                if score >= 8.0:
                    st.success(f"**Sleep Quality Score: {score:.1f}/10**")
                elif score >= 7.0:
                    st.info(f"**Sleep Quality Score: {score:.1f}/10**")
                elif score >= 6.0:
                    st.warning(f"**Sleep Quality Score: {score:.1f}/10**")
                else:
                    st.error(f"**Sleep Quality Score: {score:.1f}/10**")
                
                st.write(f"**Expected Impact:** {sleep_analysis['quality']}")
                
                st.write("**Contributing Factors:**")
                for factor, value in sleep_analysis["factors"].items():
                    st.write(f"• {factor.capitalize()}: {value}")
                
                st.write("**Sleep Recommendations:**")
                for rec in sleep_analysis["recommendations"]:
                    st.write(f"• {rec}")
            
            with col_weather:
                st.markdown("**Tomorrow's Weather Forecast**")
                
                # Use live weather data if available, otherwise demo data
                if live_weather_data:
                    weather = live_weather_data
                else:
                    weather = get_weather_forecast()
                
                # Show data source with timestamp
                if weather and weather.get("source") == "openweathermap":
                    current_time = datetime.datetime.now().strftime("%H:%M")
                    st.success(f"🌐 **LIVE DATA** for {weather.get('location_name', 'your location')}")
                    
                    # Show current conditions compactly
                    if weather.get("current"):
                        current = weather["current"]
                        st.caption(f"**Now:** {current.get('temperature', 'N/A'):.1f}°C ({current.get('conditions', 'Unknown')})")
                        st.caption(f"**Wind:** {current.get('wind_speed', 'N/A'):.1f} km/h | **Humidity:** {current.get('humidity', 'N/A')}%")
                else:
                    st.info("📋 Using demo data - set location for live data")
                
                if weather:
                    # Compact weather metrics
                    st.metric(
                        label="Temperature",
                        value=f"{weather.get('temperature', 'N/A')}°C",
                        help="Expected temperature"
                    )
                    st.metric(
                        label="Conditions",
                        value=f"{weather.get('conditions', 'Unknown')}",
                        help="Weather conditions"
                    )
                    
                    st.write("**Recommendation:**")
                    st.write(f"✅ {weather.get('recommendation', 'No recommendation available')}")
                    
                    # Calculate tomorrow's calorie adjustment
                    weather_temp = weather.get('temperature')
                    weather_humidity = weather.get('humidity')
                    if weather_temp is not None and weather_humidity is not None:
                        tomorrow_calories, tomorrow_factor, tomorrow_desc = apply_weather_adjustment(
                            base_calories, weather_temp, weather_humidity
                        )
                        
                        if tomorrow_factor != weather_factor:
                            st.write("**Tomorrow's Adjustment:**")
                            if tomorrow_factor > weather_factor:
                                st.write(f"🔥 +{((tomorrow_factor-weather_factor)*100):.0f}% more calories expected")
                            elif tomorrow_factor < weather_factor:
                                st.write(f"❄️ {((weather_factor-tomorrow_factor)*100):.0f}% fewer calories expected")
                        else:
                            st.write("📊 Similar calorie burn expected")
                else:
                    st.error("Unable to load weather data")
            
            # Data Source Information
            st.markdown("---")
            st.subheader("📊 Data Sources")
            
            with st.expander("Weather & Climate Data Sources"):
                data_source_status = "Live Weather Data" if weather and weather.get("source") == "openweathermap" else "Demonstration Data"
                st.markdown(f"""
                **Current Status: {data_source_status}**
                
                **Live Weather Integration:**
                - **API Provider**: OpenWeatherMap (when API key provided)
                - **Location Services**: Geocoding via Nominatim (OpenStreetMap)
                - **Data Updates**: Real-time current weather and 24-hour forecast
                - **Auto-Population**: Temperature and humidity automatically updated from live data
                
                **Weather Data Includes:**
                - Current temperature and humidity (auto-fills input fields)
                - Tomorrow's forecast conditions
                - Wind speed and precipitation probability
                - Location-specific recommendations
                
                **Calculation Accuracy:**
                - Weather adjustments based on exercise physiology research
                - Temperature effects: Cold (<0°C) +15%, Hot (>25°C) +10-20%
                - Humidity effects: High humidity (>70%) +5-10% additional energy expenditure
                - Combined extreme conditions: Additional +5% adjustment
                
                **API Key Setup:**
                1. Get free API key from openweathermap.org
                2. Enter your location (city, country)
                3. Add API key above to enable live weather data
                
                **Note**: Without API key, demonstration values are used. Manual temperature/humidity inputs always override automatic values.
                """)
            
            # Hydration Calculator Section
            st.markdown("---")
            st.subheader("💧 Hydration Calculator")
            
            hydration_data = calculate_hydration_needs(rucking_time, temperature, humidity, body_weight, carried_weight)
            
            col_hydration1, col_hydration2 = st.columns(2)
            
            with col_hydration1:
                st.metric(
                    label="Total Water Needed",
                    value=f"{hydration_data['total_water_ml']} ml",
                    help="Recommended water intake for this activity"
                )
                st.metric(
                    label="Water per Hour",
                    value=f"{hydration_data['water_per_hour_ml']} ml/hr",
                    help="Recommended hourly water intake"
                )
                
                st.info(f"🌡️ {hydration_data['temperature_note']}")
                st.info(f"💨 {hydration_data['humidity_note']}")
            
            with col_hydration2:
                st.markdown("**⏰ Timing Recommendations:**")
                for timing in hydration_data['timing_recommendations']:
                    st.write(f"• {timing}")
                
                if hydration_data['electrolyte_recommendations']:
                    st.markdown("**⚡ Electrolyte Recommendations:**")
                    for rec in hydration_data['electrolyte_recommendations']:
                        st.write(f"• {rec}")
                else:
                    st.success("Short duration - water should be sufficient")
            
            # Goal Setting Section
            st.markdown("---")
            st.subheader("🎯 Goal Setting & Progress")
            
            col_goals1, col_goals2 = st.columns(2)
            
            with col_goals1:
                st.markdown("**Set Your Targets:**")
                weekly_calorie_target = st.number_input(
                    "Weekly Calorie Target",
                    min_value=0,
                    max_value=20000,
                    value=3500,
                    step=100,
                    help="Your weekly calorie burn goal from rucking"
                )
                monthly_distance_target = st.number_input(
                    "Monthly Distance Target (km)",
                    min_value=0.0,
                    max_value=500.0,
                    value=80.0,
                    step=5.0,
                    help="Your monthly distance goal"
                )
            
            with col_goals2:
                # Calculate progress based on current session
                goal_data = calculate_goal_progress(adjusted_calories, distance, carried_weight, weekly_calorie_target, monthly_distance_target)
                
                st.markdown("**Session Contribution:**")
                st.progress(min(1.0, goal_data['calorie_progress_percent'] / 100))
                st.caption(f"This session: {goal_data['calorie_progress_percent']:.1f}% of weekly calorie goal")
                
                st.progress(min(1.0, goal_data['distance_progress_percent'] / 100))
                st.caption(f"This session: {goal_data['distance_progress_percent']:.1f}% of monthly distance goal")
                
                st.markdown("**📈 Load Progression:**")
                for rec in goal_data['load_recommendations']:
                    st.write(f"• {rec}")
                st.info(f"Suggested next load: {goal_data['suggested_next_load']:.0f} kg")
            
            # Export/Share Section
            st.markdown("---")
            st.subheader("📤 Export & Share")
            
            # Prepare export data
            export_data = {
                'distance': distance,
                'duration': rucking_time,
                'speed': rucking_speed,
                'body_weight': body_weight,
                'carried_weight': carried_weight,
                'total_calories': adjusted_calories,
                'active_calories': calorie_data['active_calories'],
                'calories_per_hour': adjusted_calories / rucking_time if rucking_time > 0 else 0,
                'terrain': terrain_type,
                'temperature': temperature,
                'humidity': humidity,
                'water_ml': hydration_data['total_water_ml']
            }
            
            col_export1, col_export2, col_export3 = st.columns(3)
            
            with col_export1:
                # Download workout summary as text
                summary_text = generate_workout_summary(export_data)
                st.download_button(
                    label="📄 Download Summary",
                    data=summary_text,
                    file_name=f"ruck_summary_{datetime.datetime.now().strftime('%Y%m%d_%H%M')}.txt",
                    mime="text/plain",
                    help="Download workout summary as text file"
                )
            
            with col_export2:
                # Download as CSV
                csv_data = generate_csv_data(export_data)
                st.download_button(
                    label="📊 Download CSV",
                    data=csv_data,
                    file_name=f"ruck_data_{datetime.datetime.now().strftime('%Y%m%d_%H%M')}.csv",
                    mime="text/csv",
                    help="Download workout data as CSV for tracking"
                )
            
            with col_export3:
                # Social share links
                st.markdown("**Share Your Achievement:**")
                share_text = f"Just completed a {distance:.1f}km ruck burning {adjusted_calories:.0f} calories! 🎒💪"
                twitter_url = f"https://twitter.com/intent/tweet?text={share_text.replace(' ', '%20')}"
                st.markdown(f"[🐦 Share on Twitter]({twitter_url})")
        
        else:
            st.error(f"❌ Input Error: {error_message}")
        

    
    # Information section - outside the columns
    st.markdown("---")
    st.subheader("ℹ️ About This Calculator")
    
    with st.expander("How are calories calculated?"):
        st.markdown("""
        This calculator uses metabolic equations based on:
        - **Base MET value**: 4.0 for moderate walking (~5 km/h)
        - **Weight adjustment**: Additional weight increases energy expenditure
        - **Formula**: Calories = Adjusted MET × Body Weight (kg) × Time (hours)
        
        The calculator assumes:
        - Moderate walking pace (5 km/h)
        - Flat terrain
        - Steady pace throughout the distance
        """)
    
    with st.expander("Safety Guidelines"):
        st.markdown("""
        **Recommended Load Guidelines:**
        - Beginners: 10-15% of body weight
        - Intermediate: 15-25% of body weight
        - Advanced: 25-35% of body weight
        - Military standard: Up to 50% (extreme conditions)
        
        **Important Notes:**
        - Start with lighter loads and gradually increase
        - Ensure proper pack fit and weight distribution
        - Stay hydrated and take breaks as needed
        - Listen to your body and adjust accordingly
        """)
    
    # Source Code and Documentation Section
    st.markdown("---")
    st.subheader("💻 Source Code & Documentation")
    
    with st.expander("View Application Architecture"):
        st.markdown("""
        ## NS Morning Ruck Calorie Counter Architecture
        
        **Application Type:** Streamlit Web Application  
        **Language:** Python 3.11  
        **Framework:** Streamlit with custom CSS styling
        
        ### Core Components
        
        #### 1. Calorie Calculation Engine
        ```python
        def calculate_calories_burned(body_weight, distance, carried_weight, speed, time):
            # MET-based calculation with weight adjustment
            base_met = 4.0  # Walking ~5km/h
            weight_factor = 1.0 + (carried_weight / body_weight) * 0.12
            adjusted_met = base_met * weight_factor
            return adjusted_met * body_weight * time
        ```
        
        #### 2. Weather Integration System  
        - **API Provider:** OpenWeatherMap  
        - **Geocoding:** Nominatim (OpenStreetMap)  
        - **Real-time Data:** Current conditions + 24h forecast  
        - **Auto-population:** Temperature/humidity from live data
        
        #### 3. Advanced Features
        - **Heart Rate Zones:** Age-based calculation (220-age formula)
        - **Sleep Impact Analysis:** Duration × Intensity × Timing factors
        - **Weather Adjustments:** Research-based calorie modifications
        - **BMR Analysis:** Mifflin-St Jeor equation for metabolic rate
        - **Fitness Level Adjustments:** Efficiency-based calorie modifications
        - **Interactive Terrain Maps:** Folium-based mapping with terrain overlay
        - **Route Planning Tools:** Draw routes, measure distances, analyze elevation
        - **Terrain Difficulty Analysis:** 7 terrain types with calorie adjustments
        - **Load Classification:** Beginner to Extreme difficulty levels
        
        ### File Structure
        ```
        project/
        ├── app.py              # Main application
        ├── style.css           # Custom styling  
        ├── .streamlit/
        │   └── config.toml     # Server configuration
        └── replit.md           # Project documentation
        ```
        """)
    
    with st.expander("Technical Implementation Details"):
        st.markdown("""
        ### Dependencies
        ```python
        import streamlit as st
        import numpy as np
        import requests
        import json
        from datetime import datetime, timedelta
        from geopy.geocoders import Nominatim
        ```
        
        ### Key Algorithms
        
        #### Weather Adjustment Formula
        ```python
        adjustment_factor = 1.0
        # Temperature effects
        if temp < 0°C: +15%
        elif temp > 25°C: +10%  
        elif temp > 30°C: +20%
        
        # Humidity effects  
        if humidity > 70%: +5%
        if humidity > 85%: +10%
        
        # Combined extreme conditions: +5% additional
        ```
        
        #### BMR Calculation (Mifflin-St Jeor)
        ```python
        # For males
        BMR = (10 × weight_kg) + (6.25 × height_cm) - (5 × age) + 5
        
        # For females  
        BMR = (10 × weight_kg) + (6.25 × height_cm) - (5 × age) - 161
        ```
        
        #### Terrain Difficulty Multipliers
        ```python
        terrain_multipliers = {
            "flat": 1.0,          # Standard baseline
            "rolling_hills": 1.15, # +15% energy required
            "hilly": 1.3,         # +30% energy required
            "mountainous": 1.5,   # +50% energy required
            "urban": 1.05,        # +5% due to stops/starts
            "trails": 1.2,        # +20% off-road difficulty
            "beach_sand": 1.4     # +40% soft surface difficulty
        }
        ```
        
        #### Fitness Level Adjustments
        ```python
        fitness_multipliers = {
            "beginner": 1.15,    # +15% - lower efficiency
            "recreational": 1.10, # +10% 
            "intermediate": 1.0,  # Standard baseline
            "advanced": 0.95,     # -5% - higher efficiency  
            "elite": 0.90         # -10% - maximum efficiency
        }
        ```
        
        #### Sleep Quality Score
        ```python
        sleep_score = 7.0  # Base score
        duration_impact = f(rucking_time)  # 0.5x to 1.2x
        intensity_multiplier = f(pace_level)  # 0.8x to 1.4x  
        time_multiplier = f(time_of_day)  # 0.7x to 1.2x
        
        final_score = base + (duration × intensity × timing - 1.0)
        ```
        
        ### API Integration
        ```python
        # OpenWeatherMap Current Weather
        current_url = f"http://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={api_key}&units=metric"
        
        # 5-Day Forecast
        forecast_url = f"http://api.openweathermap.org/data/2.5/forecast?lat={lat}&lon={lon}&appid={api_key}&units=metric"
        ```
        """)
    
    with st.expander("Deployment & Configuration"):
        st.markdown("""
        ### Streamlit Configuration
        ```toml
        # .streamlit/config.toml
        [server]
        headless = true
        address = "0.0.0.0"
        port = 5000
        ```
        
        ### Environment Setup
        ```bash
        # Install dependencies
        pip install streamlit numpy requests geopy
        
        # Run application
        streamlit run app.py --server.port 5000
        ```
        
        ### CSS Customization
        - **Theme:** Black background with yellow text
        - **Mobile Responsive:** Optimized for iPhone viewing
        - **Full-width Layout:** Maximum screen utilization
        - **Color-coded Indicators:** Load levels and sleep scores
        
        ### Data Sources
        - **Weather API:** OpenWeatherMap (Real-time data)
        - **Geocoding:** Nominatim/OpenStreetMap (Location lookup)  
        - **Calculations:** Exercise physiology research
        - **MET Values:** American College of Sports Medicine standards
        """)
    
    with st.expander("Research & Methodology"):
        st.markdown("""
        ### Scientific Basis
        
        #### Calorie Calculation Research
        - **Base MET Value:** 4.0 for moderate walking (~5 km/h)
        - **Load Adjustment:** 12% increase per 10% body weight carried
        - **Formula:** Calories = MET × Body Weight (kg) × Time (hours)
        
        #### Weather Impact Studies
        - **Cold Weather (+15%):** Increased thermogenesis and energy cost
        - **Hot Weather (+10-20%):** Elevated heart rate and cooling mechanisms  
        - **High Humidity (+5-10%):** Reduced evaporative cooling efficiency
        
        #### Sleep Impact Factors
        - **Morning Exercise:** 1.2x multiplier (improves sleep onset)
        - **Evening Exercise:** 0.7x multiplier (can disrupt sleep)
        - **Duration Sweet Spot:** 1-1.5 hours for optimal sleep benefits
        - **Intensity Balance:** Moderate activity best for sleep quality
        
        ### Accuracy Limitations
        - Individual metabolic variations not accounted for
        - Terrain effects not included (assumes flat ground)
        - Pack fit and distribution not considered
        - Weather effects are population averages
        
        ### Future Enhancements
        - GPS integration for terrain analysis
        - Heart rate monitor connectivity  
        - Personal metabolic rate calibration
        - Historical workout tracking
        - Advanced weather radar integration
        """)
    
    with st.expander("Version History & Credits"):
        st.markdown("""
        ### Development Timeline
        - **v1.0:** Basic calorie calculator with MET calculations
        - **v2.0:** Added load percentage and difficulty indicators  
        - **v3.0:** Integrated pace/speed input controls
        - **v4.0:** Advanced features - HR zones, sleep analysis, weather
        - **v5.0:** Live weather API integration with auto-population
        - **v5.1:** Automatic location detection using IP geolocation
        - **v6.0:** BMR analysis and fitness level considerations
        - **v7.0:** Interactive terrain mapping with route planning tools
        
        ### Technology Credits
        - **Streamlit:** Web application framework
        - **OpenWeatherMap:** Weather data API provider
        - **Nominatim/OpenStreetMap:** Geocoding services
        - **NumPy:** Mathematical operations
        - **Requests:** HTTP API communications
        - **GeoPy:** Geographic calculations
        
        ### Research Sources
        - American College of Sports Medicine (ACSM)
        - Exercise physiology research on load carriage
        - Environmental exercise studies
        - Sleep science and exercise timing research
        
        **Application developed for military-style fitness training and rucking optimization.**
        """)
    
    # Footer
    st.markdown("---")
    st.markdown("**NS Morning Ruck Calorie Counter** - Advanced fitness analysis for weighted walking and rucking training")
    st.markdown("*Note: This calculator provides estimates based on general metabolic equations. Individual results may vary based on fitness level, terrain, pace, and other factors.*")

if __name__ == "__main__":
    main()
