# Houses of Ice and Fire API

## Overview

This project retrieves all Houses of Ice and Fire from the An API of Ice and Fire REST API.

The project performs the following operations:

1. Fetches all houses from the API.
2. Extracts the house name and region.
3. Sorts houses alphabetically by house name.
4. Writes the sorted data into a text file.

## API Used

https://anapioficeandfire.com/api/houses

## Tech Stack

- Python 3
- Requests
- pathlib
- REST API
- JSON

## Project Structure

```text
ice-fire-houses-api/
│
├── README.md
├── requirements.txt
├── .gitignore
│
├── src/
│   ├── __init__.py
│   ├── api_client.py
│   └── houses.py
│
├── output/
│   └── houses.txt
│
└── screenshots/
    └── q1_output.png