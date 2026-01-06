import subprocess
import re
import requests
import json
import time
import folium
import socket

def get_data(destination):
    re_ip = re.compile("(25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)(.(25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)){3}")
    #destination = input("Célpont: ")
    #destination = "oregpreshaz.eu"
    destination_ip = socket.gethostbyname(destination)
    res = subprocess.run(f"traceroute -n {destination}", shell=True, capture_output=True, text=True)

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
        time.sleep(0.5)

    return mtrx

def render_map(datas):
    a = folium.Map(
            location=(-38.625, -12.875),
            control_scale=True,
        )
    cors = []
    for data in datas:
        lat = data[1]["latitude"]
        lon = data[1]["longitude"]
        cors.append([float(lat), float(lon)])
        folium.Marker([lat, lon], popup=data[0]).add_to(a)
    print(cors)
    folium.PolyLine(
        locations=cors,
        color="#FF0000",
        weight=5
    ).add_to(a)
    a.show_in_browser()
    return a

destination = input("Célpont: ")
render_map(get_data(destination=destination))