const API_URL = "http://127.0.0.1:5000";

fetch(`${API_URL}/restaurants`)
    .then(res => res.json())
    .then(data => {
        const select = document.getElementById("restaurantSelect");
        data.forEach(name => {
            const option = document.createElement("option");
            option.value = name;
            option.textContent = name;
            select.appendChild(option);
        });
    });

function getRecommendations() {
    const name = document.getElementById("restaurantSelect").value;
    const results = document.getElementById("results");

    results.innerHTML = `<p style="color:white">Loading...</p>`;

    fetch(`${API_URL}/recommend`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ name })
    })
    .then(res => res.json())
    .then(data => {
        results.innerHTML = "";
        data.forEach((r, i) => {
            setTimeout(() => {
                results.innerHTML += `
                    <div class="card">
                        <h3>🍽️ ${r.Name}</h3>
                        <p>📍 ${r.Location}</p>
                        <p>🍴 ${r.Cuisine}</p>
                        <p>⭐ Rating: ${r.Rating}</p>
                        <p>💰 Price: ${r["Average Meal Price"]}</p>
                    </div>
                `;
            }, i * 150);
        });
    });
}