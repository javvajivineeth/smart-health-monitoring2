function showSignup() {
  loginBox.style.display = "none";
  signupBox.style.display = "block";
}

function showLogin() {
  signupBox.style.display = "none";
  loginBox.style.display = "block";
}

async function signup() {
  await fetch("http://127.0.0.1:5000/signup", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({
      username: signupUser.value,
      password: signupPass.value
    })
  });
  alert("Signup successful");
  showLogin();
}

async function login() {
  const res = await fetch("http://127.0.0.1:5000/login", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({
      username: loginUser.value,
      password: loginPass.value
    })
  });

  if (res.ok) {
    loginBox.style.display = "none";
    dashboard.style.display = "block";
    loadChart();
  } else {
    alert("Invalid credentials");
  }
}

function logout() {
  dashboard.style.display = "none";
  loginBox.style.display = "block";
}
async function predict() {
  const hr = document.getElementById("hr").value;
  const temp = document.getElementById("temp").value;

  const res = await fetch("http://127.0.0.1:5000/predict", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      heart_rate: hr,
      temperature: temp
    })
  });

  const data = await res.json();
  document.getElementById("result").innerText =
    "Prediction: " + data.prediction;

  drawChart(hr, temp);
}
function drawChart(hr, temp) {
  const ctx = document.getElementById("healthChart").getContext("2d");

  if (chart) {
    chart.destroy(); // remove old chart
  }

  chart = new Chart(ctx, {
    type: "bar",
    data: {
      labels: ["Heart Rate", "Temperature"],
      datasets: [{
        label: "Health Values",
        data: [hr, temp],
        backgroundColor: ["#ff6384", "#36a2eb"]
      }]
    },
    options: {
      responsive: true,
      scales: {
        y: {
          beginAtZero: true
        }
      }
    }
  });
}

async function submitData() {
  await fetch("http://127.0.0.1:5000/add-data", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({
      name: name.value,
      heart_rate: heart_rate.value,
      bp: bp.value,
      temperature: temperature.value
    })
  });
  loadChart();
}

async function loadChart() {
  const res = await fetch("http://127.0.0.1:5000/get-data");
  const data = await res.json();

  const labels = data.map(d => d.date);
  const hr = data.map(d => d.heart_rate);

  const ctx = document.getElementById("healthChart").getContext("2d");

  new Chart(ctx, {
    type: "line",
    data: {
      labels: labels,
      datasets: [{
        label: "Heart Rate",
        data: hr,
        borderWidth: 2
      }]
    }
  });
}
