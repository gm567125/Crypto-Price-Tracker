# Crypto Price Tracker

A command-line cryptocurrency price tracking tool that fetches real-time token prices from various blockchain networks using the CoinGecko API.

## Features

- **Multi-Chain Support**: Track tokens on Ethereum, Solana, Polygon, and other supported networks
- **Real-Time Pricing**: Get current USD prices for any token via contract address
- **User-Friendly Interface**: Clean command-line interface with clear prompts
- **Error Handling**: Robust error handling for invalid tokens or network issues
- **Continuous Operation**: Keep tracking multiple tokens without restarting
- **Easy Exit**: Quick quit functionality with 'q' or 'quit' commands

## Requirements

- Python 3.6 or higher
- `requests` library for API calls
- `python-dotenv` for environment variable management (optional)

## Installation

1. Clone or download this repository
2. Install required dependencies:

```bash
pip install requests python-dotenv
```

3. (Optional) Create a `.env` file for API key if you plan to make heavy usage:

```
API_KEY=your_coingecko_api_key_here
```

## Usage

Run the application:

```bash
python crypto_tracker.py
```

### How to Use

1. **Enter the blockchain network** (e.g., "ethereum", "solana", "polygon")
2. **Enter the token contract address** (the long hexadecimal address)
3. **View the current price** in USD
4. **Continue tracking more tokens** or type 'quit' to exit

### Example Session

```
--------------Welcome to Crypto Price Tracker-------------

First enter what chain for example "Ethereum" or "Solana"
Then enter the contract address of the token in that chain

Enter 'quit' to exit the program

--------------------------------------------------------

Enter chain: ethereum
Enter token address: 0xdac17f958d2ee523a2206206994597c13d831ec7

Price of the token:
{'0xdac17f958d2ee523a2206206994597c13d831ec7': {'usd': 1.0}}

--------------------------------------------------

Enter chain: quit
```

## Supported Blockchains

The application supports any blockchain network that CoinGecko API recognizes, including:

- **Ethereum** (`ethereum`)
- **Solana** (`solana`) 
- **Polygon** (`polygon-pos`)
- **Binance Smart Chain** (`binance-smart-chain`)
- **Avalanche** (`avalanche`)
- **Fantom** (`fantom`)
- And many more...

## Finding Token Contract Addresses

Token contract addresses can be found on:
- **Etherscan** (for Ethereum tokens)
- **Solscan** (for Solana tokens) 
- **Polygonscan** (for Polygon tokens)
- **CoinGecko** or **CoinMarketCap** (search for the token)

## Error Handling

The application handles several error scenarios:

- **Invalid chain names**: Returns error message
- **Invalid contract addresses**: Returns error message  
- **Network connection issues**: Displays connection errors
- **API rate limits**: Shows appropriate error codes
- **Tokens with no price data**: Informs user gracefully

## Technical Details

### API Integration
- Uses **CoinGecko API v3** for reliable price data
- Endpoint: `/simple/token_price/{chain}`
- Returns prices in USD currency
- No authentication required for basic usage

### Code Structure
```
crypto_tracker.py
├── Environment setup (dotenv loading)
├── User interface (welcome message and instructions)  
├── token_tracker() function
│   ├── Input collection and validation
│   ├── API request construction
│   ├── Response handling and error checking
│   └── Price display formatting
└── Main program execution
```

### Key Features Implementation
- **Input validation** with quit option checking
- **Case-insensitive input** handling with `.lower().strip()`
- **Status code verification** (200 for success)
- **JSON response parsing** with error handling
- **Continuous loop** for multiple price checks

## Example Token Addresses for Testing

### Ethereum Network:
- **USDT**: `0xdac17f958d2ee523a2206206994597c13d831ec7`
- **USDC**: `0xa0b86a33e6dd6d2e3c4a3f1b1e6e8e9d2f8b9c1a`
- **WETH**: `0xc02aaa39b223fe8d0a0e5c4f27ead9083c756cc2`

### Solana Network:
- **USDC**: `EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v`

## Rate Limits

- **Without API key**: ~10-15 requests per minute
- **With free API key**: Higher limits available
- **For production use**: Consider getting a paid API plan

## Future Enhancements

Potential improvements for future versions:
- Price change percentage display (24h change)
- Historical price data and charts
- Price alerts and notifications
- Support for multiple currencies (EUR, GBP, etc.)
- Token information display (name, symbol, market cap)
- Watchlist functionality
- Export price data to CSV

## Contributing

This is a learning project, but suggestions and improvements are welcome!

## License

Open source - feel free to use and modify for your own projects.

## Author

Built as a learning project to demonstrate:
- API integration and HTTP requests
- JSON data parsing and handling
- Error handling and user experience design
- Environment variable management
- Command-line interface development
- Real-time data fetching and display

---

**Track cryptocurrency prices with ease!** 📈

## Learning Outcomes

This project demonstrates proficiency in:
- ✅ External API integration and HTTP requests
- ✅ JSON data parsing and manipulation
- ✅ Environment variable management
- ✅ Error handling and status code checking
- ✅ User input validation and control flow
- ✅ Command-line interface design
- ✅ Real-time data processing and display
- ✅ Professional code structure and organization