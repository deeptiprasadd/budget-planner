import pandas as pd


def recommend_trip(monthly_savings):
    """
    Finds affordable trips from a database based on the user's monthly savings.
    
    Note: This is a legacy logic used before the AI integration, but still useful 
    for calculating affordability thresholds. It assumes a trip cost can be up 
    to 4 times the monthly savings.
    
    Args:
        monthly_savings (float): The amount the user saves each month.
        
    Returns:
        pd.DataFrame: A filtered list of affordable trips.
    """

    # Load the trip cost database which contains columns like 'destination' and 'avg_cost'
    trips = pd.read_csv("data/trip_costs.csv")

    # Filter trips where the average cost is within 4 months of savings
    affordable = trips[trips["avg_cost"] <= monthly_savings * 4]

    return affordable