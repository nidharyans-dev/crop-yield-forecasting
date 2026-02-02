fertilizer_data = {
    "Wheat": "Urea",
    "Rice": "NPK",
    "Maize": "DAP",
    "Sugarcane": "Ammonium Sulfate",
    "Cotton": "Potash",
}

def get_fertilizer_recommendation(crop_name):
    """Returns the recommended fertilizer for a given crop."""
    return fertilizer_data.get(crop_name, "No recommendation available")

# Example usage
if __name__ == "__main__":
    crop = input("Enter crop name: ")
    print("Recommended Fertilizer:", get_fertilizer_recommendation(crop))