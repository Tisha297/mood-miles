let selectedMood = "";

document.querySelectorAll(".mood-btn").forEach(btn => {
  btn.addEventListener("click", () => {
    selectedMood = btn.dataset.mood;

    document.querySelectorAll(".mood-btn").forEach(b => b.style.background = "white");
    btn.style.background = "#90EE90";
  });
});

document.getElementById("submit").addEventListener("click", async () => {

  const data = {
    mood: selectedMood,
    travel_type: document.getElementById("travelType").value,
    budget: document.getElementById("budget").value,
    group: document.getElementById("group").value,
    text: document.getElementById("userText").value
  };

  document.getElementById("loader").classList.remove("hidden");

  try {
    const res = await fetch("http://127.0.0.1:5000/recommend", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify(data)
    });

    const result = await res.json();
    const container = document.getElementById("results");
    container.innerHTML = "";

    result.places.forEach(place => {
      const card = document.createElement("div");
      card.className = "card";

      const img = document.createElement("img");
      img.src = place.image;

      // fallback image
      img.onerror = () => {
        img.src = "https://via.placeholder.com/400x300?text=No+Image";
      };

      card.innerHTML = `
        <h2>${place.place}</h2>
        <p>${place.description}</p>
        <p>✈️ Flight: ${place.flight}</p>
        <p>🏨 Hotel: ${place.hotel}</p>
        <p>💸 Budget: ${place.cost}</p>
        <p>🎯 ${place.reason}</p>
      `;

      card.prepend(img);
      container.appendChild(card);
    });

  } catch (err) {
    alert("Server error");
  }

  document.getElementById("loader").classList.add("hidden");
});