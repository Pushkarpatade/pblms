!pip install gradio -q
!pip install kagglehub -q

import gradio as gr
import random
import kagglehub
import os
import urllib.parse  # <-- 1. ADDED THIS IMPORT

# --- 1. Load and Show Kaggle Dataset Path ---
print("Attempting to download Kaggle dataset metadata...")
try:
    path = kagglehub.dataset_download("vipoooool/new-plant-diseases-dataset")
    print(f"✅ Success! Kaggle Dataset is located at: {path}")
    print("You can point to this path during your demo.")
except Exception as e:
    print(f"Could not download Kaggle dataset. This is okay for the demo, but check your internet or Kaggle API key. Error: {e}")
    path = "/fake/path/for/demo" 

print("-" * 50)


# --- 2. Our "Database" of Solutions & Products ---
# The database is UNCHANGED, but we will no longer use the "purchase_link" field.
# We will generate the link from "recommended_product" instead.

solution_database = {
    "Apple___Apple_scab": {
        "disease_name": "Apple Scab",
        "severity": "High",
        "disease_type": "Fungal",
        "disease_cause": "Fungus *Venturia inaequalis*",
        "spread_by": "Wind, rain splash, infected debris",
        "affected_parts": "Leaves, fruit, blossoms, twigs",
        "risk_factors": "Cool, wet spring weather (9-18°C), high humidity, unpruned trees",
        "solution_details": "Apple Scab is a fungal disease. \n1. Prune and destroy infected leaves and branches. \n2. Apply a fungicide. \n3. Ensure good air circulation.",
        "suggested_fertilizer": "Balanced NPK (10-10-10) with added Potassium (K) to boost tree vigor.",
        "recommended_product": "Bonide Immunox Fungicide Concentrate",
        "purchase_link": "https://www.amazon.com/Spectracide-51000-Immunox-Fungicide-Concentrate/dp/B0035H0RA8/", # This is NOT used anymore
        "estimated_cost": "₹1200 - ₹1600 INR",
        "biological_control": "Promote beneficial soil microbes (e.g., *Trichoderma*) that can outcompete the scab fungus.",
        "preventative_measures": "Plant scab-resistant apple varieties. Rake and destroy fallen leaves in autumn to reduce fungal spores.",
        "chemical_treatment_details": "Use a fungicide with Myclobutanil. Apply at pink bud stage, again at petal fall, and then every 10-14 days if wet.",
        "param_11": "Check soil pH for acidity",
        "param_12": "Water at base, not on leaves",
        "param_13": "Monitor weekly during wet season"
    },
    "Tomato___Late_blight": {
        "disease_name": "Tomato Late Blight",
        "severity": "Critical",
        "disease_type": "Oomycete (Water Mold)",
        "disease_cause": "Oomycete *Phytophthora infestans*",
        "spread_by": "Wind-blown spores, infected transplants, rain splash",
        "affected_parts": "Leaves, stems, fruit (tomato), tubers (potato)",
        "risk_factors": "Cool, wet weather, high humidity (>90%), lingering moisture",
        "solution_details": "Late Blight is a very serious water mold. \n1. Remove and destroy all infected plants immediately (do not compost). \n2. Apply a copper-based fungicide. \n3. Water at the base of the plant.",
        "suggested_fertilizer": "Low-Nitrogen, High-Phosphorus fertilizer (e.g., 5-10-10) to promote fruit, not foliage.",
        "recommended_product": "Bonide Copper Fungicide (Liquid)",
        "purchase_link": "https://www.amazon.com/Bonide-811-Copper-Fungicide-473ml/dp/B0001AUF8K/", # This is NOT used anymore
        "estimated_cost": "₹960 - ₹1440 INR",
        "biological_control": "Apply a bio-fungicide containing *Bacillus subtilis* (e.g., Serenade) as a preventative.",
        "preventative_measures": "Space plants 2-3 feet apart for air circulation. Avoid overhead watering. Plant resistant varieties if available.",
        "chemical_treatment_details": "Apply Copper (Copper Hydroxide) fungicide *before* symptoms appear. Re-apply every 7 days in wet weather.",
        "param_11": "Ensure > 6 hours of sun",
        "param_12": "Mulch at base to prevent splash-up",
        "param_13": "Monitor local blight forecasts"
    },
    "Corn_(maize)___Common_rust_": {
        "disease_name": "Corn Common Rust",
        "severity": "Medium",
        "disease_type": "Fungal",
        "disease_cause": "Fungus *Puccinia sorghi*",
        "spread_by": "Wind-blown spores (can travel long distances)",
        "affected_parts": "Primarily leaves (pustules on upper and lower surfaces)",
        "risk_factors": "Moderate temperatures (16-23°C), high humidity, dew on leaves",
        "solution_details": "Common Rust is a fungal disease. \n1. Plant resistant hybrid varieties. \n2. Apply a foliar fungicide if detected early in high-value sweet corn. \n3. Good field sanitation.",
        "suggested_fertilizer": "Standard Nitrogen application as per soil test. Ensure adequate Potassium (K) levels, as K helps with disease resistance.",
        "recommended_product": "Southern Ag Liquid Copper Fungicide",
        "purchase_link": "https://www.amazon.com/Southern-Ag-Liquid-Copper-Fungicide/dp/B0052NL4FK/", # This is NOT used anymore
        "estimated_cost": "₹1600 - ₹2000 INR (small scale)",
        "biological_control": "Not a primary method for rust. Focus on resistant varieties.",
        "preventative_measures": "Plant resistant hybrids (most effective). Rotate crops. Plow under infected crop debris after harvest.",
        "chemical_treatment_details": "Use a fungicide with Azoxystrobin or Propiconazole. Apply when rust pustules first appear.",
        "param_11": "Rotate crops next season",
        "param_12": "Avoid overhead irrigation",
        "param_13": "Choose resistant seed hybrids"
    },
    "Potato___Early_blight": {
        "disease_name": "Potato Early Blight",
        "severity": "Medium",
        "disease_type": "Fungal",
        "disease_cause": "Fungus *Alternaria solani*",
        "spread_by": "Rain splash, wind, insects, infected debris",
        "affected_parts": "Leaves (creates 'target' or 'bullseye' spots), stems, tubers",
        "risk_factors": "Warm, humid weather, plant stress (poor nutrition, drought)",
        "solution_details": "Fungal disease causing 'target' spots on leaves. \n1. Remove and destroy infected lower leaves. \n2. Water at the base of the plant. \n3. Harvest tubers as soon as they are mature.",
        "suggested_fertilizer": "Seaweed/Kelp-based fertilizer to reduce plant stress and boost defenses.",
        "recommended_product": "Garden Safe Brand Fungicide (Neem Oil)",
        "purchase_link": "https://www.amazon.com/Garden-Safe-Fungicide-Concentrate-16-Ounce/dp/B001B1252C/", # This is NOT used anymore
        "estimated_cost": "₹1100 - ₹1500 INR",
        "biological_control": "Use bio-fungicides with *Trichoderma* species to protect roots and lower stems.",
        "preventative_measures": "Rotate crops (do not plant tomatoes/potatoes in same spot for 3 years). Use certified disease-free seed potatoes. Mulch heavily.",
        "chemical_treatment_details": "Apply fungicides like Chlorothalonil *before* disease is severe. Alternate with copper-based sprays.",
        "param_11": "Remove all plant debris after harvest",
        "param_12": "Ensure good soil drainage",
        "param_13": "Monitor older leaves first"
    },
    "Grape___Black_rot": {
        "disease_name": "Grape Black Rot",
        "severity": "High",
        "disease_type": "Fungal",
        "disease_cause": "Fungus *Guignardia bidwellii*",
        "spread_by": "Rain splash (spores from mummies, canes, leaves)",
        "affected_parts": "Leaves, shoots, berries (which turn into hard, black 'mummies')",
        "risk_factors": "Warm, wet, humid conditions, poor air circulation, nearby wild grapes",
        "solution_details": "A serious fungal disease. \n1. Remove and destroy all mummified berries from last season. \n2. Prune out infected canes. \n3. Rake and remove infected leaves.",
        "suggested_fertilizer": "Compost-based fertilizer in spring. Do not over-fertilize with Nitrogen, which encourages leaf growth.",
        "recommended_product": "Monterey Complete Disease Control (Bimic)",
        "purchase_link": "https://www.amazon.com/Monterey-LG3174-Complete-Disease-Control/dp/B01N2RGNBQ/", # This is NOT used anymore
        "estimated_cost": "₹1800 - ₹2400 INR",
        "biological_control": "Spray with *Bacillus subtilis* (e.g., Serenade) starting at bud break as a preventative.",
        "preventative_measures": "Choose a sunny, open site with good air flow. Prune vines for good air circulation. Clean up all plant debris in fall.",
        "chemical_treatment_details": "Apply fungicides (e.g., Mancozeb or Myclobutanil) just before bloom, just after bloom, and 10-14 days later.",
        "param_11": "Improve air circulation via pruning",
        "param_12": "Remove nearby wild grapes",
        "param_13": "Destroy mummified fruit"
    },
    "Tomato___Root_Knot_Nematode": {
        "disease_name": "Tomato Root-Knot Nematode",
        "severity": "High",
        "disease_type": "Parasitic (Nematode)",
        "disease_cause": "Nematode (*Meloidogyne* spp.)",
        "spread_by": "Infected soil, water runoff, dirty tools, infected transplants",
        "affected_parts": "Roots (causes galls/knots), stunts whole plant, causes wilting",
        "risk_factors": "Sandy soil, warm temperatures, previous infection in the soil",
        "solution_details": "Difficult to control. \n1. Remove and destroy infected plants *and* soil. \n2. Do not plant tomatoes here for 3-4 years. \n3. Solarize the soil in summer (cover with clear plastic).",
        "suggested_fertilizer": "High-compost/organic matter to improve soil health. Balanced NPK to support remaining roots.",
        "recommended_product": "Monterey Nematode Control (Nema-Gone)",
        "purchase_link": "https://www.amazon.com/Monterey-LG6180-Nematode-Control-Liquid/dp/B00J1J6FOS/", # This is NOT used anymore
        "estimated_cost": "₹2000 - ₹3000 INR",
        "biological_control": "Introduce beneficial nematodes (*Steinernema feltiae*) which prey on harmful ones. Plant Marigolds as a trap crop.",
        "preventative_measures": "Plant 'Nematode-Resistant' (VFN) tomato varieties. Sanitize all tools. Do not move soil from infected areas.",
        "chemical_treatment_details": "Apply a nematicide *before* planting as a soil fumigant. Post-planting treatment is often ineffective.",
        "param_11": "Check roots of nearby plants for galls.",
        "param_12": "Sanitize all gardening tools after use.",
        "param_13": "Improve soil organic matter."
    },
    "Corn___Stalk_Rot": {
        "disease_name": "Corn Stalk Rot (Anthracnose)",
        "severity": "Critical",
        "disease_type": "Fungal",
        "disease_cause": "Fungus (*Colletotrichum graminicola*)",
        "spread_by": "Infected residue (stalks) in soil, rain splash, wind",
        "affected_parts": "Stalks (internal rot, lodging/falling over), leaves (lesions)",
        "risk_factors": "High plant density, poor nutrition (low K), insect damage, mid-season stress (drought)",
        "solution_details": "No cure once infected. \n1. Harvest as early as possible to prevent 'lodging'. \n2. Rotate crops away from corn for 1-2 years. \n3. Plow under residue to help it decompose.",
        "suggested_fertilizer": "Ensure balanced Potassium (K) as it's key for stalk strength. Avoid excessive Nitrogen (N) late in season.",
        "recommended_product": "Bio-enhanced Compost (Soil Amendment)",
        "purchase_link": "https://www.amazon.com/Worm-Gold-Plus-Choice-Castings/dp/B004X4S6P0/", # This is NOT used anymore
        "estimated_cost": "₹1500 - ₹2500 INR",
        "biological_control": "Use seed treatments with *Trichoderma* or *Bacillus* strains to protect young roots and promote vigor.",
        "preventative_measures": "Plant stalk-rot resistant hybrids. Manage insect borers (they create wounds). Avoid plant stress and over-population.",
        "chemical_treatment_details": "Foliar fungicides applied earlier (for leaf blight) *may* reduce some stalk rot, but it's not a direct cure for stalk infection.",
        "param_11": "Test stalks for weakness ('push test').",
        "param_12": "Rotate with non-host crops (e.g., soybeans).",
        "param_13": "Manage corn borer infestations."
    }
}

