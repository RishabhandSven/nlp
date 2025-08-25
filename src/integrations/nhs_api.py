import requests

class NHSAPI:
    def __init__(self, base_url):
        self.base_url = base_url

    def get_trimester_advice(self, trimester):
        """
        Fetch trimester-specific advice from the NHS Pregnancy API.

        Args:
            trimester (int): The current trimester of the pregnancy (1, 2, or 3).

        Returns:
            dict: A dictionary containing advice for the specified trimester.
        """
        try:
            response = requests.get(f"{self.base_url}/advice/{trimester}")
            response.raise_for_status()  # Raise an error for bad responses
            return response.json()  # Return the JSON response
        except requests.exceptions.RequestException as e:
            print(f"Error fetching NHS advice: {e}")
            return None  # Return None if there was an error

    def get_general_advice(self):
        """
        Fetch general pregnancy advice from the NHS Pregnancy API.

        Returns:
            dict: A dictionary containing general pregnancy advice.
        """
        try:
            response = requests.get(f"{self.base_url}/advice/general")
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Error fetching general NHS advice: {e}")
            return None

# Example usage:
# nhs_api = NHSAPI("https://api.nhs.uk/pregnancy")
# trimester_advice = nhs_api.get_trimester_advice(1)
# print(trimester_advice)