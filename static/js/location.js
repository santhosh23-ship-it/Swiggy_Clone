const locations = [
    "Chennai",
    "Bangalore",
    "Hyderabad",
    "Mumbai",
    "Delhi",
    "Coimbatore",
    "Madurai",
    "Trichy"
];

function searchLocation(e) {
    let input = document.getElementById("locationInput").value.toLowerCase();
    let list = document.getElementById("locationResults");
    list.innerHTML = "";

    if (input.length < 2) {
        list.classList.add("hidden");
        return;
    }

    let matches = locations.filter(l => l.toLowerCase().includes(input));

    matches.forEach(city => {
        let li = document.createElement("li");
        li.textContent = city;
        li.className = "px-4 py-2 hover:bg-orange-100 cursor-pointer";
        li.onclick = () => selectLocation(city);
        list.appendChild(li);
    });

    list.classList.remove("hidden");

    // ENTER KEY
    if (e.key === "Enter" && matches.length > 0) {
        selectLocation(matches[0]);
    }
}

function selectLocation(city) {
    document.getElementById("selectedCity").innerText = city;
    closeLocationModal();
}





function detectLocation() {
    if (!navigator.geolocation) {
        alert("Geolocation not supported");
        return;
    }

    navigator.geolocation.getCurrentPosition(async position => {
        const lat = position.coords.latitude;
        const lon = position.coords.longitude;

        const res = await fetch(
            `https://nominatim.openstreetmap.org/reverse?lat=${lat}&lon=${lon}&format=json`
        );
        const data = await res.json();

        const city =
            data.address.city ||
            data.address.town ||
            data.address.village;

        selectCity(city);
    });
}