# --- 3. The (Simulated) AI Model Function ---
# --- *** THIS IS THE UPDATED FUNCTION *** ---

def analyze_plant(uploaded_image):
    # Simulate AI analysis
    print("AI Model is 'analyzing' the image...")
    
    # Randomly pick one of the diseases from our database
    disease_key = random.choice(list(solution_database.keys()))
    
    # Get all the parameters from the database using the random key
    result = solution_database[disease_key]
    
    # --- NEW DYNAMIC LINK GENERATION ---
    # 1. Get the product name from the database
    product_name = result["recommended_product"]
    
    # 2. Create a Google Search query. Using quotes "" makes the search exact.
    query = f'buy "{product_name}"'
    
    # 3. URL-encode the query to make it a valid, safe link (e.g., spaces become %20)
    safe_query = urllib.parse.quote_plus(query)
    
    # 4. Create the final, unbreakable Google link
    google_search_link = f"https://www.google.com/search?q={safe_query}"
    
    # 5. Create the Markdown for the UI. Notice the new button text.
    product_link_md = f"**Purchase Link:** [Click to Search Online Stores]({google_search_link})"
    # --- END OF NEW PART ---

    # Format the solution details with a heading
    solution_md = f"**How to Fix It:** \n{result['solution_details']}"
    
    # Return all 18 parameters to the output fields
    return (
        "Analysis Complete. See results below.",
        result["disease_name"],
        result["severity"],
        solution_md,
        result["suggested_fertilizer"],
        result["biological_control"],
        result["preventative_measures"],
        result["chemical_treatment_details"],
        result["recommended_product"],
        product_link_md,  # <-- This is now our new, dynamic, safe link
        result["estimated_cost"],
        result["param_11"],
        result["param_12"],
        result["param_13"],
        result["disease_type"],
        result["disease_cause"],
        result["spread_by"],
        result["affected_parts"],
        result["risk_factors"]
    )

