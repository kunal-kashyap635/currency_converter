from flask import Flask, render_template, request, jsonify
import requests
from datetime import datetime

app = Flask(__name__)

def get_exchange_rate(base_currency, target_currency, api_key):
    """
    Get real-time exchange rate between two currencies.
    """
    url = f"https://api.exchangerate-api.com/v4/latest/{base_currency}?api_key={api_key}"
    
    try:
        response = requests.get(url, timeout=10)
        
        # MY RESPONSE LOOKS LIKE THIS :
        
        # {'provider': 'https://www.exchangerate-api.com', 'WARNING_UPGRADE_TO_V6': 'https://www.exchangerate-api.com/docs/free', 'terms': 'https://www.exchangerate-api.com/terms', 'base': 'USD', 'date': '2025-09-01', 'time_last_updated': 1756684801, 'rates': {'USD': 1, 'AED': 3.67, 'AFN': 68.44, 'ALL': 83.89, 'AMD': 382.52, 'ANG': 1.79, 'AOA': 919.18, 'ARS': 1323.83, 'AUD': 1.53, 'AWG': 1.79, 'AZN': 1.7, 'BAM': 1.67, 'BBD': 2, 'BDT': 121.73, 'BGN': 1.67, 'BHD': 0.376, 'BIF': 2986.24, 'BMD': 1, 'BND': 1.28, 'BOB': 6.93, 'BRL': 5.43, 'BSD': 1, 'BTN': 88.19, 'BWP': 13.58, 'BYN': 3.37, 'BZD': 2, 'CAD': 1.37, 'CDF': 2896.04, 'CHF': 0.801, 'CLP': 968.45, 'CNY': 7.13, 'COP': 4025.31, 'CRC': 505.27, 'CUP': 24, 'CVE': 94.35, 'CZK': 20.93, 'DJF': 177.72, 'DKK': 6.38, 'DOP': 62.92, 'DZD': 129.86, 'EGP': 48.58, 'ERN': 15, 'ETB': 141.09, 'EUR': 0.856, 'FJD': 2.26, 'FKP': 0.741, 'FOK': 6.38, 'GBP': 0.741, 'GEL': 2.7, 'GGP': 0.741, 'GHS': 11.69, 'GIP': 0.741, 'GMD': 72.9, 'GNF': 8710.18, 'GTQ': 7.67, 'GYD': 209.07, 'HKD': 7.8, 'HNL': 26.2, 'HRK': 6.45, 'HTG': 130.75, 'HUF': 339.59, 'IDR': 16467.12, 'ILS': 3.34, 'IMP': 0.741, 'INR': 88.19, 'IQD': 1310, 'IRR': 43125.16, 'ISK': 122.54, 'JEP': 0.741, 'JMD': 160.04, 'JOD': 0.709, 'JPY': 147.15, 'KES': 129.16, 'KGS': 87.38, 'KHR': 4015.52, 'KID': 1.53, 'KMF': 420.97, 'KRW': 1388.95, 'KWD': 0.306, 'KYD': 0.833, 'KZT': 538.8, 'LAK': 21746.41, 'LBP': 89500, 'LKR': 301.78, 'LRD': 200.66, 'LSL': 17.66, 'LYD': 5.42, 'MAD': 9.03, 'MDL': 16.64, 'MGA': 4475.4, 'MKD': 52.79, 'MMK': 2102.82, 'MNT': 3571.81, 'MOP': 8.03, 'MRU': 40.07, 'MUR': 46.07, 'MVR': 15.44, 'MWK': 1736.67, 'MXN': 18.67, 'MYR': 4.22, 'MZN': 63.59, 'NAD': 17.66, 'NGN': 1532.86, 'NIO': 36.82, 'NOK': 10.06, 'NPR': 141.11, 'NZD': 1.7, 'OMR': 0.384, 'PAB': 1, 'PEN': 3.54, 'PGK': 4.23, 'PHP': 57.16, 'PKR': 283.97, 'PLN': 3.65, 'PYG': 7250.04, 'QAR': 3.64, 'RON': 4.35, 'RSD': 100.38, 'RUB': 80.27, 'RWF': 1447.42, 'SAR': 3.75, 'SBD': 8.24, 'SCR': 14.78, 'SDG': 458.41, 'SEK': 9.46, 'SGD': 1.28, 'SHP': 0.741, 'SLE': 23.33, 'SLL': 23327.2, 'SOS': 571.58, 'SRD': 37.62, 'SSP': 4648.9, 'STN': 20.96, 'SYP': 12912.44, 'SZL': 17.66, 'THB': 32.34, 'TJS': 9.46, 'TMT': 3.5, 'TND': 2.88, 'TOP': 2.36, 'TRY': 41.17, 'TTD': 6.79, 'TVD': 1.53, 'TWD': 30.52, 'TZS': 2498.04, 'UAH': 41.37, 'UGX': 3538.71, 'UYU': 40.04, 'UZS': 12282.28, 'VES': 148.44, 'VND': 26226.37, 'VUV': 118.74, 'WST': 2.73, 'XAF': 561.29, 'XCD': 2.7, 'XCG': 1.79, 'XDR': 0.73, 'XOF': 561.29, 'XPF': 102.11, 'YER': 240.3, 'ZAR': 17.66, 'ZMW': 23.72, 'ZWL': 26.75}}
        
        response.raise_for_status()
        data = response.json()
        
        if target_currency in data['rates']:
            return data['rates'][target_currency]
        else:
            return None
            
    except:
        return None

def get_available_currencies():
    """
    Get list of available currencies for conversion.
    """
    url = "https://api.exchangerate-api.com/v4/latest/USD"
    
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        return list(data['rates'].keys())
    except:
        # Fallback to common currencies if API fails
        return ['USD', 'EUR', 'GBP', 'JPY', 'CAD', 'AUD', 'CHF', 'CNY', 'INR', 'BRL', 'RUB', 'MXN']

@app.route('/')
def index():
    """Render the main page with currency converter form."""
    currencies = get_available_currencies()
    return render_template('index.html', currencies=currencies)

@app.route('/convert', methods=['POST'])
def convert():
    
    API_Key = "e5ace247abe57acd1d223d15"
    
    """Handle currency conversion requests."""
    try:
        amount = float(request.form['amount'])
        base_currency = request.form['base_currency']
        target_currency = request.form['target_currency']
        
        rate = get_exchange_rate(base_currency, target_currency, API_Key)
        
        if rate is not None:
            converted_amount = amount * rate
            return jsonify({
                'success': True,
                'amount': amount,
                'base_currency': base_currency,
                'target_currency': target_currency,
                'converted_amount': round(converted_amount, 2),
                'rate': round(rate, 6),
                'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            })
        else:
            return jsonify({
                'success': False,
                'error': 'Could not fetch exchange rate. Please check your currency codes and try again.'
            })
            
    except ValueError:
        return jsonify({
            'success': False,
            'error': 'Please enter a valid number for the amount.'
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'An error occurred: {str(e)}'
        })

@app.route('/currencies')
def currencies():
    """Return available currencies."""
    currencies = get_available_currencies()
    if currencies:
        return jsonify({'currencies': currencies})
    else:
        return jsonify({'error': 'Could not fetch currencies'})

if __name__ == '__main__':
    app.run(debug=True)