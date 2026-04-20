let chart;

// PREDICT + SHOW RESULT
async function predict(){
    const res = await fetch("/predict", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({
            name: name.value,
            heart_rate: heart_rate.value,
            temperature: temperature.value,
            bp: bp.value,
            spo2: spo2.value
        })
    });

    const data = await res.json();
    result.innerText = "Prediction: " + data.prediction;

    loadHistory(); // auto update
}




// LOAD HISTORY + CHART
async function loadHistory(){
    const res = await fetch("/history");
    const data = await res.json();

    // TABLE
    let table = `
    <table>
        <tr>
            <th>Name</th>
            <th>HR</th>
            <th>Temp</th>
            <th>Result</th>
        </tr>`;

    data.forEach(d => {
        table += `
        <tr>
            <td>${d.name}</td>
            <td>${d.heart_rate}</td>
            <td>${d.temperature}</td>
            <td>${d.prediction}</td>
        </tr>`;
    });

    table += "</table>";
    document.getElementById("history").innerHTML = table;

    drawChart(data);
}

// CHART
function drawChart(data){
    const labels = data.map((_, i) => i + 1);
    const hr = data.map(d => d.heart_rate);
    const temp = data.map(d => d.temperature);

    if(chart) chart.destroy();

    chart = new Chart(document.getElementById("chart"), {
        type: "line",
        data: {
            labels: labels,
            datasets: [
                {
                    label: "Heart Rate",
                    data: hr,
                    borderColor: "red",
                    fill: false
                },
                {
                    label: "Temperature",
                    data: temp,
                    borderColor: "blue",
                    fill: false
                }
            ]
        }
    });
}