# --- 4. The Gradio Web App Frontend ---
# (This section is UNCHANGED from your previous code)

# Define the text for the "About Us" and "How It Works" pages
about_us_text = """
## 🌿 About PlantGuard AI
**Our mission is to empower farmers and home gardeners with accessible, cutting-edge technology to protect their crops and increase yield.**

We provide an instant solution to detect plant diseases from a simple photograph. But we don't just stop at detection. 
Our system provides a complete, actionable plan for farmers:

* **Instant Detection:** Upload a photo of a leaf, and our AI model identifies the disease.
* **Actionable Solutions:** We provide step-by-step guides on how to treat the specific disease.
* **Fertilizer Suggestions:** We recommend the right fertilizers to help your plant recover.
* **Product Recommendations:** We link you directly to products you can buy online, including estimated costs.

Our business is built on helping you succeed.
"""

how_it_works_text = f"""
## 💡 How This App Works (The Full AI Pipeline)

This demo shows the complete user experience. Here is the 3-step process that powers the real application.

### Step 1: Loading the Kaggle Dataset
First, we load the official dataset. We use the `kagglehub` library to download the **'vipoooool/new-plant-diseases-dataset'**.
The console output at the start of the app shows the exact path where this data is stored:
`{path}`
This gives us thousands of images of healthy and diseased plants to train our AI.

### Step 2: (Offline) Training the Advanced AI Model
We don't use the whole dataset live. Instead, we use it *offline* to train an **advanced multimodal deep learning model** (like a Vision Transformer or CNN).
* This "brain" learns to recognize the visual patterns of each disease from the Kaggle images.
* This training takes many hours on powerful GPUs.
* The final result is a single "model" file (e.g., `model.h5`) that contains all this knowledge.

### Step 3: (Online) Using the Model in This App
This web app loads the single, pre-trained "model" file from Step 2.
1.  You upload a photo.
2.  The app sends it to the "model brain".
3.  The model outputs just the disease name (e.g., `"Tomato___Late_blight"`).
4.  Our app uses this name to look up all 18 parameters (solution, fertilizer, product links) from our database and show them to you.

*(This demo uses a "simulated" model that picks a random disease to show the full interface.)*

---

## 🚀 Future Vision: Advanced LLM Integration

Our next steps involve using **Large Language Models (LLMs)** to make the app even smarter:

* **LLM for Dynamic Price Detection:** Instead of a fixed "Estimated Cost," we will use an LLM. When a product is recommended (e.g., "Bonide Copper Fungicide"), the LLM will:
    1.  Perform a real-time web search for that product on e-commerce sites (just like the "Click to Search" link).
    2.  Analyze those search results to find the most accurate, current price.
    3.  Display that live price to the user.

* **LLM for Solution Generation:** The LLM can also read the "Chemical Treatment" and "Biological Control" data to write a more natural, conversational step-by-step guide for the user.
"""

