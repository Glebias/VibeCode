# FastAPI and Next.js Project Setup

## Overview
This guide provides instructions on how to set up and run the FastAPI backend and Next.js frontend for this project. Follow the steps below to ensure everything is configured correctly.

## Backend Setup

1. **Create a Virtual Environment**
   Create and activate a virtual environment for the backend.

   For Windows:
   ```bash
   python -m venv myenv
   myenv\Scripts\activate
   ```

   For macOS/Linux:
   ```bash
   python3 -m venv myenv
   source myenv/bin/activate
   ```

2. **Install Dependencies**
   Use Poetry to install the project dependencies.
   ```bash
   poetry install --no-root
   ```

3. **Run the Backend**
   Start the FastAPI server with the following command:
   ```bash
   uvicorn src.core.main:app --reload
   ```

## Frontend Setup

1. **Navigate to the Frontend Directory**
   Go to the frontend directory:
   ```bash
   cd src/front
   ```

2. **Install Frontend Dependencies**
   Install the required packages for the frontend using npm:
   ```bash
   npm install
   ```

3. **Run the Frontend**
   Start the Next.js development server:
   ```bash
   npm run dev
   ```

## Project Structure

- **Backend (`src/core`)**
  Contains the FastAPI application, including routes, models, and database configuration.

- **Frontend (`src/front`)**
  Next.js application with components, styles, and pages for the frontend interface.

## Notes
- Ensure [Poetry](https://python-poetry.org/docs/) and [Node.js](https://nodejs.org/) are installed on your system.
- The `--reload` flag in the `uvicorn` command enables auto-reloading for development.
- The frontend is set to run on `http://localhost:3000` by default.