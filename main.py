import subprocess
import re
import requests
import json
import time
import folium
import socket
import yaml



def get_data(destination):
    with open("web/setup.yml", "r") as f:
        data = yaml.safe_load(f)

    backend_data = data["backend"]
    map_data = data["map"]
    #yield {"stat": "pending"}
    re_ip = re.compile("(25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)(.(25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)){3}")
    #destination = input("Célpont: ")
    #destination = "oregpreshaz.eu"
    destination_ip = socket.gethostbyname(destination)
    res = subprocess.run(f"traceroute -n -I {destination}", shell=True, capture_output=True, text=True)

    nyers_kimenet = res.stdout

    computer_pub_ip = requests.get('https://ipecho.net/plain').text

    print(nyers_kimenet)
    kimenet_sorok = nyers_kimenet.split("\n")
    traceroute_cim_tomb = []
    ip_cim_tomb = list()

    for sor in kimenet_sorok:
        if "traceroute" in sor or "* * *" in sor or "192.168" in sor or "10." in sor:
            continue
        traceroute_cim_tomb.append(sor[4:])
    ip_cim_tomb.append(computer_pub_ip)
    for ip_cim in traceroute_cim_tomb:
        if re_ip.match(ip_cim):
            ip_cim_tomb.append(re_ip.match(ip_cim).group(0))

    ip_cim_tomb.append(destination_ip)
    mtrx = []

    for ip in ip_cim_tomb:
        url = f"https://api.ipgeolocation.io/v2/ipgeo?apiKey=c07f3377a36f4b98a2e077e929d59712&ip={ip}"

        payload = {}
        headers = {

        }

        response = requests.request("GET", url, headers=headers, data={})

        dic = response.json()["location"]
        mtrx.append([ip, dic])
        time.sleep(backend_data["api_request_wait"])
        print(f"\n====\n{kimenet_sorok}\n======\n")

    return mtrx

def render_map(datas):
    with open("web/setup.yml", "r") as f:
        data = yaml.safe_load(f)

    backend_data = data["backend"]
    map_data = data["map"]
    start_lat = datas[0][1]["latitude"]
    start_lon = datas[0][1]["longitude"]
    a = folium.Map(
            location=[start_lat, start_lon],
            zoom_start=map_data["zoom_start"],
            control_scale=map_data["control_scale"],
        )
    

    marker_data = map_data["marker"]
    line_data = map_data["line"]
    cors = []
    print(f"==={datas}===")
    print(f"======{map_data}===========")
    for data in datas:
        lat = data[1]["latitude"]
        lon = data[1]["longitude"]
        cors.append([float(lat), float(lon)])
        if len(marker_data["popup_content"]) == 0:
            folium.Marker(
                [lat, lon],
                popup=data[0],
                icon=folium.Icon(icon=marker_data["folium_icon"], color=marker_data["bg_color"]),
            ).add_to(a)
        else:
            folium.Marker(
                [lat, lon],
                popup=marker_data["popup_content"],
                icon=folium.Icon(icon=marker_data["folium_icon"]),
            ).add_to(a)
    print(cors)
    folium.PolyLine(
        locations=cors,
        color=line_data["color"],
        weight=line_data["weight"]
    ).add_to(a)
    a.save(backend_data["html_save_path"])
    return {"stat": "success"}

#destination = input("Célpont: ")
destination = "oregpreshaz.eu"
#render_map(get_data(destination=destination))