# --- NEW DESIGN PART ---
# (This section is UNCHANGED)

plant_theme = gr.themes.Default(
    primary_hue="green",
    secondary_hue="blue",
    neutral_hue="stone",
    font=[gr.themes.GoogleFont("Poppins"), "ui-sans-serif", "system-ui", "sans-serif"],
).set(
    block_background_fill="white",
    block_border_width="1px",
    block_shadow="*shadow_drop_lg",
    block_radius="*radius_xl",
    button_primary_background_fill="*primary_500",
    button_primary_background_fill_hover="*primary_600",
)

app_css = """
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700&display=swap');

body {
    background: linear-gradient(to bottom, #E6F3E6 0%, #FFFFFF 50%);
}
h1 {
    font-family: 'Poppins', sans-serif;
    font-weight: 700;
    font-size: 3.5rem !important;
    color: #225722;
    text-align: center;
    padding-top: 1rem;
    padding-bottom: 0rem;
    margin-bottom: 0px !important;
}
.subtitle {
    font-family: 'Poppins', sans-serif;
    font-size: 1.1rem;
    color: #4A4A4A;
    text-align: center;
    margin-top: -10px;
    padding-bottom: 1rem;
}
h3 {
    font-family: 'Poppins', sans-serif !important;
    font-weight: 600 !important;
    color: #333 !important;
}
.gr-button-primary {
    font-weight: 600 !important;
}
"""

