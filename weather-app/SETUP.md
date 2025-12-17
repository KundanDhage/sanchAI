# Quick Setup Guide

## Prerequisites Check
Before starting, ensure you have:
- [ ] Python 3.9 or higher
- [ ] Node.js 18 or higher
- [ ] Git (for cloning)

## Step-by-Step Setup

### 1. Backend Setup (5 minutes)

```bash
# Navigate to backend
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Linux/Mac:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# The API key is already configured in the code
# Start the server
python main.py
```

✅ Backend should now be running on http://localhost:8000

### 2. Frontend Setup (3 minutes)

Open a new terminal:

```bash
# Navigate to frontend
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

✅ Frontend should now be running on http://localhost:3000

### 3. Test the Application

1. Open browser to http://localhost:3000
2. Try these queries:
   - "What's the weather in Pune?"
   - "Temperature in Mumbai"
   - "Weather forecast for Delhi"

### 4. Verify API (Optional)

Check API documentation at: http://localhost:8000/docs

Test health endpoint:
```bash
curl http://localhost:8000/api/v1/health
```

## Troubleshooting

### Backend Issues

**Port already in use:**
```bash
# Change port in backend/main.py
# Line: uvicorn.run("main:app", host="0.0.0.0", port=8001)
```

**Module not found:**
```bash
# Make sure virtual environment is activated
pip install -r requirements.txt --force-reinstall
```

### Frontend Issues

**Port 3000 in use:**
```bash
# Edit frontend/vite.config.ts
# Change port to 3001 or any available port
```

**Dependencies error:**
```bash
# Clear cache and reinstall
rm -rf node_modules package-lock.json
npm install
```

## Architecture Overview

```
┌─────────────────┐         ┌──────────────────┐
│  React Frontend │────────▶│  FastAPI Backend │
│   (Port 3000)   │◀────────│   (Port 8000)    │
└─────────────────┘         └──────────────────┘
                                     │
                                     ▼
                            ┌─────────────────┐
                            │  LangChain +    │
                            │  Groq LLM       │
                            │  Weather Tool   │
                            └─────────────────┘
```

## What's Running?

- **Backend API**: Handles chat requests, invokes LLM, applies guardrails
- **Frontend UI**: Beautiful chat interface for user interaction
- **LLM Agent**: Processes queries and calls weather tool when needed

## Next Steps

1. ✅ Setup complete
2. Try the application with various weather queries
3. Review the code structure in README.md
4. Check API documentation at /docs

## Support

If you encounter issues:
1. Check terminal logs for errors
2. Verify Python/Node versions
3. Ensure ports 3000 and 8000 are available
4. Review the main README.md for detailed information

---

**Estimated Setup Time**: 10-15 minutes
**Complexity**: Beginner-friendly