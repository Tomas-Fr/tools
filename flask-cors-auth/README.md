# CORS Security Tester

A simple Flask tool for testing CORS (Cross-Origin Resource Sharing) security of other web applications.

## Purpose

This tool is designed to test whether web applications properly block unauthorized cross-origin requests. It helps identify security risks in CORS configuration.

## Project Structure

```
flask-cors-auth/
├── app/
│   ├── __init__.py          # Flask application
│   └── routes/
│       ├── __init__.py
│       └── cors_tester.py   # CORS tester routes
├── templates/
│   └── cors_tester.html     # Main testing page
├── static/
│   └── css/
│       └── style.css        # Basic styles
├── config.py                # Flask configuration
├── main.py                  # Main startup file
└── requirements.txt         # Python dependencies
```

## How it works

1. User → enters URL (e.g., https://api.github.com)
2. JavaScript → sends fetch() request DIRECTLY to GitHub
3. Browser → checks CORS policy
4. Result:
   ✅ Browser blocks → "CORS PROPERLY BLOCKS"
   ❌ Request passes → "CORS ALLOWS - SECURITY RISK"

```
[Your Browser] --fetch()--> [Target Server]
      ↑                   (tested application)
   HTML+JS
      ↑
   Flask localhost
   (just hosts HTML)
```

## Installation

1. **Clone the project**:
   ```
   git clone https://github.com/Tomas-Fr/tools.git
   cd flask-cors-auth
   ```

2. **Create virtual environment**:
   ```
   python -m venv env
   ```

3. **Activate virtual environment**:
   ```
   env\Scripts\activate  # Windows
   source env/bin/activate  # macOS/Linux
   ```

4. **Install dependencies**:
   ```
   pip install -r requirements.txt
   ```

## Usage

1. **Run the application**:
   ```
   python main.py
   ```

2. **Open CORS tester**:
   Navigate to `http://localhost:5000/cors-tester`

3. **Test other applications**:
   - Enter the URL of the application you want to test
   - Select HTTP method (GET, POST, PUT, DELETE)
   - Enter request body (for POST/PUT)
   - Click "Test CORS"

## Results Interpretation

- **🟢 CORS BLOCKS** - Application is properly secured ✅
- **🔴 CORS ALLOWS** - Security risk ❌  
- **🟡 OTHER ERROR** - Network/server problem

## Security Note

This tool has CORS completely open (`origins: "*"`) because it serves as a testing tool. Never use this configuration in a production application!

## License

MIT License