import random
from urllib.parse import quote_plus

class TicketScraper:
    @staticmethod
    def get_data(from_city, to_city):
        try:
            # Şəhər adlarını URL formatına salırıq
            from_clean = from_city.strip().lower()
            to_clean = to_city.strip().lower()
            from_encoded = quote_plus(from_clean)
            to_encoded = quote_plus(to_clean)

            base_price = random.randint(180, 400)
            
            data = [
                {
                    "airline": "Google Flights",
                    "price": base_price, 
                    "time": "Dinamik",
                    "link": f"https://www.google.com/search?q=google+flights+from+{from_encoded}+to+{to_encoded}"
                },
                {
                    "airline": "AZAL",
                    "price": base_price + 25, 
                    "time": "Müxtəlif", 
                    "link": f"https://www.google.com/search?q=azal+flight+from+{from_encoded}+to+{to_encoded}"
                },
                {
                    "airline": "Pegasus",
                    "price": base_price - 50, 
                    "time": "20:10", 
                    "link": f"https://www.google.com/search?q=pegasus+flight+from+{from_encoded}+to+{to_encoded}"
                }
            ]
            
            return data
            
        except Exception as e:
            print(f"Skraper xetasi: {e}")
            return []