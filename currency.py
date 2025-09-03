import requests
import json
from datetime import datetime

def get_exchange_rate(base_currency, target_currency, api_key=None):
    """
    Get real-time exchange rate between two currencies.
    
    Args:
        base_currency (str): The base currency code (e.g., 'USD', 'EUR')
        target_currency (str): The target currency code (e.g., 'JPY', 'GBP')
        api_key (str, optional): API key for exchange rate service
    
    Returns:
        float: Exchange rate or None if error occurs
    """
    # Free API endpoint (no key required)
    if api_key:
        url = f"https://api.exchangerate-api.com/v4/latest/{base_currency}?api_key={api_key}"
    else:
        url = f"https://api.exchangerate-api.com/v4/latest/{base_currency}"
    
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        
        data = response.json()
        
        if target_currency in data['rates']:
            return data['rates'][target_currency]
        else:
            print(f"Error: Currency {target_currency} not found in available rates")
            return None
            
    except requests.exceptions.RequestException as e:
        print(f"Network error: {e}")
        return None
    except json.JSONDecodeError:
        print("Error: Invalid JSON response")
        return None
    except KeyError:
        print("Error: Invalid response format")
        return None

def convert_currency(amount, base_currency, target_currency, api_key=None):
    """
    Convert amount from base currency to target currency.
    
    Args:
        amount (float): Amount to convert
        base_currency (str): Base currency code
        target_currency (str): Target currency code
        api_key (str, optional): API key for exchange rate service
    
    Returns:
        float: Converted amount or None if error occurs
    """
    rate = get_exchange_rate(base_currency, target_currency, api_key)
    
    if rate is not None:
        converted_amount = amount * rate
        return converted_amount
    else:
        return None

def get_available_currencies(base_currency='USD'):
    """
    Get list of available currencies for conversion.
    
    Args:
        base_currency (str): Base currency to check rates for
    
    Returns:
        list: List of available currency codes or None if error
    """
    url = f"https://api.exchangerate-api.com/v4/latest/{base_currency}"
    
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        
        data = response.json()
        return list(data['rates'].keys())
        
    except requests.exceptions.RequestException as e:
        print(f"Network error: {e}")
        return None
    except json.JSONDecodeError:
        print("Error: Invalid JSON response")
        return None

def real_time_currency_converter():
    """
    Interactive real-time currency converter with user input.
    """
    print("=== Real-Time Currency Converter ===")
    print("Getting available currencies...")
    
    # Get available currencies
    currencies = get_available_currencies()
    
    if not currencies:
        print("Failed to fetch currency data. Please check your internet connection.")
        return
    
    print(f"Available currencies: {', '.join(currencies[:10])}... (Total: {len(currencies)})")
    
    while True:
        try:
            # Get user input
            amount = float(input("\nEnter amount to convert: "))
            base_currency = input("Enter base currency (e.g., USD, EUR): ").upper().strip()
            target_currency = input("Enter target currency (e.g., EUR, JPY): ").upper().strip()
            
            # Validate currencies
            if base_currency not in currencies:
                print(f"Error: {base_currency} is not a valid currency code")
                continue
            if target_currency not in currencies:
                print(f"Error: {target_currency} is not a valid currency code")
                continue
            
            # Perform conversion
            result = convert_currency(amount, base_currency, target_currency)
            
            if result is not None:
                print(f"\n{amount} {base_currency} = {result:.2f} {target_currency}")
                print(f"Exchange rate: 1 {base_currency} = {get_exchange_rate(base_currency, target_currency):.4f} {target_currency}")
            else:
                print("Conversion failed. Please try again.")
            
            # Ask if user wants to continue
            another = input("\nConvert another amount? (y/n): ").lower().strip()
            if another not in ['y', 'yes']:
                print("Thank you for using the currency converter!")
                break
                
        except ValueError:
            print("Please enter a valid number for the amount.")
        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            break

# Alternative function for batch conversions
def batch_currency_conversion(amounts, base_currency, target_currencies, api_key=None):
    """
    Convert multiple amounts to multiple target currencies.
    
    Args:
        amounts (list): List of amounts to convert
        base_currency (str): Base currency code
        target_currencies (list): List of target currency codes
        api_key (str, optional): API key for exchange rate service
    
    Returns:
        dict: Dictionary with conversion results
    """
    results = {}
    
    # Get rates for all target currencies at once
    url = f"https://api.exchangerate-api.com/v4/latest/{base_currency}"
    
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        for target_currency in target_currencies:
            if target_currency in data['rates']:
                rate = data['rates'][target_currency]
                currency_results = []
                
                for amount in amounts:
                    converted = amount * rate
                    currency_results.append({
                        'original_amount': amount,
                        'converted_amount': converted,
                        'rate': rate
                    })
                
                results[target_currency] = currency_results
            else:
                results[target_currency] = f"Currency {target_currency} not available"
                
        return results
        
    except requests.exceptions.RequestException as e:
        return {'error': f'Network error: {e}'}
    except Exception as e:
        return {'error': f'Unexpected error: {e}'}

# Example usage
if __name__ == "__main__":
    
    # Example 1: Single conversion
    print("Single conversion example:")
    result = convert_currency(100, 'USD', 'EUR')
    if result:
        print(f"100 USD = {result:.2f} EUR")
    
    # Example 2: Get exchange rate
    print("\nExchange rate example:")
    rate = get_exchange_rate('USD', 'JPY')
    if rate:
        print(f"1 USD = {rate:.2f} JPY")
    
    # Example 3: Batch conversion
    print("\nBatch conversion example:")
    batch_result = batch_currency_conversion([10, 50, 100], 'USD', ['EUR', 'GBP', 'JPY'])
    print(json.dumps(batch_result, indent=2))
    
    # Example 4: Interactive converter
    print("\nStarting interactive converter...")
    real_time_currency_converter()