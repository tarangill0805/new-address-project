# New Address — Full-stack real-estate website

A responsive Flask + SQLite starter website based on your New Address concept.

## Included experience
- Cinematic real-estate hero section
- Centered rounded navigation
- Building / lift-inspired five-floor navigation:
  1. Buy a home
  2. Rent a home
  3. Our story
  4. Property inquiry
  5. Contact us
- Responsive property showcase sections
- Contact/enquiry form saved to SQLite
- Health endpoint at `/health`
- Dockerfile and `.dockerignore`

## Run locally (Windows)
```bash
py -m venv .venv
.venv\\Scripts\\activate
pip install -r requirements.txt
py app.py
```
Open http://127.0.0.1:5000

## Run locally (Linux / EC2)
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```
Open `http://YOUR_SERVER_IP:5000` after allowing TCP port 5000 in the security group.

## Run with Docker
```bash
docker build -t new-address .
docker run -d --name new-address -p 5000:5000 new-address
```

## Enquiries
Form submissions are stored in `new_address.db` in the project directory. For production, set a strong Flask secret key, use HTTPS, configure a production WSGI server (such as Gunicorn), and add admin authentication before exposing enquiry records.

## Customisation
Replace the sample Unsplash image URLs in `templates/index.html` and `static/css/style.css` with your own property photography. Update the service areas, phone number, email, and property listings before launch.
# new-address
