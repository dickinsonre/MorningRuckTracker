import streamlit as st
import numpy as np

# Load custom CSS with backpack background
def load_css():
    # Create backpack SVG as background
    backpack_svg = """
    <svg width="100" height="120" viewBox="0 0 100 120" xmlns="http://www.w3.org/2000/svg">
        <!-- Main backpack body -->
        <rect x="20" y="30" width="60" height="80" rx="8" fill="#4a4a4a" stroke="#666" stroke-width="2"/>
        <!-- Top flap -->
        <rect x="15" y="25" width="70" height="15" rx="7" fill="#555" stroke="#777" stroke-width="2"/>
        <!-- Shoulder straps -->
        <rect x="10" y="35" width="8" height="50" rx="4" fill="#333" stroke="#555" stroke-width="1"/>
        <rect x="82" y="35" width="8" height="50" rx="4" fill="#333" stroke="#555" stroke-width="1"/>
        <!-- Buckles -->
        <rect x="12" y="40" width="4" height="6" fill="#888"/>
        <rect x="84" y="40" width="4" height="6" fill="#888"/>
        <!-- Side pockets -->
        <ellipse cx="15" cy="60" rx="6" ry="15" fill="#3a3a3a" stroke="#555" stroke-width="1"/>
        <ellipse cx="85" cy="60" rx="6" ry="15" fill="#3a3a3a" stroke="#555" stroke-width="1"/>
        <!-- Front pocket -->
        <rect x="30" y="50" width="40" height="25" rx="5" fill="#3a3a3a" stroke="#555" stroke-width="1"/>
        <!-- Zipper -->
        <line x1="35" y1="55" x2="65" y2="55" stroke="#888" stroke-width="2"/>
    </svg>
    """
    
    # Convert SVG to base64
    import base64
    backpack_b64 = base64.b64encode(backpack_svg.encode()).decode()
    
    css = f"""
    <style>
    .stApp {{
        background-color: black;
        background-image: url("data:image/svg+xml;base64,{backpack_b64}");
        background-repeat: repeat;
        background-size: 150px 180px;
        background-position: center;
        background-attachment: fixed;
        opacity: 1;
    }}
    
    .main .block-container {{
        background-color: rgba(0, 0, 0, 0.85);
        padding: 2rem;
        border-radius: 10px;
        border: 2px solid #333;
        margin-top: 1rem;
        backdrop-filter: blur(2px);
    }}
    
    h1, h2, h3, p, div, span, .stMarkdown {{
        color: yellow !important;
        text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.8) !important;
    }}
    
    .stNumberInput > div > div > input {{
        background-color: rgba(51, 51, 51, 0.9) !important;
        color: yellow !important;
        border: 1px solid yellow !important;
    }}
    
    .stMetric {{
        background-color: rgba(17, 17, 17, 0.9) !important;
        border: 1px solid #333 !important;
        color: yellow !important;
    }}
    
    .stMetric > div > div {{
        color: yellow !important;
    }}
    </style>
    """
    st.markdown(css, unsafe_allow_html=True)

def calculate_calories_burned(body_weight_kg, distance_km, carried_weight_kg, rucking_speed_kmh, time_hours):
    """
    Calculate calories burned during rucking using metabolic equations.
    
    Args:
        body_weight_kg (float): Body weight in kilograms
        distance_km (float): Distance covered in kilometers
        carried_weight_kg (float): Additional weight carried in kilograms
        rucking_speed_kmh (float): Rucking speed in km/hr
        time_hours (float): Time spent rucking in hours
    
    Returns:
        float: Estimated calories burned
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
    
    # Adjusted MET value accounting for additional weight and terrain
    adjusted_met = base_met * weight_factor * terrain_factor
    
    # Calories = MET × weight in kg × time in hours
    calories_burned = adjusted_met * body_weight_kg * time_hours
    
    return calories_burned

def kg_to_lbs(kg):
    """Convert kilograms to pounds"""
    return kg * 2.20462

def km_to_miles(km):
    """Convert kilometers to miles"""
    return km * 0.621371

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
    
    st.title("🎒 NS Morning Ruck Calorie Counter")
    st.markdown("""
    **Best way to begin the day!** Approx 5 km, approx 1 hr on foot. No one fails, everyone wins.
    
    **Meet @ gym** Bring: backpack, towel, outdoor shoes
    
    ✓ Optimal zone two cardio ✓ Vital morning sunlight
    """)
    st.markdown("---")
    st.markdown("Estimate calories burned during rucking based on your body weight, distance covered, and weight carried.")
    
    # Create two columns for better layout
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("Input Parameters")
        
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
        
        # Real-time calculation
        is_valid, error_message = validate_inputs(body_weight, distance, carried_weight, rucking_time)
        
        if is_valid:
            calories = calculate_calories_burned(body_weight, distance, carried_weight, rucking_speed, rucking_time)
            
            # Display results
            st.subheader("📊 Results")
            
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
            
            # Main result
            st.metric(
                label="Estimated Calories Burned",
                value=f"{calories:.0f} cal",
                help="Estimated calories burned during your ruck"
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
                st.metric(
                    label="Load Percentage",
                    value=f"{weight_ratio:.1f}%",
                    help="Carried weight as percentage of body weight"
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
                calories_per_km = calories / distance
                st.metric(
                    label="Calories per km",
                    value=f"{calories_per_km:.0f} cal/km",
                    help="Calories burned per kilometer"
                )
            
            with col_met5:
                calories_per_hour = calories / rucking_time
                st.metric(
                    label="Calories per hour",
                    value=f"{calories_per_hour:.0f} cal/h",
                    help="Calories burned per hour"
                )
            
            with col_met6:
                pace_min_km = 60 / pace_kmh
                st.metric(
                    label="Pace (min/km)",
                    value=f"{pace_min_km:.1f} min/km",
                    help="Minutes per kilometer"
                )
            
        else:
            st.error(f"❌ Input Error: {error_message}")
    
    with col2:
        st.subheader("🔄 Unit Conversions")
        
        if body_weight > 0:
            st.write(f"**Body Weight:**")
            st.write(f"{body_weight:.1f} kg = {kg_to_lbs(body_weight):.1f} lbs")
        
        if distance > 0:
            st.write(f"**Distance:**")
            st.write(f"{distance:.1f} km = {km_to_miles(distance):.1f} miles")
        
        if carried_weight > 0:
            st.write(f"**Carried Weight:**")
            st.write(f"{carried_weight:.1f} kg = {kg_to_lbs(carried_weight):.1f} lbs")
    
    # Information section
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
    
    # Footer
    st.markdown("---")
    st.markdown("*Note: This calculator provides estimates based on general metabolic equations. Individual results may vary based on fitness level, terrain, pace, and other factors.*")

if __name__ == "__main__":
    main()
