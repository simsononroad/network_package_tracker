from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
import yaml
import sys
import os
import re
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
    url = request.form["url"]
    regex1 = r"^https?:\/\/(?:www\.)?[-a-zA-Z0-9@:%._\+~#=]{1,256}\.[a-zA-Z0-9()]{1,63}\b(?:[-a-zA-Z0-9()@:%_\+.~#?&\/=]*)$"
    regex2 = r"^[-a-zA-Z0-9@:%._\+~#=]{1,256}\.[a-zA-Z0-9()]{1,63}\b(?:[-a-zA-Z0-9()@:%_\+.~#?&\/=]*)$"
    re1 = re.search(regex1, url)
    re2 = re.search(regex2, url)
    
    if re1 == None and re2 == None:
        return {"stat": "error"}

    map_creation = render_map(get_data(destination=url))
    return {"stat": "success"}

if __name__ == "__main__":
    app.run(debug=web_settings["debug"], port=web_settings["port"])