import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.ensemble import RandomForestRegressor
import pickle

class CropYieldPredictor:
    def __init__(self):
        self.model = RandomForestRegressor(n_estimators=100, random_state=42)
        self.scaler = StandardScaler()
        self.crop_encoder = LabelEncoder()
        self.fertilizer_encoder = LabelEncoder()
        self.state_encoder = LabelEncoder()
        self.season_encoder = LabelEncoder()
        
        # Predefined fertilizer labels to handle unseen ones
        self.fertilizer_labels = ["Nitrogen", "Phosphorus", "Potassium", "NPK", "Organic", 
                                  "Urea", "DAP", "MOP", "Zinc Sulfate", "Potash", 
                                  "Ammonium Sulfate", "Phosphoric Acid", "Calcium Nitrate"]
        self.fertilizer_encoder.fit(self.fertilizer_labels)
        
    def prepare_sample_data(self):
        # Generate sample data for training
        np.random.seed(42)
        n_samples = 1000
        
        states = ["Andhra Pradesh","kerala" ,"Bihar", "Gujarat", "Haryana", "Karnataka", 
                  "Madhya Pradesh", "Maharashtra", "Punjab", "Rajasthan", 
                  "Tamil Nadu", "Telangana", "Uttar Pradesh", "West Bengal",
                  "kollam"]
        
        seasons = ["summer", "Rainy","spring", "winter"]
        crops = ["Rice", "Wheat", "Cotton", "Sugarcane", "Maize", "Pulses", "Millets", "Oilseeds"]
        fertilizers = self.fertilizer_labels  # Use the predefined list
        
        data = {
            'state': np.random.choice(states, n_samples),
            'season': np.random.choice(seasons, n_samples),
            'crop': np.random.choice(crops, n_samples),
            'fertilizer': np.random.choice(fertilizers, n_samples),
            'pesticide_usage': np.random.uniform(0, 100, n_samples),
            'cultivated_area': np.random.uniform(1, 1000, n_samples),
            'annual_rainfall': np.random.uniform(500, 2000, n_samples),
            'yield': np.zeros(n_samples)
        }
        
        # Create synthetic relationship
        df = pd.DataFrame(data)
        df['yield'] = (
            df['cultivated_area'] * 0.3 +
            df['annual_rainfall'] * 0.2 +
            df['pesticide_usage'] * 0.1 +
            np.random.normal(0, 10, n_samples)
        )
        
        return df
        
    def train(self, df=None):
        if df is None:
            df = self.prepare_sample_data()
            
        # Encode categorical variables
        X = df.copy()
        X['state'] = self.state_encoder.fit_transform(X['state'])
        X['season'] = self.season_encoder.fit_transform(X['season'])
        X['crop'] = self.crop_encoder.fit_transform(X['crop'])
        X['fertilizer'] = self.fertilizer_encoder.transform(X['fertilizer'])
        
        # Prepare features and target
        features = ['state', 'season', 'crop', 'fertilizer', 'pesticide_usage', 'cultivated_area', 'annual_rainfall']
        X = X[features]
        y = df['yield']
        
        # Scale features
        X = self.scaler.fit_transform(X)
        
        # Train model
        self.model.fit(X, y)
        
    def predict(self, state, season, crop, fertilizer, pesticide_usage, cultivated_area, annual_rainfall):
        # Prepare input data
        try:
            fertilizer_encoded = self.fertilizer_encoder.transform([fertilizer])[0]
        except ValueError:
            fertilizer_encoded = -1  # Handle unseen fertilizers gracefully
        
        X = np.array([[
            self.state_encoder.transform([state])[0],
            self.season_encoder.transform([season])[0],
            self.crop_encoder.transform([crop])[0],
            fertilizer_encoded,
            pesticide_usage,
            cultivated_area,
            annual_rainfall
        ]])
        
        # Scale input
        X = self.scaler.transform(X)
        
        # Make prediction
        return self.model.predict(X)[0]

    def save_model(self, filename='crop_model.pkl'):
        with open(filename, 'wb') as f:
            pickle.dump({
                'model': self.model,
                'scaler': self.scaler,
                'state_encoder': self.state_encoder,
                'season_encoder': self.season_encoder,
                'crop_encoder': self.crop_encoder,
                'fertilizer_encoder': self.fertilizer_encoder
            }, f)
    
    def load_model(self, filename='crop_model.pkl'):
        with open(filename, 'rb') as f:
            data = pickle.load(f)
            self.model = data['model']
            self.scaler = data['scaler']
            self.state_encoder = data['state_encoder']
            self.season_encoder = data['season_encoder']
            self.crop_encoder = data['crop_encoder']
            self.fertilizer_encoder = data['fertilizer_encoder']