from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
import yaml
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from main import get_data, render_map

with open("web/setup.yml", "r") as f:
    web_settings = yaml.safe_load(f)["web"]


app = Flask(__name__)
app.secret_key = "szupertitkoskulcs"


@app.route("/")
def index():
    return render_template("index.html")

@app.route("/map")
def map():
    try:
        return render_template("map.html")
    except:
        return redirect(url_for("index"))
    


    

@app.route("/run_map_creation", methods=["POST"])
def run_map_creation():
    
    map_creation = render_map(get_data(destination=request.form["url"]))

    while map_creation != {"stat": "success"}:
        print("Készítés folyamatban!")
    print(map_creation)
    return {"respo": "asd"}

if __name__ == "__main__":
    app.run(debug=web_settings["debug"], port=web_settings["port"])