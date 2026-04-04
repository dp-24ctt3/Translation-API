# Translation API
A REST API built with FastAPI that performs text translation across multiple language pairs using Facebook's mBART-large-50 model.

## Student's info
Name: Hoang Diem Phuong    

Student ID: 24120125

Class: 24CTT5

## AI model used
Model: [Facebook's mBART-large-50 model](https://huggingface.co/facebook/mbart-large-50-many-to-many-mmt)



## Installation
```bash
# Clone the repository
git clone 
cd 

# Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

## Run the API
**First, start your uvicorn server.**
```bash
uvicorn main:app --reload --reload-exclude="test*"
```
The API will be available at `http://127.0.0.1:8000`.  
Interactive docs at `http://127.0.0.1:8000/docs`.

**If you want a public URL, run this for an instant tunneling service:**
```bash
ssh -p 443 -R0:localhost:8000 qr@free.pinggy.io
```
The links that show up will be your public URLs.

**Default settings (per request):**
- Source language: English
- Target language: Vietnamese

**Note:**
- First startup will download the model (~2.4GB). Runs after that will load from cache.
- Unsupported language settings will cause error.
- Source and target languages cannot be the same.

## Endpoints

### `GET /`
Returns system description and available endpoints.

### `GET /health`
Returns the current health status of the API and whether the model is loaded.

### `GET /languages`
Returns the list of supported languages.

### `POST /predict`
Translates input text from a source language to a target language.


## Example
**Request body:**
```json
{
    "text": "hello, world!",
    "source_lang" : "English",
    "target_lang" : "Vietnamese"
}
```

**Response**
```json
{
    "input": "hello, world!", 
    "result": "Xin chào, thế giới!", 
    "source_language": "English", 
    "target_language": "Vietnamese"
}
```
**Error response (unsupported language):**
```json
{"detail":"Unsupported source language: xxxxxx. Choose from ['Arabic', 'Czech', 'German', 'English', 'Spanish', 'Estonian', 'Finnish', 'French', 'Gujarati', 'Hindi', 'Italian', 'Japanese', 'Kazakh', 'Korean', 'Lithuanian', 'Latvian', 'Burmese', 'Nepali', 'Dutch', 'Romanian', 'Russian', 'Sinhala', 'Turkish', 'Vietnamese', 'Chinese', 'Afrikaans', 'Azerbaijani', 'Bengali', 'Persian', 'Hebrew', 'Croatian', 'Indonesian', 'Georgian', 'Khmer', 'Macedonian', 'Malayalam', 'Mongolian', 'Marathi', 'Polish', 'Pashto', 'Portuguese', 'Swedish', 'Swahili', 'Tamil', 'Telugu', 'Thai', 'Tagalog', 'Ukrainian', 'Urdu', 'Xhosa', 'Galician', 'Slovene']"}
```

## Demo
<video src="demo.mp4" controls width="100%"></video>


https://github.com/user-attachments/assets/90502f6d-cb2a-48db-84d9-2d65c2d9d49c



