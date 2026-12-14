# app.py - Medina Dog Grooming (end of Day 1)
from flask import Flask, render_template, request
app = Flask(__name__)

SERVICES = [
{"name": "Bath", "price": 40},
{"name": "Haircut", "price": 65},
{"name": "Nail trim", "price": 15},
]

@app.route("/")
def home():
    pet = request.args.get("pet", "friend")
    return render_template("home.html", pet=pet)

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/services")
def services():
    # Send the whole list to the template
    return render_template("services.html", services=SERVICES)

@app.route("/checkin", methods=["GET", "POST"])
def checkin():
    # POST means the customer clicked Check In
    if request.method == "POST":
        # Get what was typed. The "" means "use an empty string if it's missing."
        # .strip() removes spaces from the start and end,
        # so a name that's only spaces counts as empty.
        owner = request.form.get("owner", "").strip()
        pet = request.form.get("pet", "").strip()
        service = request.form.get("service", "")
        
        # Check 1: was a name typed in?
        if owner == "":
            return render_template("error.html", message="Please enter your name.")
        
        # Check 2: was a pet's name typed in?
        if pet == "":
            return render_template("error.html", message="Please enter your pet's name.")
        # Check 3: is the service one the shop really sells?
        # Go through the SERVICES list and look for a matching name.
        valid_service = False
        for s in SERVICES:
            if s["name"] == service:
                valid_service = True
                break
        if not valid_service:
             return render_template("error.html", message="Please pick a service from the list.")
        # Everything checked out. Show the thank-you page.
        return render_template("thanks.html", owner=owner, pet=pet, service=service)
    # GET means someone just opened the page. Show the form.
    return render_template("checkin.html", services=SERVICES)

@app.route("/thanks", methods=["POST"])
def thanks():
    owner = request.form.get("owner")
    pet = request.form.get("pet")
    service = request.form.get("service")
    return render_template("thanks.html", owner=owner, pet=pet, service=service)

def main():
   app.run(debug=True)

if __name__ == "__main__":
    main()