# RE/MAX Real Estate Web Scraper

A Python-based web scraping tool designed to extract real estate property listings and detailed information from RE/MAX.com. This project automates the process of searching for properties based on location and various filters, collecting property links, and scraping detailed property information.

## Table of Contents

- [Project Overview](#project-overview)
- [Architecture](#architecture)
- [Features](#features)
- [File Structure](#file-structure)
- [Installation and Setup](#installation-and-setup)
- [Usage](#usage)
- [Configuration](#configuration)
- [Data Output](#data-output)
- [Technical Implementation](#technical-implementation)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)
- [Legal and Ethical Considerations](#legal-and-ethical-considerations)
- [License](#license)

## Project Overview

This project is a comprehensive web scraping solution for RE/MAX real estate listings. It provides an automated way to:

- Search for properties in specific locations
- Apply various filters (property type, price range, bedrooms, bathrooms)
- Collect property listing URLs from multiple pages
- Extract detailed property information using parallel processing
- Save results in structured JSON format

### Key Capabilities

- **Interactive Search**: Prompts user for location and search parameters
- **Advanced Filtering**: Supports property type, price range, and bedroom/bathroom filters if found
- **Multi-page Scraping**: Automatically navigates through multiple result pages
- **Parallel Processing**: Uses multiple browser tabs for efficient data extraction
- **Robust Error Handling**: Implements retry mechanisms and timeout handling
- **Anti-Detection**: Uses undetected Chrome driver to avoid bot detection

## Architecture

The application follows a modular design with the following workflow:

```mermaid
graph TD
    A[User Input] --> B[Location Search]
    B --> C[Apply Filters]
    C --> D[Multi-page Link Collection]
    D --> E[Parallel Property Scraping]
    E --> F[JSON Data Export]
    
    G[Chrome Driver] --> H[RE/MAX Website]
    H --> I[Property Listings]
    I --> J[Individual Property Pages]
    
    D --> K[remax_links.json]
    F --> L[remax_data.json]
```

### Core Components

1. **Search Engine**: Handles location-based property searches
2. **Filter System**: Applies user-defined filters to narrow down results
3. **Link Collector**: Gathers property URLs from search result pages
4. **Property Scraper**: Extracts detailed information from individual property pages
5. **Data Exporter**: Saves collected data in JSON format

## Features

### Search and Filter Capabilities
- **Location Search**: Interactive location input with auto-suggestion support
- **Property Type Filter**: House, Townhouse, Condo, Mobile, Multi-Family, Land, Farm
- **Price Range**: Customizable minimum and maximum price filters
- **Bedroom/Bathroom Filter**: Minimum bedroom and bathroom requirements
- **Listing Type**: For Sale and For Rent options

### Technical Features
- **Undetected Chrome Driver**: Bypasses common bot detection mechanisms
- **Multi-tab Processing**: Uses 7 concurrent browser tabs for parallel scraping
- **Dynamic Content Handling**: Waits for dynamic content to load before scraping
- **Error Recovery**: Implements retry logic for failed requests
- **Progress Tracking**: Real-time progress updates during scraping

### Data Extraction
- Property address and location
- Listing price
- Bedroom and bathroom count
- Square footage
- Property status (Active, Pending, etc.)
- MLS (Multiple Listing Service) number
- Direct URL to property listing

## File Structure

```
/home/aqeelay/Documents/Remax/
├── done.py                    # Main application script
├── remax_links.json          # Output: Collected property URLs
├── remax_data.json           # Output: Scraped property data
├── venv/                     # Python virtual environment
│   ├── bin/                  # Virtual environment executables
│   ├── lib/                  # Python packages and dependencies
│   └── pyvenv.cfg           # Virtual environment configuration
└── README.md                # This documentation file
```

### Core Files

- **`done.py`**: The main application containing all scraping logic
- **`remax_links.json`**: JSON array of property URLs collected during the search phase
- **`remax_data.json`**: JSON array of detailed property information extracted from individual listings
- **`venv/`**: Python virtual environment with all required dependencies

## Installation and Setup

### Prerequisites

- Python 3.12 or higher
- Google Chrome browser
- Linux/Windows/macOS operating system

### Step-by-Step Installation

1. **Clone or download the project**:
   ```bash
   # If using git (assuming repository exists)
   git clone <repository-url>
   cd Remax
   
   # Or simply download and extract the files to your desired directory
   ```

2. **Create and activate virtual environment**:
   ```bash
   # Create virtual environment
   python3 -m venv venv
   
   # Activate virtual environment
   # On Linux/macOS:
   source venv/bin/activate
   
   # On Windows:
   venv\Scripts\activate
   ```

3. **Install required dependencies**:
   ```bash
   pip install undetected-chromedriver selenium
   ```

   The following packages will be automatically installed:
   - `undetected-chromedriver` (3.5.5): Anti-detection Chrome driver
   - `selenium` (4.36.0): Web browser automation framework
   - Supporting packages: `attrs`, `certifi`, `charset-normalizer`, `h11`, `idna`, `outcome`, `requests`, `setuptools`, `sniffio`, `sortedcontainers`, `trio`, `trio-websocket`, `typing-extensions`, `urllib3`, `websocket-client`, `websockets`, `wsproto`

4. **Verify Chrome installation**:
   ```bash
   # Check if Chrome is installed
   google-chrome --version
   # or
   chromium-browser --version
   ```

### Environment Configuration

No additional environment variables or configuration files are required. The application uses default settings that work out of the box.

## Usage

### Basic Usage

1. **Activate the virtual environment**:
   ```bash
   source venv/bin/activate  # Linux/macOS
   # or
   venv\Scripts\activate     # Windows
   ```

2. **Run the application**:
   ```bash
   python done.py
   ```

3. **Follow the interactive prompts**:
   - Enter location (e.g., "San Antonio, TX")
   - Specify number of pages to scrape
   - Choose property type (optional)
   - Set price range (optional)
   - Define bedroom/bathroom requirements (optional)

### Example Session

```bash
$ python done.py
Enter a location to search for homes: San Antonio, TX
How many pages do you want to scrape? 3
Selected suggestion for: San Antonio, TX
Home Type filter found.
Enter Home Type (House, Townhouse, Condo, Mobile, Multi-Family, Land, Farm): house
Applied home type filter: House
Price filter found.
Enter minimum price (e.g. 200000): 300000
Enter maximum price (e.g. 800000): 600000
Applied price filter: 300000-600000
Beds & Baths filter found.
Enter minimum bedrooms (Any, 1, 2, 3, 4): 3
Enter minimum bathrooms (Any, 1, 2, 3, 4): 2
Selected Bedrooms: 3, Bathrooms: 2
Scraping page 1...
Collected 20 links so far.
Scraping page 2...
Collected 40 links so far.
Scraping page 3...
Collected 60 links so far.
Saved 60 links to remax_links.json
[1/60] Scraped https://www.remax.com/tx/san-antonio/home-details/...
[2/60] Scraped https://www.remax.com/tx/san-antonio/home-details/...
...
Scraped 60 properties. Data saved to remax_data.json
```

### Advanced Usage

#### Customizing Browser Behavior

You can modify the Chrome options in `done.py` to customize browser behavior:

```python
options = uc.ChromeOptions()
options.add_argument("--start-maximized")
options.add_argument("--disable-blink-features=AutomationControlled")
# Add additional options as needed
```

#### Adjusting Scraping Parameters

Key parameters that can be modified:

- **`tab_count = 7`**: Number of concurrent browser tabs (line 196)
- **`wait = WebDriverWait(driver, 20)`**: Default timeout for element waits (line 17)
- **`time.sleep()` values**: Adjust delays between operations for different network conditions

## Configuration

### Browser Configuration

The application uses the following Chrome options by default:

```python
options = uc.ChromeOptions()
options.add_argument("--start-maximized")
options.add_argument("--disable-blink-features=AutomationControlled")
```

### Timeout Settings

- **Element Wait Timeout**: 20 seconds
- **Connection Timeout**: 300 seconds (for remote connections)
- **Page Load Delays**: 1.5-3 seconds between operations

### Filter Configuration

The application supports the following filter types:

1. **Property Type**: House, Townhouse, Condo, Mobile, Multi-Family, Land, Farm
2. **Price Range**: Custom minimum and maximum values
3. **Bedrooms**: Any, 1, 2, 3, 4+
4. **Bathrooms**: Any, 1, 2, 3, 4+
5. **Listing Type**: For Sale, For Rent

## Data Output

### Link Collection Output (`remax_links.json`)

Contains an array of property URLs collected during the search phase:

```json
[
  "https://www.remax.com/tx/san-antonio/home-details/5851-spring-xing-san-antonio-tx-78247/9664271001811037061/M00000616/1915734",
  "https://www.remax.com/tx/dripping-springs/home-details/245-darley-oak-dr-dripping-springs-tx-78620/1551424060234998147/M00000589/4868014"
]
```

### Property Data Output (`remax_data.json`)

Contains detailed property information extracted from individual listings:

```json
[
  {
    "url": "https://www.remax.com/tx/san-antonio/home-details/5851-spring-xing-san-antonio-tx-78247/9664271001811037061/M00000616/1915734",
    "address": "5851 SPRING XING\nSAN ANTONIO, TX 78247",
    "price": "$260,000",
    "beds": "3",
    "baths": "2",
    "sqft": "1,461",
    "status": "Active",
    "mls": "1915734"
  }
]
```

### Data Fields

| Field | Description | Example |
|-------|-------------|---------|
| `url` | Direct link to property listing | `https://www.remax.com/...` |
| `address` | Property address | `"5851 SPRING XING\nSAN ANTONIO, TX 78247"` |
| `price` | Listing price | `"$260,000"` |
| `beds` | Number of bedrooms | `"3"` |
| `baths` | Number of bathrooms | `"2"` |
| `sqft` | Square footage | `"1,461"` |
| `status` | Listing status | `"Active"` |
| `mls` | MLS number | `"1915734"` |

## Technical Implementation

### Web Scraping Strategy

1. **Anti-Detection Measures**:
   - Uses `undetected-chromedriver` to avoid bot detection
   - Implements realistic delays between operations
   - Uses JavaScript execution for element interactions

2. **Dynamic Content Handling**:
   - Waits for elements to be clickable before interaction
   - Implements scroll-based loading for infinite scroll content
   - Uses explicit waits for dynamic content to load

3. **Parallel Processing**:
   - Opens multiple browser tabs (default: 7)
   - Processes multiple properties simultaneously
   - Reduces total scraping time significantly

4. **Error Handling**:
   - Implements retry logic for failed requests (3 attempts)
   - Graceful handling of missing elements
   - Timeout management for slow-loading content

### Code Architecture

The main script (`done.py`) is organized into logical sections:

1. **Configuration and Setup** (lines 1-22)
2. **Location Search** (lines 24-45)
3. **Filter Application** (lines 47-128)
4. **Link Collection** (lines 131-159)
5. **Property Data Scraping** (lines 161-235)

### Key Functions

- **`apply_filter(label_text, callback)`**: Utility function for applying filters
- **`handle_home_type(btn)`**: Handles property type filter selection
- **`handle_price(btn)`**: Manages price range filter input
- **`handle_bed_bath(btn)`**: Processes bedroom/bathroom filter selection
- **`scrape_property(driver)`**: Extracts property data from individual pages

## Troubleshooting

### Common Issues and Solutions

#### 1. Chrome Driver Issues

**Problem**: `WebDriverException` or driver not found errors

**Solutions**:
- Ensure Google Chrome is installed and updated
- Update `undetected-chromedriver` package:
  ```bash
  pip install --upgrade undetected-chromedriver
  ```
- Check Chrome version compatibility

#### 2. Element Not Found Errors

**Problem**: `TimeoutException` when waiting for elements

**Solutions**:
- Increase wait timeout values
- Check if RE/MAX website structure has changed
- Verify XPath selectors are still valid
- Add additional delays if network is slow

#### 3. Anti-Bot Detection

**Problem**: Getting blocked or captcha requests

**Solutions**:
- Add more realistic delays between operations
- Use proxy rotation (requires additional setup)
- Reduce concurrent tab count
- Implement random user agent rotation

#### 4. Memory Issues

**Problem**: High memory usage with large datasets

**Solutions**:
- Reduce `tab_count` from 7 to 3-5
- Process data in smaller batches
- Clear browser cache between operations

#### 5. Network Timeouts

**Problem**: Connection timeouts during scraping

**Solutions**:
- Increase timeout values in configuration
- Implement exponential backoff retry logic
- Check network connectivity and stability

### Debug Mode

To enable debug mode and see detailed error information:

1. Add debug logging:
   ```python
   import logging
   logging.basicConfig(level=logging.DEBUG)
   ```

2. Enable Chrome debug mode:
   ```python
   options.add_argument("--enable-logging")
   options.add_argument("--log-level=0")
   ```

### Performance Optimization

1. **Adjust concurrent tabs**: Modify `tab_count` based on system resources
2. **Optimize delays**: Reduce sleep times for faster scraping (with caution)
3. **Filter early**: Apply restrictive filters to reduce data volume
4. **Batch processing**: Process large datasets in smaller chunks

## Contributing

### Development Workflow

1. **Fork the repository** (if applicable)
2. **Create a feature branch**:
   ```bash
   git checkout -b feature/new-feature
   ```
3. **Make your changes** following the existing code style
4. **Test thoroughly** with different locations and filter combinations
5. **Submit a pull request** with detailed description of changes

### Code Style Guidelines

- Follow PEP 8 Python style guide
- Use descriptive variable and function names
- Add comments for complex logic
- Maintain consistent indentation (4 spaces)
- Group imports logically

### Testing Protocol

Before contributing:

1. **Test with different locations**: Verify scraping works across various cities/states
2. **Test filter combinations**: Ensure all filter combinations work correctly
3. **Test error scenarios**: Verify graceful handling of network issues
4. **Performance testing**: Ensure changes don't significantly impact performance

### Areas for Improvement

- **Database integration**: Store data in SQLite or PostgreSQL
- **API development**: Create REST API for accessing scraped data
- **GUI interface**: Develop web-based or desktop interface
- **Scheduling**: Add cron job support for automated scraping
- **Data validation**: Implement data quality checks and validation
- **Export formats**: Support CSV, Excel, and other export formats

## Legal and Ethical Considerations

### Important Disclaimers

⚠️ **This tool is for educational and research purposes only. Users must comply with all applicable laws and regulations.**

### Terms of Service Compliance

- **Review RE/MAX Terms of Service**: Ensure compliance with website terms
- **Respect robots.txt**: Check and follow RE/MAX robots.txt guidelines
- **Rate Limiting**: Implement appropriate delays to avoid overloading servers
- **Data Usage**: Use scraped data responsibly and in accordance with applicable laws

### Legal Requirements

1. **Check Local Laws**: Web scraping regulations vary by jurisdiction
2. **Respect Copyright**: Property listings may be subject to copyright protection
3. **Privacy Considerations**: Handle personal information in accordance with privacy laws
4. **Commercial Use**: Obtain proper permissions for commercial data usage

### Ethical Guidelines

- **Respectful Scraping**: Don't overload servers or disrupt service
- **Attribution**: Credit data sources when publishing results
- **Data Accuracy**: Verify and validate scraped data before use
- **Transparency**: Be clear about data collection methods and purposes

### Recommended Practices

1. **Rate Limiting**: Add delays between requests
2. **User Agent Identification**: Use identifiable user agents
3. **Error Handling**: Implement graceful error handling
4. **Data Retention**: Establish clear data retention policies
5. **Access Control**: Implement appropriate access controls for scraped data

## License

This project is provided as-is for educational purposes. Please ensure compliance with all applicable laws and terms of service when using this software.

### Dependencies Licenses

- **undetected-chromedriver**: Licensed under MIT License
- **selenium**: Licensed under Apache License 2.0
- **Other dependencies**: Various open-source licenses (MIT, Apache 2.0, etc.)

### Usage Restrictions

- This software is intended for educational and research purposes
- Commercial use may require additional permissions and compliance measures
- Users are responsible for ensuring compliance with all applicable laws and regulations
- The authors disclaim any liability for misuse of this software

---

**Last Updated**: January 2025  
**Version**: 1.0  
**Python Compatibility**: 3.12+  
**Browser Compatibility**: Google Chrome (latest versions)
