class InfermedicaAPI:
    def __init__(self, api_key):
        self.api_key = api_key
        self.base_url = "https://api.infermedica.com/v3"

    def check_symptoms(self, symptoms):
        """
        Check symptoms against the Infermedica API and return relevant health advice.
        
        Args:
            symptoms (list): A list of symptoms reported by the user.
        
        Returns:
            dict: A dictionary containing health advice based on the symptoms.
        """
        url = f"{self.base_url}/symptoms"
        headers = {
            "Content-Type": "application/json",
            "App-Id": self.api_key,
            "App-Key": self.api_key
        }
        data = {
            "symptoms": [{"id": symptom} for symptom in symptoms]
        }
        
        try:
            response = requests.post(url, json=data, headers=headers)
            response.raise_for_status()  # Raise an error for bad responses
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Error checking symptoms: {e}")
            return {"error": "Unable to fetch health advice at this time."}

    def get_health_advice(self, user_symptoms):
        """
        Get health advice based on user-reported symptoms.
        
        Args:
            user_symptoms (list): A list of symptoms reported by the user.
        
        Returns:
            str: A string containing health advice.
        """
        advice_response = self.check_symptoms(user_symptoms)
        if "error" in advice_response:
            return advice_response["error"]
        
        # Process the response to extract relevant advice
        advice = "Based on your symptoms, here are some recommendations: "
        for symptom in advice_response.get("symptoms", []):
            advice += f"\n- {symptom.get('name')}: {symptom.get('advice', 'No specific advice available.')}"
        
        return advice.strip()