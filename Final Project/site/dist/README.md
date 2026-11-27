
# Nexo IT Knowledge Lab - Web Application

This folder contains the built web application for the Nexo IT Knowledge Management System.

## Overview

The application provides an integrated interface for accessing organizational knowledge and interacting with the implemented system components.

## Features

- Document library and search.
- Automated document classification.
- Top-5 document recommendations.
- Natural language knowledge assistant.
- Interactive knowledge graph.
- System evaluation dashboard.
- Project resources.

## Implementation

The application uses HTML, CSS, JavaScript, and precomputed models exported from the Python implementation.

Classification, recommendations, and information retrieval are performed directly in the browser without requiring an external API or backend server.

## Deployment

This directory is intended for static hosting through GitHub Pages or an equivalent hosting platform.

The main entry point is `index.html`.

## Local Execution

To run the web application locally, open a terminal in this directory and execute:

```bash
python -m http.server 8080
```

Then access:

http://localhost:8080

## Notes

The application is an academic prototype developed for the Knowledge Management Systems and Technologies course.

All documents and organizational scenarios are simulated.
