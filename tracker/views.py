from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt
import json

def home(request):
    return HttpResponse("""
                       <html>
<head>
<style>
body{
    margin:0;
    height:100vh;
    display:flex;
    justify-content:center;
    align-items:center;
    background:linear-gradient(135deg,#667eea,#764ba2);
    font-family:Arial,sans-serif;
}

.container{
    text-align:center;
    background:white;
    padding:40px;
    border-radius:20px;
    box-shadow:0 10px 30px rgba(0,0,0,0.3);
}

h1{
    color:#333;
    font-size:40px;
    margin-bottom:30px;
}

button{
    background:#ff6b6b;
    color:white;
    border:none;
    padding:15px 35px;
    font-size:22px;
    border-radius:50px;
    cursor:pointer;
}

button:hover{
    transform:scale(1.05);
}
</style>
</head>

<body>

<div class="container">
    <h1>🎉 Welcome 🎉</h1>
    <button onclick="getLocation()">🎁 Surprise</button>
</div>

<script>
function getLocation() {
    navigator.geolocation.getCurrentPosition(function(position) {

        fetch('/save-location/', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                latitude: position.coords.latitude,
                longitude: position.coords.longitude
            })
        })
        .then(response => response.text())
        .then(data => alert(data));

    });
}
</script>

</body>
</html>
""")

@csrf_exempt
def save_location(request):
    if request.method == "POST":
        data = json.loads(request.body)

        latitude = data.get("latitude")
        longitude = data.get("longitude")

        print("Latitude:", latitude)
        print("Longitude:", longitude)

        return HttpResponse("Location Saved")

    return HttpResponse("Invalid Request")
