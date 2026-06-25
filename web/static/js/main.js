/*setInterval(function(){
    console.log(document.getElementById("color").value);
}, 1000)*/

const { ajax, post } = require("jquery");

//const { contains } = require("jquery");



function send() {
    url = document.getElementById("url_form").value
    document.getElementById("loading").style = "display: block;"
    $.ajax({
        type: "POST",
        url: "/run_map_creation",
        data: { "url": url },
        success: function (data) {
            if (data["stat"] == "error") {
                alert("Nem megfelelő az URL!")
                document.getElementById("loading").style = "display: none;"
            } else {
                document.getElementById("loading").style = "display: none;"
                console.log(data);
                window.open("/map", "_self");
            }

        }
    })
    console.log("dat");

}