# --- Gradio UI Layout ---
# (This section is UNCHANGED)
with gr.Blocks(theme=plant_theme, title="PlantGuard AI", css=app_css) as demo:
    gr.Markdown(
        """
        <h1 class="title">PlantGuard AI</h1>
        <p class="subtitle">Your Personal Plant Disease Specialist</p>
        """
    )
    
    with gr.Tabs():
        with gr.TabItem("Home: Detect Disease"):
            with gr.Row(variant="panel"):
                with gr.Column(scale=1):
                    gr.Markdown("### 🌿 Welcome!")
                    gr.Markdown("Take care of your plants. Discover instant solutions for diseases. Just upload a photo to get started.")
                
                with gr.Column(scale=1):
                    input_image = gr.Image(type="pil", label="Upload Plant Image (Leaf, Stem, or Root)")
                    analyze_button = gr.Button("🌿 Analyze Plant", variant="primary", scale=1)
                
                with gr.Column(scale=1):
                    gr.Markdown("### 💡 Quick Tips")
                    gr.Markdown("1. Use clear, focused photos.\n2. Show the diseased part (leaf, stem, or root) up close.\n3. Ensure good lighting.")
            
            gr.Markdown("---")
            status_box = gr.Textbox(label="Analysis Status", placeholder="Click 'Analyze' to begin...", interactive=False)
            gr.Markdown("### 🔬 In-Depth Analysis Results")
            
            with gr.Row(variant="panel"):
                with gr.Column(scale=2):
                    gr.Markdown("### 🦠 Disease Details")
                    with gr.Row():
                        out_1_disease_name = gr.Textbox(label="Disease Detected", interactive=False)
                        out_2_severity = gr.Textbox(label="Severity Level", interactive=False)
                    with gr.Row():
                        out_14_disease_type = gr.Textbox(label="Disease Type", interactive=False)
                        out_15_disease_cause = gr.Textbox(label="Causal Agent", interactive=False)
                    with gr.Row():
                        out_16_spread_by = gr.Textbox(label="Spread By", interactive=False)
                        out_17_affected_parts = gr.Textbox(label="Affected Plant Parts", interactive=False)
                    out_18_risk_factors = gr.Textbox(label="Key Risk Factors", interactive=False, lines=2)

                    gr.Markdown("### 🩺 Treatment & Solution")
                    out_3_solution = gr.Markdown(label="Recommended Solution")
                    out_5_preventative = gr.Textbox(label="Preventative Measures", interactive=False, lines=3)
                    out_7_chemical = gr.Textbox(label="Chemical Treatment Details", interactive=False, lines=3)
                    out_6_biological = gr.Textbox(label="Biological Controls", interactive=False, lines=3)

                with gr.Column(scale=1):
                    gr.Markdown("### 🛍️ Products & Fertilizers")
                    out_8_product = gr.Textbox(label="Recommended Product", interactive=False)
                    out_10_cost = gr.Textbox(label="Estimated Treatment Cost (INR)", interactive=False)
                    out_9_product_link = gr.Markdown(label="Buy Product")
                    
                    gr.Markdown("### 🌱 Soil & Nutrition")
                    out_4_fertilizer = gr.Textbox(label="Suggested Fertilizer", interactive=False, lines=3)

                    gr.Markdown("### 📝 Additional Pro-Tips")
                    out_11_custom_1 = gr.Textbox(label="Pro-Tip 1", interactive=False)
                    out_12_custom_2 = gr.Textbox(label="Pro-Tip 2", interactive=False)
                    out_13_custom_3 = gr.Textbox(label="Pro-Tip 3", interactive=False)

        with gr.TabItem("How It Works"):
            gr.Markdown(how_it_works_text)

        with gr.TabItem("About Us"):
            gr.Markdown(about_us_text)
            gr.Image(
                "https://images.pexels.com/photos/1102915/pexels-photo-1102915.jpeg",
                 label="Our Mission"
            )
            
    # --- Link the Button to the Function ---
    # (This is UNCHANGED)
    analyze_button.click(
        fn=analyze_plant,
        inputs=input_image,
        outputs=[
            status_box,
            out_1_disease_name, 
            out_2_severity, 
            out_3_solution,
            out_4_fertilizer,
            out_6_biological,
            out_5_preventative,
            out_7_chemical,
            out_8_product,
            out_9_product_link,  # This output now receives the new Google link
            out_10_cost,
            out_11_custom_1,
            out_12_custom_2,
            out_13_custom_3,
            out_14_disease_type,
            out_15_disease_cause,
            out_16_spread_by,
            out_17_affected_parts,
            out_18_risk_factors
        ]
    )

# Launch the app!
print("Starting the Web Application...")
print("Your app will be running shortly. Look for the public 'share' link in the output.")
demo.launch(debug=True, share=True)