# AI_EMAIL_WRITER

## Overview
An AI-powered email writing application with both backend and frontend components.

## Project Structure

```
AI_Email_Writer/
├── Backend/
│   ├── backend.py
│   └── __pycache__/
├── Frontend/
│   └── frontend.py
├── keys/
├── requirements.txt
└── README.md
```

- **Backend/** - Backend service (Python)
  - `backend.py` - Main backend implementation
- **Frontend/** - Frontend application (Python)
  - `frontend.py` - Main frontend implementation
- **keys/** - Configuration and sensitive data directory
- **requirements.txt** - Python dependencies

## Prerequisites

- Python 3.7 or higher
- pip package manager

## Installation

1. Clone or navigate to the project directory:
   ```sh
   cd AI_Email_Writer
   ```

2. Install dependencies:
   ```sh
   pip install -r requirements.txt
   ```

## Configuration

Set up your environment variables in the `keys/` directory. Create a `.env` file with necessary configuration:

```
API_KEY=your_key_here
DATABASE_URL=your_database_url
# Add other environment variables as needed
```

**Important:** Add `keys/.env` to `.gitignore` to protect sensitive information.

## Running the Application

### Start the Backend
```sh
python Backend/backend.py
```

### Start the Frontend
```sh
python Frontend/frontend.py
```

## Usage

Once both backend and frontend are running, the application will be available for use. Connect to the frontend interface to compose AI-generated emails.

## Security Notes

- Keep sensitive information in the `keys/` directory
- Never commit `.env` files to version control
- Ensure `.gitignore` includes `keys/.env`

## License

[Add your license information here]

## Support

For issues or questions, please refer to the project documentation or create an issue in the repository.
