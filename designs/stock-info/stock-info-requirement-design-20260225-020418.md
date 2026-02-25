# Stock Price Viewer Design Document

## 1. Executive Summary
The Stock Price Viewer is a web application designed to provide users with an intuitive interface for searching and viewing stock prices. It integrates with external APIs to fetch real-time market data while maintaining a lightweight local database for stock metadata. This document outlines the design and architecture of the application, focusing on clarity, modularity, and ease of implementation.

## 2. Assumptions
- The application will be deployed on a modern cloud platform.
- The application will prioritize a clean and simple user experience.
- External APIs (e.g., Yahoo Finance) will be primarily used for market data.
- The MVP will not include advanced features like user authentication or historical price persistence.
- The initial implementation will focus on the core functionalities as described.

## 3. High-Level Architecture
The application consists of two primary layers: the Frontend (Web UI) and the Microservices API Layer. 

### Components:
- **Frontend**: A simple web UI for users to search for stocks and view details.
- **API Layer**: Composed of three microservices:
  - **Stock Catalog Service**
  - **Market Data Service**
  - **Yahoo Finance Integration Component**

### Visual Diagram
```mermaid
flowchart TD
    A[Frontend] -->|API Calls| B[Stock Catalog Service]
    A -->|API Calls| C[Market Data Service]
    C -->|Internal Calls| D[Yahoo Finance Integration]
```

## 4. Component Architecture
### 4.1 Frontend (Web UI)
- **Responsibility**: User interface for the application.
- **Inputs**: User search queries.
- **Outputs**: Stock search results and detailed stock information.
- **Dependencies**: API endpoints from Stock Catalog Service and Market Data Service.

### 4.2 Stock Catalog Service
- **Responsibility**: Manage local stock metadata for search functionality.
- **Inputs**: Search queries from the Frontend.
- **Outputs**: Stock search results and specific stock details.
- **Dependencies**: Local database for stock metadata.

### 4.3 Market Data Service
- **Responsibility**: Fetch current price and historical data from Yahoo Finance.
- **Inputs**: Ticker symbols from the Frontend.
- **Outputs**: Current price and historical price data.
- **Dependencies**: Yahoo Finance Integration Component.

### 4.4 Yahoo Finance Integration Component
- **Responsibility**: Interface with Yahoo Finance APIs to retrieve market data.
- **Inputs**: Requests from the Market Data Service.
- **Outputs**: Normalized market data responses.
- **Dependencies**: External Yahoo Finance API.

## 5. Data Flow Diagrams
1. **User searches for a stock**:
   - Frontend sends a request to `GET /stocks?query=` to Stock Catalog Service.
   - Stock Catalog Service queries the local database and returns a list of stocks.
   - Frontend presents search results to the user.

2. **User selects a stock**:
   - Frontend sends a request to `GET /stocks/{ticker}` to retrieve stock details.
   - Stock Catalog Service returns the stock details.
   - Frontend displays the stock details.

3. **User views current price**:
   - Frontend sends a request to `GET /market-data/{ticker}/quote`.
   - Market Data Service calls Yahoo Finance Integration Component.
   - Yahoo Finance returns current price data.
   - Market Data Service normalizes and sends data back to Frontend.

4. **User views historical price**:
   - Frontend sends a request to `GET /market-data/{ticker}/history`.
   - Market Data Service calls Yahoo Finance Integration Component.
   - Historical price data is retrieved and returned.

## 6. API Specifications
### Stock Catalog Service
- **Endpoint**: `GET /stocks?query=`  
  - **Purpose**: Search for stocks based on the query.  
  - **Request Parameters**:   
    - `query`: Search term (string).  
  - **Response Schema**:  
    ```json
    {
      "stocks": [
        {
          "id": "1",
          "ticker": "AAPL",
          "name": "Apple Inc.",
          "exchange": "NASDAQ",
          "currency": "USD",
          "is_active": true
        }
      ]
    }
    ```  
  - **Error Responses**:  
    - `400 Bad Request`: Invalid query format.

- **Endpoint**: `GET /stocks/{ticker}`  
  - **Purpose**: Retrieve details for a specific stock.  
  - **Response Schema**:  
    ```json
    {
      "ticker": "AAPL",
      "name": "Apple Inc.",
      "exchange": "NASDAQ",
      "currency": "USD",
      "is_active": true
    }
    ```  
  - **Error Responses**:  
    - `404 Not Found`: Stock not found.

### Market Data Service
- **Endpoint**: `GET /market-data/{ticker}/quote`  
  - **Purpose**: Retrieve the current price of the stock.  
  - **Response Schema**:  
    ```json
    {
      "ticker": "AAPL",
      "current_price": 150.00
    }
    ```  
  - **Error Responses**:  
    - `404 Not Found`: Stock not found.
    - `503 Service Unavailable`: Error fetching data from Yahoo Finance.

- **Endpoint**: `GET /market-data/{ticker}/history`  
  - **Purpose**: Retrieve historical price data for the stock.  
  - **Response Schema**:  
    ```json
    {
      "ticker": "AAPL",
      "historical_prices": [
        {
          "date": "2023-01-01",
          "price": 145.00
        }
      ]
    }
    ```  
  - **Error Responses**:  
    - `404 Not Found`: Stock not found.
    - `503 Service Unavailable`: Error fetching data from Yahoo Finance.

## 7. Data Model
### Local Database: Stocks Table
- **Table Fields**:
  - `id`: Integer (Primary Key)
  - `ticker`: String
  - `name`: String
  - `exchange`: String
  - `currency`: String
  - `is_active`: Boolean

### Example Schema:
```sql
CREATE TABLE stocks (
    id SERIAL PRIMARY KEY,
    ticker VARCHAR(10) NOT NULL,
    name VARCHAR(100) NOT NULL,
    exchange VARCHAR(50) NOT NULL,
    currency VARCHAR(10) NOT NULL,
    is_active BOOLEAN DEFAULT TRUE
);
```

## 8. Integration with Yahoo Finance
The Yahoo Finance Integration Component will handle API calls to Yahoo Finance for retrieving market data. Configuration parameters (e.g., API key, endpoints) will be stored in environment variables or a configuration file. 

### Example API Call:
- **Get Current Price**:  
  ```http
  GET https://finance.yahoo.com/quote/AAPL
  ```

### Response Normalization:
Responses from Yahoo Finance will be transformed to fit the expected schema in the Market Data Service.

## 9. Error Handling Strategy
- All services must return appropriate HTTP status codes.
- Standardize error response format:
  ```json
  {
    "error": {
      "code": "ERROR_CODE",
      "message": "Error message"
    }
  }
  ```
- Implement basic logging of errors for observability.

## 10. Security Considerations
- Use HTTPS for all API calls to ensure data in transit is encrypted.
- Rate limiting on external API calls to prevent abuse.
- Basic input validation to mitigate injection attacks.

## 11. Future Enhancements (Phase 2 ideas)
- User authentication and personalized stock tracking.
- Historical price data storage and visualization.
- User-defined alerts for stock price changes.
- Integration with additional financial data providers.

The design document has been successfully written.